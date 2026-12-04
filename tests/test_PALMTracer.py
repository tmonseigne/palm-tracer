"""
Teste l'orchestration complète des traitements par la classe :class:`PALMTracer`.

.. note:: Certaines vérifications du journal portent uniquement sur le nombre de lignes, car chaque traitement en produit au moins quinze.
"""

import shutil
from collections.abc import Mapping
from contextlib import suppress
from datetime import datetime, timedelta
from itertools import count
from pathlib import Path
from typing import TYPE_CHECKING, Literal, cast
from unittest.mock import Mock

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import pytest
from numpy.typing import NDArray
from scipy.optimize import least_squares

from palm_tracer import PALMTracer
from palm_tracer.Processing import Parsing
from palm_tracer.Processing.Step import Step
from palm_tracer.Settings import Settings
from palm_tracer.Settings.Groups.Graph import DATA_SRC
from palm_tracer.Settings.Types import Combo
from palm_tracer.Tools import FileIO
from tests.Utils import INPUT_DIR, OUTPUT_DIR, REF_DIR, add_basic_file, get_fake_pt, get_lines_output


if TYPE_CHECKING:
	from matplotlib.figure import Figure


TRACK_ANALYSIS_RENDER_INPUTS = {
		"linear":      ("Diffusion libre", INPUT_DIR / "track-analysis-linear.csv"),
		"power":       ("Vitesse constante", INPUT_DIR / "track-analysis-power.csv"),
		"exponential": ("Diffusion confinée", INPUT_DIR / "track-analysis-exponential.csv"),
		}
TRACK_ANALYSIS_RENDER_MODELS = {"linear": "Fit linéaire", "power": "Fit puissance", "exponential": "Fit exponentiel"}
TRACK_ANALYSIS_RENDER_TIME_STEP = 0.05  # Pas temporel de la simulation, en secondes.


# --------------------------------------------------
@pytest.fixture
def pt():
	"""Fournit une instance PALMTracer et ferme son journal après le scénario."""
	obj = PALMTracer()
	yield obj
	with suppress(Exception): obj._logger.close()


# --------------------------------------------------
@pytest.fixture
def sequential_timestamps(monkeypatch):
	"""Fournit un timestamp croissant par appel pour tester la réutilisation sans attente réelle."""
	start = datetime(2026, 1, 2)
	seconds = count()

	# --------------------------------------------------
	def next_timestamp(with_hour: bool = True) -> str:
		"""
		Avance l'horodatage simulé d'une seconde.

		:param with_hour: Inclut l'heure dans le nom de fichier.
		:return: Horodatage déterministe au format utilisé par le pipeline.
		"""
		current = start + timedelta(seconds=next(seconds))
		return current.strftime("%Y%m%d_%H%M%S" if with_hour else "%Y%m%d")

	monkeypatch.setattr(FileIO, "get_timestamp_for_files", next_timestamp)


# --------------------------------------------------
@pytest.fixture
def notification_pipeline(pt, monkeypatch, tmp_path):
	"""Isole les étapes de calcul et les écritures pour observer les notifications du vrai parcours de batch."""
	monkeypatch.setattr(pt, "is_dll_valid", lambda: True)
	monkeypatch.setattr(pt.settings.batch, "get_paths", lambda: [str(tmp_path / "first"), str(tmp_path / "second")])
	monkeypatch.setattr(pt.settings.batch, "get_stacks", lambda: [np.zeros((1, 1, 1), dtype=np.uint16)] * 2)
	monkeypatch.setattr(pt, "_STEPS", [None])
	monkeypatch.setattr(pt, "_logger", Mock())
	monkeypatch.setattr(pt, "save_meta", Mock())
	monkeypatch.setattr(FileIO, "get_last_file", lambda *args: "")
	monkeypatch.setattr(FileIO, "save_json", Mock())
	monkeypatch.setattr(FileIO, "cleanup_process", Mock())
	for group in (pt.settings.gallery, pt.settings.graph, pt.settings.hr): group.active = False
	return pt


# --------------------------------------------------
def check_output(folder: Path, csv: list[int] | None = None, log: list[int] | None = None, json: list[int] | None = None,
				 tif: list[int] | None = None, png: list[int] | None = None, html: list[int] | None = None, clean: bool = True):
	"""Vérifie si la sortie correspond à ce qui est attendu."""
	if not folder.is_dir(): pytest.fail("Dossier invalide.")

	for ext, v in {"csv": csv, "log": log, "json": json, "tif": tif, "png": png, "html": html}.items():
		if v is None: continue
		r = f"*.{ext}"
		files = list(folder.glob(r))
		n = len(files)
		if len(v) == 1:
			if n != v[0]: pytest.fail(f"Il devrait y avoir {v[0]} fichier(s) '{r}', trouvé(s) : {n} ({files}).")
		elif not v[0] <= n <= v[1]: pytest.fail(f"Il devrait y avoir entre {v[0]} et {v[1]} fichiers '{r}', trouvé(s) : {n} ({files}).")

	if clean: shutil.rmtree(folder, ignore_errors=True)


# --------------------------------------------------
def check_capsys(capsys, n_lines: int, steps: list[int]):
	"""
	Vérifie les étapes présentes dans la sortie capturée et le nombre de lignes du journal.

	:param capsys: Fixture Pytest capturant la sortie standard.
	:param n_lines: Nombre de lignes attendu dans la sortie.
	:param steps: Indices des lignes associées aux différentes étapes du pipeline.
	"""
	lines = get_lines_output(capsys)
	# for i in range(len(lines)): print(f"{i}: {lines[i]}")
	assert len(lines) == n_lines
	step_name = ["Localization", "Beads Extraction", "Tracking", "Blinking Reconnection", "Track Analysis", "Gallery generation",
				 "Graphical visualization", "High-resolution visualization"]
	for i in range(8): assert step_name[i] in lines[steps[i]]


# --------------------------------------------------
def add_fake_process(pt: PALMTracer, localization: bool, tracking: bool, output_folder: Path):
	"""
	Prépare les fichiers d'un traitement précédent pour vérifier leur réutilisation.

	:param pt: Instance du pipeline dont les paramètres sont enregistrés.
	:param localization: Indique si les résultats de localisation sont préparés.
	:param tracking: Indique si les résultats de suivi sont préparés.
	:param output_folder: Dossier temporaire des résultats de la pile.
	"""
	output_folder.mkdir(exist_ok=True, parents=True)
	timestamp = "20260101_000000"
	pt.settings.rois.set_size(256, 128)
	if localization:
		src = INPUT_DIR / "ref" / "stack-localizations-103.6_True_4_1.0_0.0_7.csv"
		dst = output_folder / f"localizations-{timestamp}.csv"
		shutil.copy2(src, dst)
		pt.settings.localization.active = True
	if tracking:
		src = INPUT_DIR / "ref" / "stack-tracking-103.6_True_4_1.0_0.0_7-5.csv"
		dst = output_folder / f"tracking-{timestamp}.csv"
		shutil.copy2(src, dst)
		pt.settings.tracking.active = True
	FileIO.save_json(output_folder / f"settings-{timestamp}.json", pt.settings.to_compact_dict())


# ==================================================
# region Initialisation
# ==================================================
def test_reset_result(pt):
	"""Vérifie le process sans fichiers en entrée."""

	pt.results["loc"] = pd.DataFrame([1, 1])
	pt.results["dft"] = pd.DataFrame([1, 2])
	pt.results["bds"] = pd.DataFrame([1, 3])
	pt.results["blk"] = pd.DataFrame([1, 4])
	pt.results["trc"] = pd.DataFrame([1, 5])
	pt.results["MSD"] = pd.DataFrame([1, 6])
	pt.results["InD"] = pd.DataFrame([1, 7])
	pt.results["Fit"] = pd.DataFrame([1, 8])
	pt.results["f_loc"] = pd.DataFrame([1, 9])
	pt.results["f_blk"] = pd.DataFrame([1, 10])
	pt.results["f_trc"] = pd.DataFrame([1, 11])
	pt.results["f_MSD"] = pd.DataFrame([1, 12])
	pt.results["f_InD"] = pd.DataFrame([1, 13])
	pt.results["f_Fit"] = pd.DataFrame([1, 14])

	pt.results.reset()
	for key in pt.results:
		assert pt.results[key].empty, "Le Dataframe devrait être vide."


# --------------------------------------------------
def test_clean_ui(monkeypatch, pt):
	"""Vérifie la délégation du nettoyage des interfaces."""
	results_names: list[str] = []
	settings_names: list[str] = []
	monkeypatch.setattr(pt.results, "clean_ui", results_names.append)
	monkeypatch.setattr(pt.settings, "clean_ui", settings_names.append)

	pt.clean_ui("viewer")

	assert results_names == ["viewer"]
	assert settings_names == ["viewer"]


# ==================================================
# endregion Initialisation
# ==================================================

# ==================================================
# region Accesseurs
# ==================================================
def test_getter_path(pt):
	"""Vérifie le process sans fichiers en entrée."""
	res = pt.path
	assert res == ""


# --------------------------------------------------
def test_getter_stack(pt):
	"""Vérifie le process sans fichiers en entrée."""
	res = pt.stack
	assert res is None


# --------------------------------------------------
def test_getter_suffix(pt):
	"""Vérifie le process sans fichiers en entrée."""
	res = pt.suffix
	assert res == ""


# --------------------------------------------------
@pytest.mark.parametrize("group_name", [pytest.param("HR", id="hr"), pytest.param("Filters", id="filters")])
def test_save_setting_group_missing_file(monkeypatch, pt, tmp_path, group_name: Literal["HR", "Filters"]):
	"""Ignore un fichier de paramètres supprimé après l'initialisation du traitement."""
	pt._path = str(tmp_path)
	pt._timestamp = "20260101_000000"
	settings_filename = pt._output_name("settings", "json")
	settings_filename.touch()
	settings_filename.unlink()
	monkeypatch.setattr(FileIO, "open_json", lambda _: pytest.fail("Le fichier absent ne doit pas être lu."))
	monkeypatch.setattr(FileIO, "save_json", lambda *_: pytest.fail("Le fichier absent ne doit pas être recréé."))

	pt.save_setting_group(group_name)

	assert not settings_filename.exists()


# --------------------------------------------------
def test_getter_localization(pt):
	"""Vérifie le getter de la localisation."""
	res = pt.results.localizations
	assert res.empty, "Le Dataframe devrait être vide."
	ref1 = pd.DataFrame([1, 2])
	ref2 = pd.DataFrame([3, 4])
	ref3 = pd.DataFrame([5, 6])
	pt.results["f_loc"] = ref1
	res = pt.results.localizations
	assert res.equals(ref1), f"Résultat incorrect.\nAttendu : {ref1}\tObtenu : {res}"
	pt.results["dft"] = ref2
	res = pt.results.localizations
	assert res.equals(ref2), f"Résultat incorrect.\nAttendu : {ref2}\tObtenu : {res}"
	pt.results["f_dft"] = ref3
	res = pt.results.localizations
	assert res.equals(ref3), f"Résultat incorrect.\nAttendu : {ref3}\tObtenu : {res}"
	pt.reset_filtered()
	res = pt.results.localizations
	assert res.equals(ref2), f"Résultat incorrect.\nAttendu : {ref2}\tObtenu : {res}"


# --------------------------------------------------
def test_getter_beads(pt):
	"""Vérifie le getter de la localisation."""
	res = pt.results.beads
	assert res.empty, "Le Dataframe devrait être vide."
	ref1 = pd.DataFrame([1, 2])
	pt.results["bds"] = ref1
	res = pt.results.beads
	assert res.equals(ref1), f"Résultat incorrect.\nAttendu : {ref1}\tObtenu : {res}"


# --------------------------------------------------
def test_getter_tracks(pt):
	"""Vérifie le process sans fichiers en entrée."""
	res = pt.results.tracks
	assert res.empty, "Le Dataframe devrait être vide."
	ref1 = pd.DataFrame([1, 2])
	ref2 = pd.DataFrame([3, 4])
	ref3 = pd.DataFrame([5, 6])
	pt.results["f_trc"] = ref1
	res = pt.results.tracks
	assert res.equals(ref1), f"Résultat incorrect.\nAttendu : {ref1}\tObtenu : {res}"
	pt.results["blk"] = ref2
	res = pt.results.tracks
	assert res.equals(ref2), f"Résultat incorrect.\nAttendu : {ref2}\tObtenu : {res}"
	pt.results["f_blk"] = ref3
	res = pt.results.tracks
	assert res.equals(ref3), f"Résultat incorrect.\nAttendu : {ref3}\tObtenu : {res}"
	pt.reset_filtered()
	res = pt.results.tracks
	assert res.equals(ref2), f"Résultat incorrect.\nAttendu : {ref2}\tObtenu : {res}"


# --------------------------------------------------
def test_getter_track_analysis(pt):
	"""Vérifie le process sans fichiers en entrée."""
	df = pt.results.track_analysis
	assert df["MSD"].empty, "Le Dataframe devrait être vide."
	ref1 = pd.DataFrame([1, 2])
	pt.results["f_MSD"] = ref1
	df = pt.results.track_analysis
	assert df["MSD"].equals(ref1), "Le Dataframe devrait non vide."


# ==================================================
# endregion Accesseurs
# ==================================================

# ==================================================
# region Traitements
# ==================================================


# ==================================================
# region Chargement des résultats
# ==================================================
@pytest.mark.parametrize("method", ["load", "process"], ids=["load-results", "run-pipeline"])
def test_missing_dll(capsys, pt, monkeypatch, method):
	"""Refuse le chargement ou le traitement lorsque la DLL est absente."""
	monkeypatch.setattr(pt.palm, "_dll", None)
	getattr(pt, method)()
	lines = get_lines_output(capsys)
	assert "Process not completed due to missing DLLs." in lines[0]


# --------------------------------------------------
def test_load_nothing(capsys, pt):
	"""Vérifie le chargement avec fichier, mais sans settings."""
	pt.load("bad path")
	lines = get_lines_output(capsys)
	assert "No valid settings file to load." in lines[0]


# --------------------------------------------------
def test_load(capsys, pt, input_stack, output_folder):
	"""Vérifie le chargement avec fichier, mais sans settings."""

	# Traitement initial de la pile temporaire pour produire les résultats à recharger.
	add_basic_file(pt, [str(input_stack)])
	pt.settings.localization.active = True
	pt.process()
	assert len(pt.results["loc"]) == 455
	check_capsys(capsys, 16, [5, 7, 8, 9, 10, 11, 12, 13])
	# Rechargement des résultats enregistrés dans le dossier associé à cette pile.
	pt.load()
	assert Path(pt.path) == output_folder

	assert not pt.results["loc"].empty, "Le Dataframe de localization ne devrait pas être vide"
	assert pt.results["f_loc"].empty, "Le Dataframe de localizations filtré devrait être vide."

	lines = get_lines_output(capsys)
	assert len(lines) == 20
	assert "File 'localizations' loaded successfully." in lines[2]
	assert "File 'localizations_filtered' not found." in lines[3]
	assert "File 'localizations_corrected' not found." in lines[4]
	assert "File 'localizations_corrected_filtered' not found." in lines[5]
	assert "File 'beads' not found." in lines[6]
	assert "File 'tracking' not found." in lines[7]
	assert "File 'tracking_filtered' not found." in lines[8]
	assert "File 'tracking_reconnected' not found." in lines[9]
	assert "File 'tracking_reconnected_filtered' not found." in lines[10]
	assert "File 'tracking_MSD' not found." in lines[11]
	assert "File 'tracking_MSD_filtered' not found." in lines[12]
	assert "File 'tracking_InstantD' not found." in lines[13]
	assert "File 'tracking_InstantD_filtered' not found." in lines[14]
	assert "File 'tracking_InstantV' not found." in lines[15]
	assert "File 'tracking_InstantV_filtered' not found." in lines[16]
	assert "File 'tracking_Fit' not found." in lines[17]
	assert "File 'tracking_Fit_filtered' not found." in lines[18]
	assert "Stack loaded successfully (size: (10, 128, 256))." in lines[19]

	# Un fichier méta + un localization
	check_output(output_folder, csv=[2], log=[1], json=[1])

	# Simulation d'un chargement déjà en cours
	pt._loading = True
	pt.load()
	lines = get_lines_output(capsys)
	assert len(lines) == 0


# --------------------------------------------------
def test_load_stack_error(capsys, pt, input_stack, output_folder, monkeypatch):
	"""Conserve les résultats chargés et libère le verrou si la lecture de la pile échoue."""
	# Prépare de vrais paramètres et résultats dans le dossier de la pile temporaire.
	add_basic_file(pt, [str(input_stack)])
	output_folder.mkdir()
	timestamp = "20260101_000000"
	FileIO.save_json(output_folder / f"settings-{timestamp}.json", pt.settings.to_compact_dict())
	expected = pd.DataFrame({"X": [1.0], "Y": [2.0]})
	expected.to_csv(output_folder / f"localizations-{timestamp}.csv", index=False)
	monkeypatch.setattr(pt, "is_dll_valid", lambda: True)
	monkeypatch.setattr(pt.settings.batch, "get_stacks", Mock(side_effect=OSError("Unreadable stack")))

	# Le chargement des CSV doit réussir malgré l'échec final du TIFF.
	pt.load(str(output_folder))
	pd.testing.assert_frame_equal(pt.results["loc"], expected)
	assert pt.stack is None
	assert not pt._loading
	assert "Error loading stack: Unreadable stack" in capsys.readouterr().out


# ==================================================
# endregion Chargement des résultats
# ==================================================

# ==================================================
# region Pipeline et réutilisation
# ==================================================

def test_process_publishes_after_entire_batch(notification_pipeline, monkeypatch):
	"""Vérifie que plusieurs piles et étapes ne publient que l'état final du batch."""
	pt = notification_pipeline
	notifications = []
	pt.results.connect(lambda _: notifications.append(pt.results["loc"].copy()))

	# --------------------------------------------------
	def process_step(*_args):
		"""Simule les résultats de plusieurs calculs pour la pile courante."""
		pt.results["loc"] = pd.DataFrame({"Stack": [Path(pt.path).name]})
		pt.results["bds"] = pd.DataFrame({"Bead": [1]})
		pt.results["trc"] = pd.DataFrame({"Track": [1]})
		assert notifications == []
		return True

	monkeypatch.setattr(pt, "_process_step", process_step)
	pt.process()
	assert len(notifications) == 1
	assert notifications[0]["Stack"].tolist() == ["second"]


# --------------------------------------------------
def test_process_failure_releases_notifications(notification_pipeline, monkeypatch):
	"""Vérifie la publication des résultats partiels et la libération du blocage après une erreur."""
	pt = notification_pipeline
	notifications: list[None] = []
	pt.results.connect(notifications.append)

	# --------------------------------------------------
	def failing_step(*_args):
		"""Simule une erreur après la localisation et avant les autres étapes."""
		pt.results["loc"] = pd.DataFrame({"X": [1.0]})
		assert notifications == []
		raise RuntimeError("tracking failed")

	monkeypatch.setattr(pt, "_process_step", failing_step)
	with pytest.raises(RuntimeError, match="tracking failed"): pt.process()
	assert notifications == [None]
	assert not pt.results["loc"].empty
	pt.results.reset()
	assert notifications == [None, None]


# --------------------------------------------------
def test_process_no_input(capsys, pt):
	"""Vérifie le process sans fichiers en entrée."""
	pt.process()
	assert pt.results["loc"].empty, "Le Dataframe de localization ne devrait pas être vide"
	lines = get_lines_output(capsys)
	assert "No files." in lines[0]


# --------------------------------------------------
def test_process_stops_on_incompatible_stacks(capsys, pt, tmp_path, monkeypatch):
	"""Arrête le lot avant toute écriture ou réinitialisation des résultats si la concaténation échoue."""
	first, second = tmp_path / "first.tif", tmp_path / "second.tif"
	shutil.copy2(INPUT_DIR / "stack.tif", first)
	shutil.copy2(INPUT_DIR / "stack_quadrant.tif", second)
	add_basic_file(pt, [str(first), str(second)])
	pt.settings.batch["Mode"].value = 2
	previous = pd.DataFrame({"X": [1.0], "Y": [2.0]})
	pt.results["loc"] = previous.copy()
	monkeypatch.setattr(pt, "is_dll_valid", lambda: True)
	# Interrompt aussi l'ancienne version avant tout calcul si elle traite la première pile à tort.
	save_meta = Mock(side_effect=AssertionError("Unexpected stack processing"))
	monkeypatch.setattr(pt, "save_meta", save_meta)

	pt.process()

	assert "Process not completed: Unable to concatenate stacks:" in capsys.readouterr().out
	save_meta.assert_not_called()
	assert not (tmp_path / "first_PALM_Tracer").exists()
	assert not (tmp_path / "second_PALM_Tracer").exists()
	assert pt.stack is None
	pd.testing.assert_frame_equal(pt.results["loc"], previous)


# --------------------------------------------------
def test_process_nothing(capsys, pt, input_stack, output_folder):
	"""Vérifie le process avec tous les éléments à False et aucun fichier chargeable."""

	add_basic_file(pt, [str(input_stack)])
	pt.process()
	assert pt.results["loc"].empty, "Le Dataframe de localization devrait être vide"
	check_capsys(capsys, 15, [5, 6, 7, 8, 9, 10, 11, 12])
	check_output(output_folder, csv=[1], log=[1], json=[1])

	# Test d'une visualisation sans données.
	pt.settings.gallery.active = True
	pt.settings.hr.active = True
	pt.settings.graph.active = True
	pt.process()  # Test d'une visualisation sans données.
	assert pt.results["loc"].empty, "Le Dataframe de localization devrait être vide"
	check_capsys(capsys, 18, [5, 6, 7, 8, 9, 10, 12, 14])
	check_output(output_folder, csv=[1], log=[1], json=[1])

	# Test d'une analyse des trajectoires sans données.
	pt.settings.gallery.active = False
	pt.settings.graph.active = False
	pt.settings.hr.active = False
	pt.settings.track_analysis.active = True
	pt.process()
	assert pt.results["loc"].empty, "Le Dataframe de localization devrait être vide"
	check_capsys(capsys, 16, [5, 6, 7, 8, 9, 11, 12, 13])
	check_output(output_folder, csv=[1], log=[1], json=[1])

	# Test d'un calcul de reconnexion de trajectoires sans données.
	pt.settings.track_analysis.active = False
	pt.settings.blinking.active = True
	pt.process()
	assert pt.results["loc"].empty, "Le Dataframe de localization devrait être vide"
	check_capsys(capsys, 16, [5, 6, 7, 8, 10, 11, 12, 13])
	check_output(output_folder, csv=[1], log=[1], json=[1])

	# Test d'une analyse des trajectoires sans données.
	pt.settings.blinking.active = False
	pt.settings.tracking.active = True
	pt.process()
	assert pt.results["loc"].empty, "Le Dataframe de localization devrait être vide"
	check_capsys(capsys, 16, [5, 6, 7, 9, 10, 11, 12, 13])
	check_output(output_folder, csv=[1], log=[1], json=[1])

	# Test d'un calcul de correction de drift sans données.
	pt.settings.tracking.active = False
	pt.settings.beads.active = True
	pt.process()
	assert pt.results["loc"].empty, "Le Dataframe de localization devrait être vide"
	check_capsys(capsys, 16, [5, 6, 8, 9, 10, 11, 12, 13])
	check_output(output_folder, csv=[1], log=[1], json=[1])


# --------------------------------------------------
def test_process_multiple_stack(capsys, pt, input_stack, output_folder, copy_input):
	"""Vérifie le process avec plusieurs piles."""

	# Préparation de deux piles temporaires et de leurs dossiers de résultats respectifs.
	second_stack = copy_input("stack_quadrant.tif")
	output_folder_2 = second_stack.with_name(f"{second_stack.stem}_PALM_Tracer")
	add_basic_file(pt, [str(input_stack), str(second_stack)])
	# Traitement de chaque pile séparément au sein du même lot.
	pt.settings.batch["Mode"].value = 1
	pt.process()

	# Vérification des fichiers produits pour chacune des deux piles.
	check_output(output_folder, csv=[1], log=[1], json=[1])
	check_output(output_folder_2, csv=[1], log=[1], json=[1])
	# (2*21 lignes dans le cas d'aucun process)
	check_capsys(capsys, 30, [5, 6, 7, 8, 9, 10, 11, 12])


# --------------------------------------------------
def test_process_all(capsys, pt, input_stack, output_folder):
	"""Vérifie Basique pour le process complet."""

	pt.settings.localization.active = True
	pt.settings.localization["Fit"].value = 1
	pt.settings.localization["Gaussian Fit"]["Mode"].value = 3
	pt.settings.beads.active = True
	pt.settings.tracking.active = True
	pt.settings.tracking["Max Distance"].value = 4
	pt.settings.blinking.active = True
	pt.settings.blinking["Max Duration"].value = 4
	pt.settings.track_analysis.active = True
	pt.settings.gallery.active = True
	pt.settings.graph.active = True
	pt.settings.hr.active = True
	add_basic_file(pt, [str(input_stack)])
	pt.process()

	check_output(output_folder, csv=[8], log=[1], json=[1], tif=[1], png=[1], html=[1])
	check_capsys(capsys, 27, [5, 7, 9, 11, 13, 19, 21, 23])


# --------------------------------------------------
@pytest.mark.parametrize("stage", ["read", "rename"], ids=["unreadable-csv", "rename-denied"])
def test_process_step_recomputes_after_reuse_error(pt, tmp_path, monkeypatch, stage):
	"""Recalcule une étape active si le résultat précédent ne peut pas être lu ou renommé."""
	# Configure une étape identique au traitement précédent pour demander sa réutilisation.
	pt._path = str(tmp_path)
	pt._timestamp_previous, pt._timestamp = "20260101_000000", "20260102_000000"
	pt.settings.localization.active = True
	previous = Settings()
	previous.update_from_compact_dict(pt.settings.to_compact_dict())
	old_file = pt.results.output_name_by_key("loc", pt.path, pt._timestamp_previous)
	new_file = pt.results.output_name_by_key("loc", pt.path, pt._timestamp)
	pd.DataFrame({"X": [-1.0]}).to_csv(old_file, index=False)
	expected = pd.DataFrame({"X": [2.0]})
	messages: list[str] = []
	monkeypatch.setattr(pt._logger, "add", messages.append)
	if stage == "read": monkeypatch.setattr(pd, "read_csv", Mock(side_effect=OSError("Reuse failed")))
	else: monkeypatch.setattr(Path, "rename", Mock(side_effect=PermissionError("Reuse failed")))

	# Le résultat incomplet doit être vidé avant d'entrer dans le nouveau calcul.

	# --------------------------------------------------
	def compute():
		"""Vérifie l'abandon du résultat précédent et fournit un résultat recalculé."""
		assert pt.results["loc"].empty
		pt.results["loc"] = expected.copy()

	process = Mock(side_effect=compute)
	step = Step("localization", ["loc"], process, Mock(), apply_filter=False)
	assert pt._process_step(step, previous, False)
	process.assert_called_once_with()
	step.filter_func.assert_not_called()
	pd.testing.assert_frame_equal(pt.results["loc"], expected)
	assert old_file.exists()
	assert not new_file.exists()
	assert any(f"Error loading file '{old_file.name}': Reuse failed" in message for message in messages)


# ==================================================
# endregion Pipeline et réutilisation
# ==================================================

# ==================================================
# region Localisation et modèles astigmatiques
# ==================================================
def test_process_localization(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de localisation."""

	add_basic_file(pt, [str(input_stack)])
	pt.settings.localization.active = True
	pt.process()

	assert len(pt.results["loc"]) == 455
	check_output(output_folder, csv=[2], log=[1], json=[1])
	check_capsys(capsys, 16, [5, 7, 8, 9, 10, 11, 12, 13])


# --------------------------------------------------
@pytest.mark.parametrize("use_default", [False, True], ids=["specific-model", "default-model"])
def test_process_localization_z(capsys, pt, use_default, input_stack, output_folder):
	"""Vérifie la localisation sans modèle, puis avec un modèle explicitement sélectionné."""
	# Premier traitement sans modèle disponible : les coordonnées Z doivent rester nulles.
	add_basic_file(pt, [str(input_stack)])
	pt.settings.localization.active = True
	pt.settings.localization["Fit"].value = 1
	s = pt.settings.localization["Gaussian Fit"]
	s["Mode"].value = 2
	s["Z"].value = True
	pt.process()  # Lancement, mais aucun fichier de model.

	assert len(pt.results["loc"]) == 455
	assert np.allclose(pt.results["loc"]["Z"].to_numpy(), 0)
	check_output(output_folder, csv=[2], log=[1], json=[1])
	check_capsys(capsys, 17, [5, 8, 9, 10, 11, 12, 13, 14])

	# Sélection d'un modèle explicite ou préparation du modèle par défaut dans la configuration temporaire.
	s["Model"].value = str(REF_DIR / "astigmatism_3d_model.csv")
	if use_default:
		FileIO.DEFAULT_ASTIGMATISM_MODEL.parent.mkdir(parents=True, exist_ok=True)
		default = pd.read_csv(REF_DIR / "astigmatism_3d_model.csv", index_col=0)
		default.iloc[:, 0] += 100
		default.to_csv(FileIO.DEFAULT_ASTIGMATISM_MODEL)
	s["Default Model"].value = use_default
	# Nouveau traitement avec le modèle sélectionné sur la même instance du pipeline.
	pt.process()  # Lancement

	assert len(pt.results["loc"]) == 455
	assert not np.allclose(pt.results["loc"]["Z"].to_numpy(), 0)
	# Comparaison des coordonnées et scores de qualité axiaux avec une estimation directe utilisant ce modèle.
	model_path = FileIO.DEFAULT_ASTIGMATISM_MODEL if use_default else REF_DIR / "astigmatism_3d_model.csv"
	model = pd.read_csv(model_path, index_col=0)
	points = pt.results["loc"][["Sigma X", "Sigma Y"]].to_numpy(dtype=float, copy=True)
	expected = pt.palm.astigmatism_3d_estimation(points, pt.settings.calibration["Pixel Size"].value, model.to_numpy(), s["Z max"].value)
	np.testing.assert_allclose(pt.results["loc"][["Z", "Z Quality"]].to_numpy(), expected)
	check_output(output_folder, csv=[2], log=[1], json=[1])
	check_capsys(capsys, 16, [5, 7, 8, 9, 10, 11, 12, 13])


# --------------------------------------------------
def test_process_localization_spline_bad(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de localisation."""

	add_basic_file(pt, [str(input_stack)])
	pt.settings.localization.active = True
	pt.settings.localization["Fit"].value = 2
	with pytest.raises(OSError) as exception_info: pt.process()
	assert exception_info.type is OSError, "L'erreur relevé n'est pas correcte."

	check_output(output_folder, csv=[1], log=[1], json=[1])  # Il va créer le meta mais pas le fichier de localization
	lines = get_lines_output(capsys)
	assert len(lines) == 6  # Arrêt après l'erreur


# --------------------------------------------------
def test_process_localization_spline(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de localisation."""

	add_basic_file(pt, [str(input_stack)])
	pt.settings.localization.active = True
	pt.settings.localization["Fit"].value = 2
	pt.settings.localization["Spline Fit"]["File"].value = f"{INPUT_DIR}/calibration.mat"
	pt.process()

	assert len(pt.results["loc"]) == 455
	check_output(output_folder, csv=[2], log=[1], json=[1])
	check_capsys(capsys, 16, [5, 7, 8, 9, 10, 11, 12, 13])


# --------------------------------------------------
@pytest.mark.parametrize("first_available", [
		pytest.param(0, id="explicit-path"),
		pytest.param(1, id="output-folder"),
		pytest.param(2, id="parent-folder"),
		pytest.param(3, id="user-folder"),
		pytest.param(4, id="missing-model")])
def test_get_astigmatism_model(tmp_path, user_model_path, first_available):
	"""Vérifie la priorité des emplacements avec des modèles distincts et le repli utilisateur en dernier recours."""
	pt = PALMTracer()
	output = tmp_path / "output"
	pt._path = str(output)
	model_name = "astigmatism_3d_model.csv"
	paths = [tmp_path / "explicit.csv", output / model_name, output.parent / model_name, user_model_path]
	ref = pd.read_csv(REF_DIR / model_name, index_col=0)
	# Le modèle par défaut ne doit jamais participer à la recherche automatique.
	FileIO.DEFAULT_ASTIGMATISM_MODEL.parent.mkdir(parents=True, exist_ok=True)
	ref.to_csv(FileIO.DEFAULT_ASTIGMATISM_MODEL)
	models = []
	for index, path in enumerate(paths):
		model = ref.copy()
		model.iloc[0, 0] = 100 * (index + 1)  # Chaque emplacement porte une valeur identifiable.
		models.append(model)
		if index >= first_available:
			path.parent.mkdir(parents=True, exist_ok=True)
			model.to_csv(path)

	model = pt._get_astigmatism_model(paths[0])

	if first_available == len(paths): assert model.empty
	else: pd.testing.assert_frame_equal(model, models[first_available])


# --------------------------------------------------
@pytest.mark.parametrize("content", [
		pytest.param(",Z0,W\nX,1,2\n", id="invalid-shape"),
		pytest.param('"unterminated quote\n', id="unreadable-csv")])
def test_get_astigmatism_model_invalid_user_backup(tmp_path, user_model_path, content):
	"""Vérifie qu'un modèle utilisateur mal formé ne fournit pas de modèle exploitable au pipeline."""
	pt = PALMTracer()
	pt._path = str(tmp_path / "output")
	user_model_path.parent.mkdir(parents=True)
	user_model_path.write_text(content, encoding="utf-8")

	model = pt._get_astigmatism_model(tmp_path / "missing.csv")

	assert model.empty


# --------------------------------------------------
@pytest.mark.parametrize("content", [
		pytest.param("valid", id="valid-default"),
		pytest.param(None, id="missing-default"),
		pytest.param(",Z0,W\nX,1,2\n", id="invalid-default"),
		pytest.param('"unterminated quote\n', id="unreadable-default")])
def test_get_astigmatism_model_default_only(pt, tmp_path, user_model_path, content):
	"""Le choix par défaut ignore tous les autres modèles, même lorsque le fichier demandé est absent ou invalide."""
	pt._path = str(tmp_path / "output")
	ref = pd.read_csv(REF_DIR / "astigmatism_3d_model.csv", index_col=0)
	explicit = tmp_path / "specific.csv"
	for path in (explicit, Path(pt._path) / "astigmatism_3d_model.csv", tmp_path / "astigmatism_3d_model.csv", user_model_path):
		path.parent.mkdir(parents=True, exist_ok=True)
		ref.to_csv(path)
	default = ref.copy()
	default.iloc[0, 0] += 100
	if content == "valid": default.to_csv(FileIO.DEFAULT_ASTIGMATISM_MODEL)
	elif content is not None: FileIO.DEFAULT_ASTIGMATISM_MODEL.write_text(content, encoding="utf-8")

	model = pt._get_astigmatism_model(explicit, use_default=True)

	if content == "valid": pd.testing.assert_frame_equal(model, default)
	else: assert model.empty


# ==================================================
# endregion Localisation et modèles astigmatiques
# ==================================================

# ==================================================
# region Billes et trajectoires
# ==================================================
def test_process_beads_extraction_no_beads(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de l'extraction des billes."""

	add_basic_file(pt, [str(input_stack)])
	pt.settings.localization.active = True
	pt.settings.beads.active = True
	pt.process()

	assert len(pt.results["loc"]) == 455
	assert pt.results["bds"].empty
	check_output(output_folder, csv=[2], log=[1], json=[1])
	check_capsys(capsys, 17, [5, 7, 9, 10, 11, 12, 13, 14])


# --------------------------------------------------
def test_process_plane_discontinuous(capsys, pt):
	"""Vérifie le process de l'extraction des billes."""

	src = INPUT_DIR / "localizations.csv"
	pt.results["loc"] = pd.read_csv(src)
	pt.results["loc"].loc[1, "Plane"] = 5
	pt._beads_extraction()
	assert pt.results["bds"].empty
	lines = get_lines_output(capsys)
	assert "No beads found." in lines[0]


# --------------------------------------------------
def test_process_beads_extraction(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de l'extraction des billes."""

	add_basic_file(pt, [str(input_stack)])
	output_folder.mkdir(exist_ok=True, parents=True)
	timestamp = FileIO.get_timestamp_for_files()
	src, dst = INPUT_DIR / "localizations.csv", output_folder / f"localizations-{timestamp}.csv"
	shutil.copy2(src, dst)
	pt.settings.localization.active = True
	FileIO.save_json(output_folder / f"settings-{timestamp}.json", pt.settings.to_compact_dict())

	pt.settings.beads.active = True
	pt.process()

	assert len(pt.results["bds"]) == 4  # 2 Billes sur 2 plans
	check_output(output_folder, csv=[3], log=[1], json=[1])
	check_capsys(capsys, 17, [5, 7, 9, 10, 11, 12, 13, 14])


# --------------------------------------------------
def test_process_tracking(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de tracking."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, False, output_folder)  # Ajout d'un fichier de localisations

	pt.settings.tracking.active = True
	pt.process()

	ref = pt.results.localizations
	ref = ref[ref["Integrated Intensity"] > 0]  # Suppression des éléments où la colonne "Integrated Intensity" est inférieure à 0 (l'ajustement a échoué).

	assert len(ref) == len(pt.results.tracks), "Nombre de points différents entre la localization et le tracking."
	check_output(output_folder, csv=[3], log=[1], json=[1])
	check_capsys(capsys, 17, [5, 7, 8, 10, 11, 12, 13, 14])


# --------------------------------------------------
def test_process_tracking_blinking(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de tracking."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, False, True, output_folder)  # Ajout d'un fichier de Tracking

	pt.settings.blinking.active = True
	pt.process()

	assert len(pt.results["trc"]) == len(pt.results["blk"]), "Nombre de points différents entre la reconnexion et le tracking."
	check_output(output_folder, csv=[3], log=[1], json=[1])
	check_capsys(capsys, 17, [5, 6, 7, 9, 11, 12, 13, 14])


# --------------------------------------------------
def test_process_track_analysis(pt, sequential_timestamps, input_stack, output_folder):
	"""Le pipeline exporte les quatre tableaux et recalcule les fits quand la coupure change."""
	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, False, True, output_folder)
	ta = pt.settings.track_analysis
	ta.active = True
	pt.process()

	tracks = pd.read_csv(INPUT_DIR / "ref" / "stack-tracking-103.6_True_4_1.0_0.0_7-5.csv")
	spans = tracks.groupby("Track")["Plane"].agg(lambda planes: planes.max() - planes.min())
	assert set(pt.results["MSD"]["Track"]) == set(spans[spans > 0].index)
	assert set(pt.results["InD"]["Track"]) == set(pt.results["InV"]["Track"]) == set(spans[spans >= 4].index)
	assert set(pt.results["Fit"]["Track"]) == set(spans.index)
	for key in ("MSD", "InD", "InV", "Fit"):
		path = pt.results.output_name_by_key(key, output_folder, pt._timestamp)
		pd.testing.assert_frame_equal(pd.read_csv(path), pt.results[key], obj=key)

	ta["Last to Exclude"].value = int(spans.max())
	pt.process()
	assert (pt.results["Fit"].iloc[:, 6:] == -1).all().all()


# --------------------------------------------------
@pytest.mark.parametrize("is_3d, expected_msd, expected_speed", [
		pytest.param(False, 0.0256, 3.2, id="lateral"),
		pytest.param(True, 0.04, 4.0, id="with-axial-motion")])
def test_track_analysis_physical_units(pt, monkeypatch, is_3d, expected_msd, expected_speed):
	"""Vérifie les unités de MSD et de vitesse à partir de coordonnées XY en pixels et Z en nm."""
	planes = np.arange(1, 7)
	tracks = pd.DataFrame({"Track": 1, "Plane": planes, "Id": planes, "X": planes.astype(float), "Y": 0.0,
						   "Z":     120.0 * planes, "Integrated Intensity": 1.0, "Surface": 1})
	pt.results["trc"] = tracks
	pt.settings.track_analysis["3D"].value = is_3d
	monkeypatch.setattr(pt.results, "save", Mock())

	pt._track_analysis()

	assert pt.results["MSD"].iloc[0, 1] == pytest.approx(expected_msd)
	assert pt.results["Fit"]["Pow V (µm/s)"].iloc[0] == pytest.approx(expected_speed)
	assert pt.results["InV"]["Window 1 (µm/s)"].iloc[0] == pytest.approx(expected_speed)
	np.testing.assert_array_equal(pt.results["trc"]["Z"], 120.0 * planes)


# ==================================================
# endregion Billes et trajectoires
# ==================================================

# ==================================================
# endregion Traitements
# ==================================================

# ==================================================
# region Filtrage
# ==================================================


def test_disable_filters_clears_filtered_results(pt):
	"""Vérifie que désactiver le groupe vide les résultats filtrés et conserve les données et les critères."""
	pt.settings.filters["Plane"].active = True
	pt.settings.filters["Plane"].value = [2, 3]
	criteria = pt.settings.filters["Plane"].to_compact_dict()
	data = pd.DataFrame({"Plane": [1, 2, 3]})
	for key in pt.results:
		pt.results[key] = data.iloc[1:].copy() if key.startswith("f_") else data.copy()
	states = []
	pt.results.connect(lambda _: states.append(all(pt.results[key].empty for key in pt.results if key.startswith("f_"))))

	pt.settings.filters.active = False

	assert states == [True]
	for key in pt.results:
		if key.startswith("f_"): assert pt.results[key].empty
		else: pd.testing.assert_frame_equal(pt.results[key], data)
	assert pt.settings.filters["Plane"].to_compact_dict() == criteria
	pd.testing.assert_frame_equal(pt.results.localizations, data)
	pd.testing.assert_frame_equal(pt.results.tracks, data)

	pt.settings.filters.active = True
	assert states == [True]
	assert pt.settings.filters["Plane"].to_compact_dict() == criteria


# --------------------------------------------------
def test_change_active_filters_keeps_filtered_results(pt):
	"""Vérifie qu'un changement de critère du groupe actif conserve les résultats calculés."""
	data = pd.DataFrame({"Plane": [2]})
	pt.results["f_loc"] = data.copy()

	pt.settings.filters["Plane"].active = True
	pt.settings.filters["Plane"].value = [2, 3]

	pd.testing.assert_frame_equal(pt.results["f_loc"], data)


# --------------------------------------------------
def test_reset_filtered(capsys, pt):
	"""Vérifie la suppréssion des tableaux filtrés."""

	pt.results["loc"] = pd.DataFrame([1, 1])
	pt.results["dft"] = pd.DataFrame([1, 2])
	pt.results["bds"] = pd.DataFrame([1, 3])
	pt.results["blk"] = pd.DataFrame([1, 4])
	pt.results["trc"] = pd.DataFrame([1, 5])
	pt.results["MSD"] = pd.DataFrame([1, 6])
	pt.results["InD"] = pd.DataFrame([1, 7])
	pt.results["InV"] = pd.DataFrame([1, 7])
	pt.results["Fit"] = pd.DataFrame([1, 8])
	pt.results["f_loc"] = pd.DataFrame([1, 9])
	pt.results["f_blk"] = pd.DataFrame([1, 10])
	pt.results["f_trc"] = pd.DataFrame([1, 11])
	pt.results["f_MSD"] = pd.DataFrame([1, 12])
	pt.results["f_InD"] = pd.DataFrame([1, 13])
	pt.results["f_InV"] = pd.DataFrame([1, 13])
	pt.results["f_Fit"] = pd.DataFrame([1, 14])

	pt.reset_filtered()
	for key in pt.results:
		if key.startswith("f_"): assert pt.results[key].empty, "Le Dataframe devrait être vide."
		else: assert not pt.results[key].empty, "Le Dataframe doit subsister."


# --------------------------------------------------
def test_reset_filtered_saves_only_filters(pt, tmp_path):
	"""Vérifie que Reset cible le traitement chargé et conserve les autres groupes."""
	pt._path = str(tmp_path)
	pt._timestamp = "20260101_000000"
	current = pt._output_name("settings", "json")
	newer = tmp_path / "settings-20260102_000000.json"
	initial = pt.settings.to_compact_dict()
	FileIO.save_json(current, initial)
	FileIO.save_json(newer, initial)

	pt.settings.filters["Plane"].active = True
	pt.settings.hr["Ratio"].value = 8
	pt.reset_filtered()

	assert FileIO.open_json(newer) == initial
	actual = FileIO.open_json(current)
	assert actual["PALM Tracer Settings"]["Filters"] == pt.settings.filters.to_compact_dict()
	assert actual["PALM Tracer Settings"]["HR"] == initial["PALM Tracer Settings"]["HR"]
	assert not pt.settings.filters["Plane"].active


# --------------------------------------------------
@pytest.mark.parametrize("last", [True, False], ids=["latest-results", "original-results"])
def test_update_filtered_publishes_once(pt, monkeypatch, last):
	"""Vérifie que les résultats de tous les filtres sont publiés ensemble après leur mise à jour."""
	data = pd.DataFrame({"Value": [1, 2]})
	for key in ("loc", "trc", "MSD", "InD", "InV", "Fit"): pt.results[key] = data.copy()
	monkeypatch.setattr(pt.filtering, "localization", lambda frame: frame.iloc[:1].copy())
	monkeypatch.setattr(pt.filtering, "tracking", lambda frame: frame.iloc[:1].copy())
	monkeypatch.setattr(pt.filtering, "track_analysis", lambda tracks, msd, ind, inv, fit: (tracks, msd, ind, inv, fit))
	monkeypatch.setattr(pt, "save_setting_group", Mock())
	states: list[tuple[int, int]] = []
	pt.results.connect(lambda _: states.append((len(pt.results["f_loc"]), len(pt.results["f_trc"]))))
	pt.update_filtered(last)
	assert states == [(1, 1)]


# --------------------------------------------------
def test_update_filtered(capsys, pt, input_stack, output_folder):
	"""Vérifie la mise à jour des tableaux filtrés."""
	pt.update_filtered()  # .			Tout est vide
	pt.settings.filters["Save"].value = True
	pt.update_filtered()  # .			Tout est vide, mais je demande à enregistrer

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, False, output_folder)  # Ajout d'un fichier de localisations et de tracking

	pt.process()
	pt.update_filtered()  # .			Maintenant, il va recalculer les filtres (il n'y en aura aucun de toute façon).
	check_output(output_folder, csv=[2], log=[1], json=[1])  # Il n'a rien enregistré, car les filtres n'ont pas fait de changement.


# --------------------------------------------------
@pytest.mark.parametrize("key, filter_name", [
		pytest.param("loc", "Plane", id="localizations-plane"),
		pytest.param("trc", "Plane", id="tracks-plane"),
		pytest.param("trc", "Track", id="tracks-id")])
def test_update_button_does_not_accumulate_filters(qtbot, pt, key, filter_name):
	"""Vérifie que deux clics sur Update repartent des données originales lorsque le filtre est élargi."""
	filters = pt.settings.filters
	qtbot.addWidget(filters.get_ui("test").widget)
	pt.connect_filters_button("test")
	button = filters.buttons["test"]["update"]
	source = pd.DataFrame({"Plane": [1, 2, 3], "Track": [1, 2, 3], "X": [0.0, 1.0, 2.0], "Y": [0.0, 1.0, 2.0]})
	pt.results[key] = source.copy()
	selected_filter = filters[filter_name] if filter_name == "Plane" else filters.tracking[filter_name]
	selected_filter.active = True

	selected_filter.value = [1, 1] if filter_name == "Plane" else "1"
	button.click()
	pd.testing.assert_frame_equal(pt.results[f"f_{key}"], source.iloc[:1])

	# Le deuxième résultat reste partiel pour ne pas déclencher le repli vers le parent.
	selected_filter.value = [1, 2] if filter_name == "Plane" else "1-2"
	button.click()
	pd.testing.assert_frame_equal(pt.results[f"f_{key}"], source.iloc[:2])
	pd.testing.assert_frame_equal(pt.results[key], source)


# --------------------------------------------------
def test_update_filtered_saves_only_filters(pt, tmp_path):
	"""Vérifie qu'Update enregistre les filtres sans capturer les autres modifications."""
	pt._path = str(tmp_path)
	pt._timestamp = "20260102_000000"
	settings_file = pt._output_name("settings", "json")
	initial = pt.settings.to_compact_dict()
	FileIO.save_json(settings_file, initial)

	pt.settings.filters["Plane"].active = True
	pt.settings.hr["Ratio"].value = 8
	pt.settings.calibration["Pixel Size"].value = 320
	pt.update_filtered()

	actual = FileIO.open_json(settings_file)
	assert actual["PALM Tracer Settings"]["Filters"] == pt.settings.filters.to_compact_dict()
	assert actual["PALM Tracer Settings"]["HR"] == initial["PALM Tracer Settings"]["HR"]
	assert actual["PALM Tracer Settings"]["Calibration"] == initial["PALM Tracer Settings"]["Calibration"]


# --------------------------------------------------
def test_save_filtered(capsys, pt, input_stack, output_folder):
	"""Vérifie la mise à jour des tableaux filtrés."""
	pt._path = OUTPUT_DIR
	pt.update_filtered()  # .				Tout est vide
	pt.settings.filters["Save"].value = True
	pt.update_filtered()  # .				Tout est vide, mais je demande à enregistrer

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, False, output_folder)  # .	Ajout d'un fichier de localisations et de tracking

	pt.results["loc"] = pd.read_csv(INPUT_DIR / "ref" / "stack-localizations-103.6_True_4_1.0_0.0_7.csv")
	pt.settings.filters["Plane"].active = True
	pt.settings.filters["Plane"].value = [2, 3]
	pt.update_filtered()  # .				Il va recalculer les filtres.
	check_output(output_folder, csv=[1])  # Il a enregistré la version filtrée.


# --------------------------------------------------
def test_connect_filters_button(qtbot, capsys, pt):
	"""Vérifie la connexion des boutons de filtrage."""
	pt.settings.get_ui("test")
	pt.connect_filters_button("test")


# --------------------------------------------------
def test_filter_localization(capsys, pt, sequential_timestamps, input_stack, output_folder):
	"""Vérifie le filtrage complet lors de l'exécution."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, False, output_folder)  # Ajout d'un fichier de localisations et de tracking

	f = pt.settings.filters
	fl = f.localization
	f["Plane"].active = True
	f["Plane"].value = [1, 9]  # .			Suppression du dernier plan uniquement 411/451 : 40 suppression(s)
	fl["Intensity"].active = True
	fl["Intensity"].value = [100, 20000]  # 391/411 : 20 suppression(s)
	fl["Sigma X"].active = True
	fl["Sigma X"].value = [0, 10]  # .		Aucune suppression
	fl["Sigma Y"].active = True
	fl["Sigma Y"].value = [0, 10]  # .		Aucune suppression
	fl["Circularity"].active = True  # .	Aucune suppression
	fl["Theta"].active = True
	fl["Theta"].value = [-60, 60]  # .		346/391 : 45 suppression(s)
	fl["Z"].active = True  # .				Aucune suppression
	fl["XY Quality"].active = True
	fl["XY Quality"].value = [0.05, 10]  # .	345/366 : 1 suppression(s)
	pt.process()
	check_output(output_folder, csv=[2], log=[1], json=[1], clean=False)  # Il n'a pas enregistré le résultat du filtre
	check_capsys(capsys, 17, [5, 8, 9, 10, 11, 12, 13, 14])

	pt.settings.filters["Save"].value = True
	pt.process()  # Second passage avec enregistrement
	check_output(output_folder, csv=[3], log=[1], json=[1])
	check_capsys(capsys, 18, [5, 9, 10, 11, 12, 13, 14, 15])


# --------------------------------------------------
def test_filter_track_analysis(pt, sequential_timestamps, input_stack, output_folder):
	"""Vérifie le filtrage complet lors de l'exécution."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, False, True, output_folder)  # Ajout d'un fichier de tracking

	pt.settings.track_analysis.active = True
	pt.settings.track_analysis["Fit Length"].value = 2

	ft = pt.settings.filters.tracking
	ft["Length"].active = True
	ft["Length"].value = [3, 10000]
	ft["Instant D"].active = True
	ft["Instant D"].value = [0.01, 5]
	ft["D Coeff"].active = True
	ft["D Coeff"].value = [1, 5]
	ft["Speed"].active = True
	ft["Speed"].value = [-10, 10]
	ft["Alpha"].active = True
	ft["Confinement"].value = [-10, 10]
	pt.process()

	check_output(output_folder, csv=[6], log=[1], json=[1], clean=False)  # Il n'a pas enregistré le résultat du filtre

	pt.settings.filters["Save"].value = True
	pt.process()
	# Vérifié indépendamment avec les deux premiers lags du MSD et les fenêtres de trois points :
	# Diffusion initiale entre 1 et 5 µm²/s et au plus 50 % des diffusions instantanées hors ]0,01 ; 5[.
	expected_ids = {36, 89, 139, 183}
	tracks = pd.read_csv(INPUT_DIR / "ref" / "stack-tracking-103.6_True_4_1.0_0.0_7-5.csv")
	expected_tracks = tracks[tracks["Track"].isin(expected_ids)]
	pd.testing.assert_frame_equal(pt.results.tracks, expected_tracks)
	assert all(set(table["Track"]) == expected_ids for table in pt.results.track_analysis.values())

	check_output(output_folder, csv=[11], log=[1], json=[1], clean=False)  # Track + 2 analyses de trajectoires, leurs versions filtrées et le meta = 9

	# Filtre massif plus rien à la sortie
	pt.settings.filters["Tracks"]["Length"].value = [42, 10000]
	pt.process()
	assert len(pt.results["f_trc"]) == 0, f"Il reste {len(pt.results.tracks)} points au lieu de 0 sur les trajectoires."
	assert len(pt.results["f_MSD"]) == 0, f"Il reste {len(pt.results.track_analysis['MSD'])} trajectoires au lieu de 0."
	assert pt.results["f_InV"].empty
	assert all(table.empty for table in pt.results.track_analysis.values())


# --------------------------------------------------
def test_filter_track_analysis_skips_csv_without_columns(pt, tmp_path):
	"""Vérifie que seuls les résultats filtrés disposant de colonnes sont exportés."""
	timestamp = "20260101_000000"
	pt._path = str(tmp_path)
	pt._timestamp = timestamp
	pt.settings.track_analysis.active = True
	pt.settings.filters["Save"].value = True
	track_filter = pt.settings.filters.tracking["Track"]
	track_filter.active = True
	track_filter.value = "1"
	tracks = pd.DataFrame({"Track": [1, 2], "Plane": [1, 1]})
	fits = pd.DataFrame({"Track": [1, 2], "Length": [1, 1]})
	pt.results["trc"] = tracks
	pt.results["Fit"] = fits
	step = Step("track_analysis", ["MSD", "InD", "InV", "Fit"], Mock(), pt.filtering.track_analysis)

	pt._process_step(step, None, False)

	for key, expected in (("f_trc", tracks.iloc[:1]), ("f_Fit", fits.iloc[:1])):
		path = pt.results.output_name_by_key(key, tmp_path, timestamp)
		pd.testing.assert_frame_equal(pd.read_csv(path), expected)
	for key in ("f_MSD", "f_InD", "f_InV"):
		assert not pt.results.output_name_by_key(key, tmp_path, timestamp).exists()


# ==================================================
# endregion Filtrage
# ==================================================

# ==================================================
# region Visualisation
# ==================================================

# ==================================================
# region Galeries
# ==================================================
def test_process_gallery(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de visualization HR."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, False, output_folder)  # Ajout d'un fichier de localisations

	pt.settings.gallery.active = True
	pt.process()

	# Dimension 270 (30 ROI / lignes(colonnes) * taille de ROI de 9) et 1 frame (30 * 30 = 900 / frame et environ 450 en entrée)
	res, ref = FileIO.open_tif(str(list(output_folder.glob("*.tif"))[0])).shape, (1, 270, 270)
	assert res == ref, f"Résultat incorrect.\tAttendu : {ref}\tObtenu : {res}"
	check_output(output_folder, csv=[2], log=[1], json=[1], tif=[1])
	check_capsys(capsys, 17, [5, 7, 8, 9, 10, 11, 13, 14])


# ==================================================
# endregion Galeries
# ==================================================

# ==================================================
# region Graphiques
# ==================================================
@pytest.mark.parametrize("mode, source_type, source", [
		pytest.param(mode, source_type, source, id=f"{mode_name}-{type_name}-{source}")
		for mode, mode_name in enumerate(("histogram", "scatter", "dual"))
		for source_type, type_name in enumerate(("localizations", "tracks"))
		for source in DATA_SRC["Localization" if source_type == 0 else "Tracking Scatter" if mode == 1 else "Tracking"]
		if mode != 2 or source not in DATA_SRC["No Dual"]])
def test_graph(mode, source_type, source, input_stack):
	"""Construit une figure pour chaque source A de chaque domaine et mode, avec une source B fixe en Dual."""
	pt = get_fake_pt(input_stack)
	# Les points et leurs analyses partagent les mêmes identifiants ; toutes les grandeurs d'ajustement sont disponibles.
	pt.results["f_blk"] = pd.DataFrame({"Track": [7, 7, 12, 12], "Plane": [1, 3, 2, 3], "Integrated Intensity": [10, 30, 20, 40]})
	pt.results["MSD"] = pd.DataFrame({"Track": [7, 12], "Lag 1 (µm²)": [1.0, 3.0], "Lag 2 (µm²)": [2.0, 4.0]})
	pt.results["InD"] = pd.DataFrame({"Track": [7, 12], "Window 1 (µm²/s)": [1.0, 3.0], "Window 2 (µm²/s)": [2.0, 4.0]})
	pt.results["InV"] = pd.DataFrame({"Track": [7, 12], "Window 1 (µm/s)": [-1.0, 3.0], "Window 2 (µm/s)": [0.0, 4.0]})
	fit_columns = {name: [1.0, 2.0] for name in DATA_SRC["Tracking"] if name not in {"Length", "Length On", "Length Off", "MSD", "Instant D", "Instant V"}}
	pt.results["Fit"] = pd.DataFrame({"Track": [7, 12], **fit_columns})
	s = pt.settings.graph
	s["Mode"].value, s["Type"].value = mode, source_type
	source_a = cast(Combo, s["Source"])
	source_a.value = source_a.items.index(source)
	if mode == 2:
		source_b = cast(Combo, s["Source B"])
		source_b.value = source_b.items.index("X" if source_type == 0 else "Total Intensity")
	figure = pt.graph()
	# Instant D rassemble les fenêtres : une valeur par track en B ne peut pas être associée à ce vecteur.
	if mode == 2 and source_type == 1 and source == "Instant D":
		assert not figure.data
		assert figure.layout.annotations[0].text == "No valid data."
	else:
		assert figure.data
		trace = figure.data[0]
		assert isinstance(trace, (go.Histogram, go.Scatter, go.Scattergl))
		assert trace.type == ("histogram", "scatter", "scattergl")[mode]
		assert len(trace.x) > 0
	assert source in figure.layout.title.text


# --------------------------------------------------
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_log_data(log_scale):
	"""Vérifie le logarithme et les valeurs non positives sans modifier le tableau reçu."""
	points = np.array([-1.0, 0.0, 0.1, 10.0, np.nan])
	original = points.copy()
	expected = [np.nan, np.nan, -1.0, 1.0, np.nan] if log_scale else points
	np.testing.assert_allclose(PALMTracer._log_data(points, log_scale), expected, equal_nan=True)
	np.testing.assert_array_equal(points, original)


# --------------------------------------------------
@pytest.mark.parametrize("missing_column", [pytest.param(False, id="paired-values"), pytest.param(True, id="missing-source")])
def test_get_graph_data_dual_localizations(pt, missing_column):
	"""Vérifie l'ordre des sources et les métadonnées du Dual des localisations."""
	pt.results["loc"] = pd.DataFrame({"Sigma X": [1.0, 2.0, 3.0], "Sigma Y": [4.0, 5.0, 6.0]})
	if missing_column: pt.results["loc"] = pt.results["loc"].drop(columns="Sigma X")
	s = pt.settings.graph
	s["Mode"].value = 2
	s["Source"].value = cast(Combo, s["Source"]).items.index("Sigma X")
	s["Source B"].value = cast(Combo, s["Source B"]).items.index("Sigma Y")
	graph_data = pt._get_graph_data()
	assert graph_data["title"] == "Localizations Sigma X / Sigma Y"
	assert graph_data["xlabel"] == "Sigma X"
	assert graph_data["ylabel"] == "Sigma Y"
	np.testing.assert_array_equal(graph_data["data"], [] if missing_column else [[1, 2, 3], [4, 5, 6]])


# --------------------------------------------------
@pytest.mark.parametrize("source, expected", [
		pytest.param("Length", [[7.0, 10.0], [11.0, 20.0]], id="total-duration"),
		pytest.param("Length On", [[2.5, 10.0], [1.0, 20.0]], id="present-duration"),
		pytest.param("Length Off", [[2.0, 10.0], [4.0, 20.0]], id="absent-duration")])
def test_get_graph_data_dual_tracks(source, expected, input_stack):
	"""Vérifie la mise en correspondance des données par identifiant de trajectoire."""
	pt = get_fake_pt(input_stack)
	pt.results["f_blk"] = pd.DataFrame({"Track": [1, 1, 1, 1, 1, 2, 2, 2, 3, 3], "Plane": [1, 2, 5, 6, 7, 10, 12, 20, 4, 5], })
	pt.results["Fit"] = pd.DataFrame({"Track": [2, 1, 4], "Init Quality": [20.0, 10.0, 40.0]})

	s = pt.settings.graph
	s["Type"].value = 1
	s["Mode"].value = 2
	source_a = cast(Combo, s["Source"])
	source_b = cast(Combo, s["Source B"])
	source_b.value = source_b.items.index("Init Quality")

	source_a.value = source_a.items.index(source)
	graph_data = pt._get_graph_data()
	assert graph_data["title"] == f"Tracks {source} / Init Quality"
	assert graph_data["xlabel"] == source
	assert graph_data["ylabel"] == "Init Quality"
	np.testing.assert_array_equal(graph_data["data"], np.asarray(expected).T)


# --------------------------------------------------
@pytest.mark.parametrize("source_b", [pytest.param("Instant D", id="incompatible-dimensions"), pytest.param("Init Quality", id="no-common-track")])
def test_get_graph_data_dual_tracks_empty(pt, source_b):
	"""Renvoie des données vides quand les sources ne peuvent pas être associées."""
	pt.results["trc"] = pd.DataFrame({"Track": [1, 1], "Plane": [1, 2]})
	pt.results["Fit"] = pd.DataFrame({"Track": [2], "Init Quality": [1.0]})
	pt.results["InD"] = pd.DataFrame({"Track": [1], "Window 1 (µm²/s)": [1.0]})
	s = pt.settings.graph
	s["Type"].value, s["Mode"].value = 1, 2
	s["Source"].value = cast(Combo, s["Source"]).items.index("Length")
	s["Source B"].value = cast(Combo, s["Source B"]).items.index(source_b)
	assert pt._get_graph_data()["data"].size == 0


# --------------------------------------------------
@pytest.mark.parametrize("source_type, mode, method, expected_args", [
		pytest.param(0, 0, "_get_localization_graph_data", ("X", 0, True), id="localizations-histogram"),
		pytest.param(0, 1, "_get_localization_graph_data", ("X", 1, True), id="localizations-scatter"),
		pytest.param(1, 0, "_get_track_graph_data", ("X", True, False), id="tracks-histogram"),
		pytest.param(1, 1, "_get_track_scatter_data", ("X", True), id="tracks-scatter"),
		pytest.param(1, 2, "_get_track_graph_data", ("X", True, True), id="tracks-dual")])
def test_get_graph_data_from_src(pt, monkeypatch, source_type, mode, method, expected_args):
	"""Vérifie uniquement l'aiguillage et la transmission des paramètres, sans refaire les calculs des sources."""
	graph_data = {"data": np.array([1.0]), "title": "Prepared data"}
	calls = []

	# --------------------------------------------------
	def prepare(*args):
		"""Conserve les paramètres reçus et renvoie le dictionnaire préparé."""
		calls.append(args)
		return graph_data

	monkeypatch.setattr(pt, method, prepare)
	pt.settings.graph["Mode"].value = mode
	assert pt._get_graph_data_from_src(source_type, "X", True, mode == 2) is graph_data
	assert calls == [expected_args]


# --------------------------------------------------
@pytest.mark.parametrize("mode", [pytest.param(0, id="histogram"), pytest.param(1, id="scatter"), pytest.param(2, id="dual")])
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_get_localization_graph_data(pt, mode, log_scale):
	"""Vérifie les valeurs individuelles, les moyennes avant logarithme et les plans vides."""
	pt.results["loc"] = pd.DataFrame({"Plane": [3, 1, 1, 3], "Integrated Intensity": [0.0, 1.0, 9.0, np.inf]})
	graph_data = pt._get_localization_graph_data("Integrated Intensity", mode, log_scale)
	if mode == 1: expected = [[1, 2, 3], [np.log10(5), np.nan, np.nan] if log_scale else [5, np.nan, 0]]
	else: expected = [np.nan, 0, np.log10(9), np.inf] if log_scale else [0, 1, 9, np.inf]
	np.testing.assert_allclose(graph_data["data"], expected, equal_nan=True)
	assert ("fit_limit" in graph_data) == (mode == 0 and not log_scale)
	if "fit_limit" in graph_data: assert graph_data["fit_limit"] == -1.0
	if mode == 1:
		assert graph_data["xlabel"] == "Plane"
		assert graph_data["ylabel"] == "Integrated Intensity"
	assert graph_data["title"] == "Localizations Integrated Intensity" + (" Mean per Plane" if mode == 1 else "")


# --------------------------------------------------
@pytest.mark.parametrize("mode", [pytest.param(0, id="histogram"), pytest.param(1, id="scatter")])
def test_get_localization_graph_data_count(pt, mode):
	"""Vérifie les comptes par plan, y compris zéro sur un plan sans localisation."""
	pt.results["loc"] = pd.DataFrame({"Plane": [3, 1, 1, 3]})
	graph_data = pt._get_localization_graph_data("Count per Plane", mode, False)
	np.testing.assert_array_equal(graph_data["data"], [[1, 2, 3], [2, 0, 2]])
	assert graph_data["title"] == "Localizations Count per Plane"


# --------------------------------------------------
@pytest.mark.parametrize("mode", [pytest.param(0, id="histogram"), pytest.param(1, id="scatter")])
def test_get_localization_graph_data_empty(pt, mode):
	"""Accepte des résultats de localisation vides."""
	graph_data = pt._get_localization_graph_data("X", mode, False)
	assert graph_data["data"].shape == (0,)
	assert graph_data["title"] == "Localizations X"


# --------------------------------------------------
def test_get_localization_graph_data_missing_column(pt):
	"""Renvoie des données vides si la grandeur demandée n'existe pas."""
	pt.results["loc"] = pd.DataFrame({"Plane": [1], "X": [2.0]})
	graph_data = pt._get_localization_graph_data("Unknown", 0, False)
	assert graph_data["data"].shape == (0,)
	assert graph_data["title"] == "Localizations Unknown"


# --------------------------------------------------
@pytest.mark.parametrize("source, key, prefix, unit, xlabel, ylabel", [
		pytest.param("MSD", "MSD", "Lag", "µm²", "Lag (planes)", "MSD (µm²)", id="msd"),
		pytest.param("Instant D", "InD", "Window", "µm²/s", "Window", "Instant D (µm²/s)", id="instant-diffusion")])
@pytest.mark.parametrize("mean", [pytest.param(False, id="per-track"), pytest.param(True, id="mean")])
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_get_track_scatter_data(pt, source, key, prefix, unit, xlabel, ylabel, mean, log_scale):
	"""Vérifie l'ordre des steps/fenêtres, les absences et la moyenne avant logarithme."""
	third_value = 6.0 if source == "MSD" else 1e-5
	pt.results[key] = pd.DataFrame({"Track":                [12, 7], f"{prefix} 3 ({unit})": [third_value, -1.0], f"{prefix} 1 ({unit})": [0.0, 2.0],
									f"{prefix} 4 ({unit})": [np.inf, np.nan], f"{prefix} 0 ({unit})": [99, 99], "Unrelated": [99, 99]})
	src = source + (" Mean" if mean else "")
	graph_data = pt._get_track_scatter_data(src, log_scale)
	values = np.array([1, np.nan, third_value, np.nan] if mean else [[0, np.nan, third_value, np.nan], [2, np.nan, np.nan, np.nan]])
	if log_scale:
		with np.errstate(divide="ignore", invalid="ignore"): values = np.where(values > 0, np.log10(values), np.nan)
	expected = np.vstack(([1, 2, 3, 4], values)) if mean else np.stack((np.tile([1, 2, 3, 4], (2, 1)), values), axis=1)
	np.testing.assert_allclose(graph_data["data"], expected, equal_nan=True)
	assert graph_data["title"] == f"Tracks {src}"
	assert graph_data["xlabel"] == xlabel
	assert graph_data["ylabel"] == (f"log10({ylabel})" if log_scale else ylabel)
	assert graph_data.get("names") == (None if mean else ["Track 12", "Track 7"])


# --------------------------------------------------
@pytest.mark.parametrize("source, method, expected_args, expected_names, ylabel", [
		pytest.param("Integrated Intensity", "_get_track_intensity_data", (False,), ["Track 12", "Track 7"], "Integrated Intensity", id="intensity"),
		pytest.param("Integrated Intensity Mean", "_get_track_intensity_data", (True,), None, "Integrated Intensity", id="mean-intensity"),
		pytest.param("Track Count", "_get_track_count_data", (), ["In Progress", "Present", "Absent"], "Track Count", id="count")])
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_get_track_scatter_data_metadata(pt, monkeypatch, source, method, expected_args, expected_names, ylabel, log_scale):
	"""Vérifie les libellés, les noms et la délégation aux calculs d'intensité ou de comptage."""
	pt.results["trc"] = pd.DataFrame({"Track": [12, 7, 12]})
	data = np.array([1.0])
	calls = []

	# --------------------------------------------------
	def prepare(*args):
		"""Conserve les paramètres transmis au calcul des données."""
		calls.append(args)
		return data

	monkeypatch.setattr(pt, method, prepare)
	graph_data = pt._get_track_scatter_data(source, log_scale)
	assert graph_data["data"] is data
	assert calls == [expected_args + (log_scale,)]
	assert graph_data["title"] == f"Tracks {source}"
	assert graph_data["xlabel"] == "Plane"
	assert graph_data["ylabel"] == (f"log10({ylabel})" if log_scale else ylabel)
	assert graph_data.get("names") == expected_names


# --------------------------------------------------
@pytest.mark.parametrize("source", [
		pytest.param("MSD", id="msd"), pytest.param("Instant D Mean", id="mean-diffusion"),
		pytest.param("Integrated Intensity", id="intensity"), pytest.param("Track Count", id="count")])
def test_get_track_scatter_data_empty(pt, source):
	"""Accepte les résultats de tracking ou les analyses absents avec des données vides."""
	graph_data = pt._get_track_scatter_data(source, False)
	assert graph_data["data"].size == 0
	assert graph_data["title"] == f"Tracks {source}"


# --------------------------------------------------
@pytest.mark.parametrize("source, columns", [
		pytest.param("MSD", {"Track": [1], "Unrelated": [2]}, id="missing-lag"),
		pytest.param("MSD", {"Track": [1], "Step 1": [2]}, id="old-msd-header"),
		pytest.param("Instant D", {"Track": [1], "Window 1": [2]}, id="unitless-diffusion-header"),
		pytest.param("Instant D", {"Window 1 (µm²/s)": [2]}, id="missing-track-id"),
		pytest.param("Integrated Intensity", {"Track": [1], "Plane": [1]}, id="missing-intensity"),
		pytest.param("Track Count", {"Track": [1]}, id="missing-plane")])
def test_get_track_scatter_data_missing_columns(pt, source, columns):
	"""Renvoie des données vides si les colonnes nécessaires ne sont pas disponibles."""
	key = "MSD" if source == "MSD" else "InD" if source == "Instant D" else "trc"
	pt.results[key] = pd.DataFrame(columns)
	assert pt._get_track_scatter_data(source, False)["data"].size == 0


# --------------------------------------------------
@pytest.mark.parametrize("source", [pytest.param("Unknown", id="unknown-source"), pytest.param("Track Count Mean", id="unsupported-mean")])
def test_get_track_scatter_data_unknown_source(pt, source):
	"""Renvoie un dictionnaire minimal pour les sources non prises en charge."""
	graph_data = pt._get_track_scatter_data(source, False)
	assert set(graph_data) == {"data", "title"}
	assert graph_data["data"].shape == (0,)
	assert graph_data["title"] == f"Tracks {source}"


# --------------------------------------------------
@pytest.mark.parametrize("source, msd_step, expected_title, expected_data", [
		pytest.param("MSD", 5, "Tracks MSD Lag 5", [[81, 0.14]], id="msd-step-5"),
		pytest.param("Instant D", 1, "Tracks Instant D", [4.51, 1.37, 3.04, 1.13, 1e-06, 1.99, 1e-06, 2.34, 0.81, 4.02,
														  4.26, 1.31, 6.37, 0.60, 2.22, 4.83, 0.27, 0.96, 5.41, 9.19, 0.60, 1.24, 0.54, 2.43, 2.23, 1.61,
														  3.05],
					 id="instant-diffusion"),
		pytest.param("Init Quality", 1, "Tracks Init Quality", [[35, 1], [37, 1], [66, 1], [75, 1], [81, 1], [83, 1], [102, 1], [114, 1],
																[131, 1], [152, 1], [158, 1], [165, 1], [176, 1], [220, 1]], id="fit-error")])
def test_get_track_graph_data(source, msd_step, expected_title, expected_data, input_stack):
	"""Vérifie les valeurs des analyses utilisées en histogramme ou en Dual."""
	pt = get_fake_pt(input_stack)
	pt.settings.graph["MSD Lag"].value = msd_step
	graph_data = pt._get_track_graph_data(source, False, False)
	assert graph_data["title"] == expected_title
	np.testing.assert_array_equal(graph_data["data"], expected_data)


# --------------------------------------------------
@pytest.mark.parametrize("source", [pytest.param("MSD", id="msd"), pytest.param("Instant D", id="diffusion"), pytest.param("Init Quality", id="fit")])
def test_get_track_graph_data_empty(pt, source):
	"""Accepte des analyses de trajectoire vides."""
	graph_data = pt._get_track_graph_data(source, False, False)
	assert graph_data["data"].shape == (0,)
	assert graph_data["title"] == f"Tracks {source}"


# --------------------------------------------------
@pytest.mark.parametrize("source, msd_step, expected_title", [
		pytest.param("MSD", 9, "Tracks MSD Lag 9", id="missing-msd-step"),
		pytest.param("Unknown", 1, "Tracks Unknown", id="missing-fit-column")])
def test_get_track_graph_data_missing_column(source, msd_step, expected_title, input_stack):
	"""Renvoie des données vides si le step ou la colonne d'analyse n'existe pas."""
	pt = get_fake_pt(input_stack)
	pt.settings.graph["MSD Lag"].value = msd_step
	graph_data = pt._get_track_graph_data(source, False, False)
	assert graph_data["data"].shape == (0,)
	assert graph_data["title"] == expected_title


# --------------------------------------------------
@pytest.mark.parametrize("source, expected_limit, expected_bins", [
		pytest.param("Instant D", 1e-5, None, id="instant-diffusion"),
		pytest.param("Init D (µm²/s)", 1e-5, None, id="diffusion"),
		pytest.param("Lin D (µm²/s)", 1e-5, None, id="diffusion-slope"),
		pytest.param("MSD", -1.0, None, id="msd"),
		pytest.param("Length", None, -1, id="length"),
		pytest.param("Init Quality", None, None, id="fit-error")])
@pytest.mark.parametrize("mode", [pytest.param(0, id="histogram"), pytest.param(2, id="dual")])
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_get_track_graph_data_options(pt, source, expected_limit, expected_bins, mode, log_scale):
	"""Vérifie les seuils d'ajustement dans les unités reçues et les classes entières des longueurs."""
	pt.settings.graph["Mode"].value = mode
	graph_data = pt._get_track_graph_data(source, log_scale, mode == 2)
	if mode != 0 or (source == "MSD" and log_scale): expected_limit = None
	elif log_scale and expected_limit is not None: expected_limit = -5.0
	assert graph_data.get("fit_limit") == expected_limit
	assert graph_data.get("bins") == expected_bins


# --------------------------------------------------
@pytest.mark.parametrize("source, with_track_ids, expected_data", [
		pytest.param("Length", True, [[1, 99], [2, 2], [3, 2], [4, 2], [5, 2], [6, 2], [7, 2], [8, 2], [9, 2]], id="total-duration-with-track-ids"),
		pytest.param("Length", False, [99, 2, 2, 2, 2, 2, 2, 2, 2], id="total-duration"),
		pytest.param("Length On", False, [1, 1, 2, 2, 2, 2, 2, 2, 2, 2], id="present-segments"),
		pytest.param("Length Off", False, [97], id="absent-segments")])
def test_get_track_length_data(source, with_track_ids, expected_data, input_stack):
	"""Vérifie les durées totales, les segments On/Off et les durées associées aux identifiants."""
	pt = get_fake_pt(input_stack)
	np.testing.assert_array_equal(pt._get_track_length_data(source, with_track_ids), expected_data)


# --------------------------------------------------
def test_get_track_length_data_empty(pt):
	"""Accepte l'absence de trajectoires."""
	assert pt._get_track_length_data("Length", False).shape == (0,)


# --------------------------------------------------
def test_get_track_length_data_unknown_source(input_stack):
	"""Renvoie des durées vides pour une source de longueur non prise en charge."""
	pt = get_fake_pt(input_stack)
	assert pt._get_track_length_data("Length New", False).shape == (0,)


# --------------------------------------------------
@pytest.mark.parametrize("with_track_ids, expected_shape", [pytest.param(False, (0,), id="durations"), pytest.param(True, (0, 2), id="track-duration-pairs")])
def test_get_track_length_data_without_absence(pt, with_track_ids, expected_shape):
	"""Ne crée pas de segment absent pour les trajectoires présentes sur tous leurs plans."""
	pt.results["trc"] = pd.DataFrame({"Track": [1, 1, 2, 2], "Plane": [1, 2, 4, 5]})
	assert pt._get_track_length_data("Length Off", with_track_ids).shape == expected_shape


# --------------------------------------------------
@pytest.mark.parametrize("mean", [pytest.param(False, id="per-track"), pytest.param(True, id="mean")])
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_get_track_intensity_data(pt, mean, log_scale):
	"""Vérifie les doublons moyennés, les échecs exclus et les trous aux plans réels."""
	pt.results["trc"] = pd.DataFrame({"Track":                [12, 7, 7, 7, 12, 7, 12], "Plane": [2, 1, 1, 3, 4, 4, 4],
									  "Integrated Intensity": [20, 10, 30, 0, 40, -1, 60]})
	expected = np.array([[1, 2, 3, 4], [20, 20, 0, 50]] if mean else
						[[[2, np.nan, 4, np.nan], [20, np.nan, 50, np.nan]], [[1, np.nan, 3, 4], [20, np.nan, 0, np.nan]]], dtype=float)
	if log_scale:
		values = expected[1] if mean else expected[:, 1]
		with np.errstate(divide="ignore", invalid="ignore"): values[:] = np.where(values > 0, np.log10(values), np.nan)
	np.testing.assert_allclose(pt._get_track_intensity_data(mean, log_scale), expected, equal_nan=True)


# --------------------------------------------------
@pytest.mark.parametrize("log_scale", [pytest.param(False, id="linear"), pytest.param(True, id="logarithmic")])
def test_get_track_count_data(pt, log_scale):
	"""Compte les tracks présents et absents sans compter deux fois les doublons ni exclure les intensités invalides."""
	pt.results["trc"] = pd.DataFrame({"Track": [7, 7, 7, 12, 12], "Plane": [1, 1, 3, 2, 3], "Integrated Intensity": [-1, -1, np.nan, 0, np.inf]})
	expected = np.array([[[1, 2, 3], [1, 2, 2]], [[1, 2, 3], [1, 1, 2]], [[1, 2, 3], [0, 1, 0]]], dtype=float)
	if log_scale:
		with np.errstate(divide="ignore", invalid="ignore"): expected[:, 1] = np.where(expected[:, 1] > 0, np.log10(expected[:, 1]), np.nan)
	np.testing.assert_allclose(pt._get_track_count_data(log_scale), expected, equal_nan=True)


# --------------------------------------------------
def test_process_visualization_graph(capsys, pt, input_stack, output_folder):
	"""Vérifie le process de visualization de graph."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, True, output_folder)  # Ajout d'un fichier de localisations et de tracking

	pt.settings.graph.active = True
	pt.process()

	check_output(output_folder, csv=[3], log=[1], json=[1], html=[1])
	check_capsys(capsys, 18, [5, 7, 8, 10, 11, 12, 13, 15])


# ==================================================
# endregion Graphiques
# ==================================================

# ==================================================
# region Haute résolution
# ==================================================
def test_hr(input_stack):
	"""Vérifie différentes récupérations de données."""
	pt = get_fake_pt(input_stack)
	ref_empty: np.ndarray = np.zeros((1, 1), dtype=np.uint16)
	ref_viz0: np.ndarray = np.zeros((10, 10), dtype=np.uint16)
	s = pt.settings.hr
	s["Ratio"].value = 2
	s["Source"].value = 1
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False

	# Aucune pile
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	assert np.allclose(ref_empty, viz) and np.allclose(ref_empty, plot)

	# HR Localisation
	pt._stack = np.zeros((1, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz = ref_viz0.copy()
	ref_viz[4, 2] = ref_viz[6, 4] = 2
	ref_plot = [[0, 4, 2], [0, 6, 4], [0, 8, 6], [0, 10, 8], [0, 4, 2],
				[0, 6, 4]]  # (8,6) à une intensité de 0 et (10,8) est sur le bord de l'image (donc hors cadre)
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)

	# Mise à l'échelle de l'intensité des localisations
	s["Scaling"].value = 2
	hr_data = pt.hr()
	viz, scaled_plot = hr_data["visualization"], hr_data["plot_data"]
	np.testing.assert_array_equal(viz, ref_viz * 2)
	np.testing.assert_array_equal(scaled_plot, ref_plot)
	s["Scaling"].value = 1

	# HR Localisation remove beads
	s["Remove Beads"].value = True
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)

	# HR Localisation Drift Correction
	s["Drift Correction"].value = True
	pt.results["bds"] = pd.DataFrame([[1, 1, 1, 1, 2, 3, 1, 1, 1, 0, 1],
									  [1, 2, 2, 2, 3, 4, 1, 1, 1, 0, 1],
									  #  [1, 3, 3, 50, 3, 4, 1, 1, 1, 0, 1],  # Valeur aberrante gommée par le smooth
									  [1, 3, 3, 3, 3, 4, 1, 1, 1, 0, 1],  # Valeur normale tant que le smooth n'est pas corrigé
									  [1, 4, 4, 4, 3, 4, 1, 1, 1, 0, 1],
									  [1, 5, 5, 5, 3, 4, 1, 1, 1, 0, 1]],
									 columns=Parsing.FILES_COLUMNS["Beads"]["columns"])
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz = ref_viz0.copy()
	ref_viz[2, 0] = ref_viz[6, 4] = 1
	ref_plot = [[0, 6, 4], [0, 8, 6], [0, 10, 8], [0, 2, 0]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)
	s["Drift Correction"].value = False

	# HR Localisation DataFrame vide
	for key in ("loc", "f_loc", "dft", "f_dft"): pt.results[key] = pt.results[key].iloc[:0].copy()
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	assert np.allclose(ref_empty, viz) and np.allclose(ref_empty, plot)

	# HR Tracking
	s["Type"].value = 1
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz = ref_viz0.copy()
	ref_viz[2, 2] = 15
	ref_viz[2, 8] = 8
	ref_plot = [[1, 1, 2, 2], [1, 99, 2, 2], [3, 3, 2, 8], [3, 4, 2, 8], [4, 3, 2, 10], [4, 4, 2, 10], [5, 5, 2, 8],
				[5, 6, 2, 8], [6, 11, 2, 2], [6, 12, 2, 2], [7, 16, 2, 10], [7, 17, 2, 10], [8, 31, 2, 2], [8, 32, 2, 2]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)

	# Couleur de fond des trajectoires
	s["Background"].value = 42
	hr_data = pt.hr()
	viz, background_plot = hr_data["visualization"], hr_data["plot_data"]
	ref_background = np.full_like(ref_viz, 27525)
	ref_background[2, 2] = 15
	ref_background[2, 8] = 8
	np.testing.assert_array_equal(viz, ref_background)
	np.testing.assert_array_equal(background_plot, ref_plot)
	s["Background"].value = 0

	# Mise à l'échelle de l'intensité des trajectoires
	s["Scaling"].value = 2
	hr_data = pt.hr()
	viz, scaled_plot = hr_data["visualization"], hr_data["plot_data"]
	np.testing.assert_array_equal(viz, ref_viz * 2)
	np.testing.assert_array_equal(scaled_plot, ref_plot)
	s["Scaling"].value = 1

	# HR Tracking DataFrame vide
	for key in ("trc", "f_trc", "blk", "f_blk"): pt.results[key] = pt.results[key].iloc[:0].copy()
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	assert np.allclose(ref_empty, viz) and np.allclose(ref_empty, plot)


# --------------------------------------------------
@pytest.mark.parametrize("dimension", [pytest.param(0, id="2d"), pytest.param(1, id="z-stack")])
@pytest.mark.parametrize("key", [pytest.param("loc", id="raw"), pytest.param("dft", id="corrected")])
@pytest.mark.parametrize("selection", [pytest.param("subset", id="excluded-points"), pytest.param("all", id="all-kept")])
def test_hr_filtered_plot_data(monkeypatch, dimension, key, selection):
	"""Sépare les points après une préparation commune sans changer l'image ni l'origine Z des points conservés."""
	pt = PALMTracer()
	pt._stack = np.zeros((2, 8, 8), dtype=np.uint16)
	pt.settings.rois.set_size(8, 8)
	locations = pd.DataFrame({"Plane":                [1, 2, 2, 2], "X": [1, 3, 2, 20], "Y": [2, 4, 3, 20], "Z": [4, 8, 2, 0],
							  "Integrated Intensity": [2, 4, -100, 8], "Sigma X": [1.0] * 4, "Sigma Y": [1.0] * 4, "Theta": [0.0] * 4},
							 index=[10, 20, 30, 40])
	kept = locations.iloc[:2].copy() if selection == "subset" else locations.copy()
	pt.results[key], pt.results[f"f_{key}"] = locations.copy(), kept.copy()
	s = pt.settings.hr
	s["Dimension"].value, s["Ratio"].value = dimension, 2
	s["Remove Beads"].value = s["Drift Correction"].value = s["Crop"].value = False
	s.gaussian.active = False
	s.hr_3d["Z Step"].value = 2
	s["Source"].value = 1  # Intensité intégrée.
	prepared_lengths = []
	correct_drift = pt._correct_drift

	# --------------------------------------------------
	def record_preparation(d):
		"""Observe la préparation commune des localisations sans modifier leur traitement."""
		prepared_lengths.append(len(d))
		return correct_drift(d)

	monkeypatch.setattr(pt, "_correct_drift", record_preparation)
	data = pt.hr()
	assert prepared_lengths == [4]
	assert set(data) == {"visualization", "plot_data", "plot_filtered"}
	if selection == "subset":
		np.testing.assert_allclose(data["plot_data"], [[0, 4, 2], [0 if dimension == 0 else 2, 8, 6]])
		np.testing.assert_allclose(data["plot_filtered"], [[0 if dimension == 0 else -1, 6, 4]])
	else: assert data["plot_filtered"].shape == (0, 3)
	pd.testing.assert_frame_equal(pt.results[key], locations)
	pd.testing.assert_frame_equal(pt.results[f"f_{key}"], kept)

	# Le rendu de référence contient directement les points conservés, sans résultat filtré.
	pt.results.reset_filtered()
	pt.results[key] = kept.copy()
	reference = pt.hr()
	assert set(reference) == {"visualization", "plot_data"}
	np.testing.assert_array_equal(data["visualization"], reference["visualization"])
	np.testing.assert_array_equal(data["plot_data"], reference["plot_data"])


# --------------------------------------------------
@pytest.mark.parametrize("dimension", [pytest.param(0, id="2d"), pytest.param(1, id="z-stack"), pytest.param(2, id="rotation-3d")])
@pytest.mark.parametrize("key", [pytest.param("loc", id="raw"), pytest.param("dft", id="corrected")])
@pytest.mark.parametrize("state", [pytest.param("active", id="plane-and-intensity"), pytest.param("planes", id="plane-only"),
								   pytest.param("disabled", id="plane-disabled"), pytest.param("inactive", id="filters-inactive")])
def test_hr_filtered_points_exclude_planes(pt, dimension, key, state):
	"""Les plans exclus disparaissent du calque filtré, mais les autres rejets restent consultables dans les bornes incluses."""
	pt._stack = np.zeros((4, 8, 8), dtype=np.uint16)
	pt.settings.rois.set_size(8, 8)
	locations = pd.DataFrame({"Plane":   [1, 2, 2, 3, 3, 4], "X": [1, 2, 3, 4, 5, 6], "Y": [1, 2, 3, 4, 5, 6],
							  "Z":       [0, 2, 4, 6, 8, 10], "Integrated Intensity": [1, 10, 1, 10, 1, 1],
							  "Sigma X": [1.0] * 6, "Sigma Y": [1.0] * 6, "Theta": [0.0] * 6},
							 index=[10, 20, 30, 40, 50, 60])
	filters = pt.settings.filters
	filters.active = state != "inactive"
	filters["Plane"].value, filters["Plane"].active = [2, 3], state != "disabled"
	kept = locations.iloc[1:5].copy() if state == "planes" else locations.iloc[[1, 3]].copy()
	pt.results[key], pt.results[f"f_{key}"] = locations.copy(), kept.copy()
	s = pt.settings.hr
	s["Dimension"].value, s["Ratio"].value = dimension, 2
	s["Remove Beads"].value = s["Drift Correction"].value = s["Crop"].value = False
	s.gaussian.active = False
	s.hr_3d["Z Step"].value, s.hr_3d["Frames"].value = 2, 4

	data = pt.hr()

	excluded = locations.iloc[0:0] if state == "planes" else locations.iloc[[2, 4] if state == "active" else [0, 2, 4, 5]]
	expected = excluded[["Z", "Y", "X"]].to_numpy(dtype=float, copy=True)
	expected[:, 1:] *= 2
	if dimension == 0: expected[:, 0] = 0
	else:
		z_step = 2 if dimension == 1 else pt._get_uniform_z_step()
		expected[:, 0] = (expected[:, 0] - kept["Z"].min()) / z_step
		if dimension == 1: expected[:, 0] = np.floor(expected[:, 0])
	np.testing.assert_allclose(data["plot_filtered"], expected)
	pd.testing.assert_frame_equal(pt.results[key], locations)
	pd.testing.assert_frame_equal(pt.results[f"f_{key}"], kept)

	# Le calque filtré ne doit modifier ni les points conservés ni l'image reconstruite.
	pt.results.reset_filtered()
	pt.results[key] = kept.copy()
	reference = pt.hr()
	np.testing.assert_array_equal(data["visualization"], reference["visualization"])
	np.testing.assert_array_equal(data["plot_data"], reference["plot_data"])


# --------------------------------------------------
@pytest.mark.parametrize("filtered", [pytest.param(False, id="unfiltered"), pytest.param(True, id="filtered")])
def test_hr_localization_z_source(pt, filtered):
	"""Le rendu Z normalise les points conservés sur uint16 sans inclure les points exclus dans les extrema."""
	pt._stack = np.zeros((1, 8, 8), dtype=np.uint16)
	pt.settings.rois.set_size(8, 8)
	locations = pd.DataFrame({"Plane":   [1] * 4, "X": [1.0, 2.0, 3.0, 4.0], "Y": [1.0] * 4,
							  "Z":       [-200.0, 0.0, 200.0, -10000.0], "Integrated Intensity": [100.0] * 4,
							  "Sigma X": [1.0] * 4, "Sigma Y": [1.0] * 4, "Theta": [0.0] * 4})
	pt.results["loc"] = locations.copy() if filtered else locations.iloc[:3].copy()
	if filtered: pt.results["f_loc"] = locations.iloc[:3].copy()
	before = pt.results["loc"].copy(deep=True)
	s = pt.settings.hr
	s["Ratio"].value = 1
	s["Remove Beads"].value = s["Drift Correction"].value = s["Crop"].value = False
	s.gaussian.active = False
	source = s["Source"]
	assert isinstance(source, Combo)
	source.value = source.items.index("Z")

	data = pt.hr()

	np.testing.assert_array_equal(data["visualization"][1, 1:4], [0, 32767, 65535])
	assert data["visualization"][1, 4] == 0
	np.testing.assert_array_equal(data["plot_data"], [[0, 1, 1], [0, 1, 2], [0, 1, 3]])
	if filtered: np.testing.assert_array_equal(data["plot_filtered"], [[0, 1, 4]])
	else: assert "plot_filtered" not in data
	pd.testing.assert_frame_equal(pt.results["loc"], before)


# --------------------------------------------------
@pytest.mark.parametrize("key", [pytest.param("loc", id="raw"), pytest.param("dft", id="corrected")])
def test_hr_filtered_points_all_removed_as_beads(pt, key):
	"""Une sélection composée uniquement de billes ne produit aucun rendu HR."""
	pt._stack = np.zeros((1, 8, 8), dtype=np.uint16)
	pt.settings.rois.set_size(8, 8)
	locations = pd.DataFrame({"Id":                   [1, 2], "Plane": [1, 1], "X": [2.0, 4.0], "Y": [2.0, 4.0], "Z": [0.0, 0.0],
							  "Integrated Intensity": [100.0, 200.0], "Sigma X": [1.0, 1.0], "Sigma Y": [1.0, 1.0], "Theta": [0.0, 0.0]})
	pt.results[key] = locations.copy()
	pt.results[f"f_{key}"] = locations.iloc[:1].copy()
	pt.results["bds"] = locations.iloc[:1].copy()

	s = pt.settings.hr
	s["Remove Beads"].value = True
	s["Drift Correction"].value = s["Crop"].value = False

	data = pt.hr()

	np.testing.assert_array_equal(data["visualization"], np.zeros((1, 1), dtype=np.uint16))
	assert data["plot_filtered"].shape == (0, 3)
	np.testing.assert_array_equal(data["plot_data"], np.zeros((1, 1)))


# --------------------------------------------------
def test_hr_filter(input_stack):
	"""Vérifie différentes récupérations de données."""
	pt = get_fake_pt(input_stack)
	s = pt.settings.hr
	s["Ratio"].value = 2
	s["Source"].value = 1
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False

	# Filtre sur X
	pt._stack = np.zeros((1, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	sf = pt.settings.filters
	sf["ROI"].active = True
	pt.settings.rois.set_xy_roi(2, 5, 0, 5, False)
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz: np.ndarray = np.zeros((10, 6), dtype=np.uint16)
	ref_viz[6, 0] = 2  # Précédemment [4, 2], [6, 4] mais avec le filtre sur X à 2 le premier devient hors filtre (-2 × facteur d'agrandissement de 2 = -4).
	ref_plot = [[0, 6, 0], [0, 8, 2], [0, 10, 4], [0, 6, 0]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)

	# Filtre sur Y
	pt.settings.rois.set_xy_roi(2, 5, 2, 5, False)
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz = np.zeros((6, 6), dtype=np.uint16)
	ref_viz[2, 0] = 2
	ref_plot = [[0, 2, 0], [0, 4, 2], [0, 6, 4], [0, 2, 0]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)

	# Tracking Filtré
	s["Type"].value = 1
	pt.settings.rois.set_xy_roi(1, 4, 1, 2, False)
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz = np.zeros((2, 6), dtype=np.uint16)
	ref_viz[0, 0] = 15
	ref_plot = [[1, 1, 0, 0], [1, 99, 0, 0], [3, 3, 0, 6], [3, 4, 0, 6], [5, 5, 0, 6], [5, 6, 0, 6],
				[6, 11, 0, 0], [6, 12, 0, 0], [8, 31, 0, 0], [8, 32, 0, 0]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)


# --------------------------------------------------
def test_hr_track_crossing_roi():
	"""Trace depuis le bord de la ROI un segment dont le premier point est extérieur."""
	pt = PALMTracer()
	pt._stack = np.zeros((2, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	pt.settings.rois.set_xy_roi(1, 4, 0, 5, add=False)
	pt.settings.filters["ROI"].active = True
	pt.results["trc"] = pd.DataFrame([[1, 1, 0, 2, 100], [1, 2, 2, 2, 100]], columns=["Track", "Plane", "X", "Y", "Integrated Intensity"])
	s = pt.settings.hr
	s["Type"].value = 1
	s["Ratio"].value = 1
	s["Drift Correction"].value = False

	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]

	ref: np.ndarray = np.zeros((5, 3), dtype=np.uint16)
	ref[2, 0:2] = 1
	np.testing.assert_array_equal(viz, ref)
	np.testing.assert_array_equal(plot, [[1, 2, 2, 1]])


# --------------------------------------------------
@pytest.mark.parametrize("tracks, dimension", [pytest.param(True, 0, id="tracks-outside-roi"), pytest.param(False, 1, id="z-stack-outside-roi")])
def test_hr_beads_without_points_in_roi(pt, tracks: bool, dimension: int):
	"""Vide le calque des billes sans point normal dans la ROI, même si une bille s'y trouve."""
	pt._stack = np.zeros((2, 5, 7), dtype=np.uint16)
	pt.settings.rois.set_size(7, 5)
	pt.settings.rois.set_xy_roi(1, 4, 0, 5, add=False)
	pt.settings.filters["ROI"].active = True
	locations = pd.DataFrame({"Track":                [1, 1], "Plane": [1, 2], "X": [0.0, 6.0], "Y": [2.0, 2.0], "Z": [0.0, 2.0],
							  "Integrated Intensity": [100.0, 100.0], "Sigma X": [1.0, 1.0], "Sigma Y": [1.0, 1.0], "Theta": [0.0, 0.0]})
	pt.results["trc" if tracks else "loc"] = locations.copy()
	beads = locations.iloc[:1].copy()
	beads["X"], beads["Bead"] = 2.0, 1
	pt.results["bds"] = beads.copy()

	s = pt.settings.hr
	s["Type"].value, s["Dimension"].value = int(tracks), dimension
	s["Ratio"].value, s["Source"].value = 1, 0  # Source Count.
	s["Remove Beads"].value = s["Drift Correction"].value = s["Crop"].value = False
	s.gaussian.active = False
	s.hr_3d["Z Step"].value = 1

	data = pt.hr()

	assert data["plot_data"].shape == (0, 4 if tracks else 3)
	assert data["plot_is_bead"].shape == (0,)
	assert data["plot_beads"].shape == (0, 3)
	if tracks:
		# Les extrémités sont hors ROI, mais le segment doit toujours la traverser.
		expected: np.ndarray = np.zeros((5, 3), dtype=np.uint16)
		expected[2, :] = 1
		np.testing.assert_array_equal(data["visualization"], expected)
	else: np.testing.assert_array_equal(data["visualization"], np.zeros((1, 5, 3), dtype=np.uint16))
	pd.testing.assert_frame_equal(pt.results["bds"], beads)
	pd.testing.assert_frame_equal(pt.results["trc" if tracks else "loc"], locations)


# --------------------------------------------------
def test_hr_empty_roi_3d(input_stack):
	"""Génère un volume vide aux dimensions de la ROI lorsqu'elle ne contient aucune localisation."""
	pt = get_fake_pt(input_stack)
	pt._stack = np.zeros((1, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	pt.settings.rois.set_xy_roi(0, 1, 0, 1, add=False)
	pt.settings.filters["ROI"].active = True
	s = pt.settings.hr
	s["Dimension"].value = 1
	s["Ratio"].value = 2
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False

	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]

	assert viz.shape == (1, 2, 2)
	assert plot.shape == (0, 3)
	assert not np.any(viz)


# --------------------------------------------------
def test_hr_z_stack(input_stack):
	"""Vérifie que les points vectoriels utilisent le même pas Z que le rendu."""
	pt = get_fake_pt(input_stack)
	s = pt.settings.hr
	s["Dimension"].value = 1
	s.hr_3d["Z Step"].value = 1
	s["Ratio"].value = 2
	s["Source"].value = 1
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False
	# HR Localisation
	pt._stack = np.zeros((1, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	# Les Z de 3 à 6 nm deviennent les plans 0 à 3 avec un pas de 1 nm.
	# Le point du plan 3 est hors image en Y ; le plan 2 est conservé, mais son intensité est nulle.
	ref_viz: np.ndarray = np.zeros((3, 10, 10), dtype=np.uint16)
	ref_viz[0, 4, 2] = ref_viz[1, 6, 4] = 2
	ref_plot = [[0, 4, 2], [1, 6, 4], [2, 8, 6], [3, 10, 8], [0, 4, 2], [1, 6, 4]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)


# --------------------------------------------------
def test_hr_rotation(input_stack):
	"""Vérifie différentes récupérations de données."""
	pt = get_fake_pt(input_stack)
	s = pt.settings.hr
	s["Dimension"].value = 2
	s.hr_3d["Frames"].value = 2
	s["Ratio"].value = 2
	s["Source"].value = 1
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False
	# HR Localisation
	pt._stack = np.zeros((1, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	ref_viz: np.ndarray = np.zeros((2, 17, 17), dtype=np.uint16)
	ref_viz[0, 8, 6] = ref_viz[0, 10, 8] = ref_viz[1, 8, 10] = ref_viz[1, 10, 8] = 2
	ref_plot = [[0, 4, 2], [2, 6, 4], [4, 8, 6], [6, 10, 8], [0, 4, 2], [2, 6, 4]]
	np.testing.assert_array_equal(viz, ref_viz)
	np.testing.assert_array_equal(plot, ref_plot)


# --------------------------------------------------
def test_hr_stress():
	"""Vérifie génération HR plus complexe."""
	pt = PALMTracer()
	pt.settings.rois.set_size(8, 8)
	n_p, n_x, n_y = 8, 8, 4  # Dimensions de la pile
	pt._stack = np.zeros((n_p, n_y, n_x), dtype=np.uint16)
	pt.settings.rois.set_size(8, 4)
	ref_viz0: np.ndarray = np.zeros((n_y * 2, n_x * 2), dtype=np.uint16)

	s = pt.settings.hr
	s["Ratio"].value = 2
	s["Source"].value = 1
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False

	# Bille qui part en diagonale du haut à droite vers le bas à gauche
	bead_x: np.ndarray = np.linspace(n_x - 0.5, 0.0, n_p, dtype=float)
	bead_y: np.ndarray = np.linspace(0.0, n_y - 0.5, n_p, dtype=float)

	beads = pd.DataFrame({"Bead":  np.ones(n_p, dtype=int),
						  "Plane": np.arange(1, n_p + 1, dtype=int),
						  "X":     bead_x,
						  "Y":     bead_y,
						  "Z":     np.zeros(n_p, dtype=float)})

	# Localisation au centre
	loc = pd.DataFrame({"Plane":                np.arange(1, n_p + 1, dtype=int),
						"X":                    np.full(n_p, n_x / 2.0, dtype=float),
						"Y":                    np.full(n_p, n_y / 2.0, dtype=float),
						"Z":                    np.zeros(n_p, dtype=float),
						"Integrated Intensity": np.full(n_p, 1, dtype=float),
						"Sigma X":              np.ones(n_p, dtype=float),
						"Sigma Y":              np.ones(n_p, dtype=float),
						"Theta":                np.zeros(n_p, dtype=float)})

	pt.results["bds"], pt.results["loc"] = beads.copy(), loc.copy()

	# Génération fixe (n_beads fois sur la position centrale)
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[n_y, n_x] = n_p
	np.testing.assert_array_equal(viz, ref)

	# Génération fixe de la bille (n_beads fois sur la position [1, 1] * upscale)
	pt.results["loc"].loc[:, ["X", "Y"]] = pt.results["bds"].loc[:, ["X", "Y"]].to_numpy()
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[0, 15] = ref[1, 13] = ref[2, 11] = ref[3, 9] = ref[4, 6] = ref[5, 4] = ref[6, 2] = ref[7, 0] = 1
	np.testing.assert_array_equal(viz, ref)

	# Génération Drift corrigé des mêmes données que la bille, donc le premier point sera compté 8 fois.
	s["Drift Correction"].value = True
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[np.round(bead_y[0] * 2).astype(int), np.round(bead_x[0] * 2).astype(int)] = n_p
	np.testing.assert_array_equal(viz, ref)

	# Génération Drift corrigé, mais la localisation était fixe
	# (donc elle va bouger vers le haut à droite, elle remonte la diagonale et une partie sera hors champs (départ au centre)
	pt.results["bds"], pt.results["loc"] = beads.copy(), loc.copy()
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[4, 8] = ref[3, 10] = ref[2, 12] = ref[1, 14] = 1  # Les autres points hors champ continuent (0,16) (-1, 18)...
	np.testing.assert_array_equal(viz, ref)

	# Seconde bille qui descend comme la précédente, mais ne va pas vers la gauche donc la pente initiale sera divisé par 2.
	beads2 = pd.DataFrame({"Bead":  np.full(n_p, 2, dtype=int),
						   "Plane": np.arange(1, n_p + 1, dtype=int),
						   "X":     np.zeros_like(bead_x, dtype=float),
						   "Y":     bead_y,
						   "Z":     np.zeros(n_p, dtype=float)})

	pt.results["bds"] = pd.concat([beads, beads2], ignore_index=True)
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[4, 8] = ref[3, 9] = ref[2, 10] = ref[1, 11] = ref[0, 12] = 1  # Les autres points hors champ continuent (-1,13) (-2, 14)...
	np.testing.assert_array_equal(viz, ref)

	# On ajoute nos 2 billes à la localisation et on enlève le drift, tout doit être affiché
	s["Drift Correction"].value = False
	size = 3 * n_p
	loc2 = pd.DataFrame({"Plane":                np.tile(np.arange(1, n_p + 1, dtype=int), 3),
						 "X":                    np.full(size, n_x / 2.0, dtype=float),
						 "Y":                    np.full(size, n_y / 2.0, dtype=float),
						 "Z":                    np.zeros(size, dtype=float),
						 "Integrated Intensity": np.full(size, 1, dtype=float),
						 "Sigma X":              np.ones(size, dtype=float),
						 "Sigma Y":              np.ones(size, dtype=float),
						 "Theta":                np.zeros(size, dtype=float)})
	loc2.loc[n_p:, ["X", "Y"]] = pt.results["bds"].loc[:, ["X", "Y"]].to_numpy()

	pt.results["loc"] = loc2.copy()
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[0, 15] = ref[1, 13] = ref[2, 11] = ref[3, 9] = ref[4, 6] = ref[5, 4] = ref[6, 2] = ref[7, 0] = 1  # Bille originale
	ref[n_y, n_x] += n_p  # Localization statique
	ref[:, 0] += 1  # Bille Verticale
	np.testing.assert_array_equal(viz, ref)

	# On supprime nos 2 billes (mais on va conserver notre localisation
	s["Remove Beads"].value = True
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	ref[n_y, n_x] += n_p  # Localization statique
	np.testing.assert_array_equal(viz, ref)

	# Bille avec une trajectoire aléatoire.
	s["Remove Beads"].value = False
	s["Drift Correction"].value = True
	pt.results["bds"], pt.results["loc"] = beads.copy(), loc.copy()
	pt.results["bds"]["X"] = np.array([5.095, 3.755, 5.434, 4.789, 2.376, 5.902, 5.044, 5.144], dtype=float)  # Aléatoire autour du centre.
	pt.results["bds"]["Y"] = np.array([1.256, 1.900, 1.741, 2.853, 2.287, 2.645, 1.886, 1.454], dtype=float)  # Aléatoire autour du centre.
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	# Position au centre puis résultat du random dans tous les sens ATTENTION LE DRIFT N'EST PLUS LISSÉ.
	ref[1, 6] = ref[1, 9] = ref[2, 13] = ref[3, 7] = ref[3, 8] = ref[3, 11] = 1
	ref[4, 8] = 2
	np.testing.assert_array_equal(viz, ref)

	# Correction sur la position de la bille avec lissage...
	pt.results["loc"].loc[:, ["X", "Y"]] = pt.results["bds"].loc[:, ["X", "Y"]].to_numpy()
	# viz = pt.hr()["visualization"]
	# ref = ref_viz0.copy()
	# # Position corrigée de la bille aléatoire. Le drift est lissé, il ne s'agit donc pas d'un point unique.
	# ref[3, 9] = ref[3, 10] = ref[2, 11] = ref[2, 14] = ref[3, 14] = 1
	# np.testing.assert_array_equal(viz, ref)

	# Correction sur la position de la bille sans lissage...
	# s["Smooth Drift"].value = False
	viz = pt.hr()["visualization"]
	ref = ref_viz0.copy()
	# Position de la bille random corrigé et non lissé.
	ref[3, 10] = n_p
	np.testing.assert_array_equal(viz, ref)


# --------------------------------------------------
@pytest.mark.parametrize("background", [False, True], ids=["no-background", "with-background"])
@pytest.mark.parametrize("color_mode", [0, 1, 2], ids=["addition", "maximum", "minimum"])
def test_hr_track_stack(monkeypatch, background, color_mode):
	"""Vérifie les options, la ROI et l'alignement temporel du rendu animé avec ou sans fond brut."""
	pt = PALMTracer()
	pt._stack = np.full((8, 8, 9), 25700, dtype=np.uint16)
	pt.settings.rois.set_size(9, 8)
	monkeypatch.setattr(pt.settings.rois, "get_roi_limits", lambda: (2, 7, 1, 6))
	pt.results["trc"] = pd.DataFrame([[1, 1, 6.9, 2, 100], [1, 3, 3, 2, 100], [1, 5, 4, 3, 100]], columns=["Track", "Plane", "X", "Y", "Integrated Intensity"])
	original = pt.results.tracks.copy(deep=True)
	s = pt.settings.hr
	s["Dimension"].value = 3
	assert s["Type"].value == 1  # .		Vérification, Avec track stack la type est forcément Tracks
	for key, value in {"Ratio": 2, "Color mode": color_mode, "Background": 20, "Scaling": 2, "Drift Correction": False}.items(): s[key].value = value
	options = s["T-Stack"]
	for key, value in {"Head": 3, "Width": 2, "Length": 2, "Fade": 1, "Map": 1, "Background": background, "Upscale": 1}.items(): options[key].value = value

	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	assert viz.shape == ((5, 10, 10, 3) if background else (5, 10, 10))
	assert viz.dtype == (np.uint8 if background else np.uint16)
	np.testing.assert_array_equal(plot, [[1, 0, 2, 9.8], [1, 2, 2, 2], [1, 4, 4, 4]])
	# Compare le pipeline à un rendu direct des coordonnées et options attendues.
	reference = pt._renderer.track_stack(np.array([[1, 1, 4.9, 1, 2], [1, 3, 1, 1, 2], [1, 5, 2, 2, 2]], dtype=float),
										 color_mode, 13107, 3, 2, 2, 1, pt._stack[:, 1:6, 2:7] if background else None, 1, "magma")
	np.testing.assert_array_equal(viz, reference)
	if background: np.testing.assert_array_equal(viz[:, 9, 9], np.full((5, 3), 100, dtype=np.uint8))
	else: np.testing.assert_array_equal(viz[:, 9, 9], [13107] * 5)
	pd.testing.assert_frame_equal(pt.results.tracks, original)
	assert pt.output_viz_name().suffix == ".tif"
	assert "visualization_track_stack_tracks" in pt.output_viz_name().name


# --------------------------------------------------
@pytest.mark.parametrize("crop, expected_box, expected_shape", [
		pytest.param(False, (0, 5, 0, 5), (1, 5, 5), id="full-field"),
		pytest.param(True, (1, 5, 1, 5), (1, 4, 4), id="auto-crop")])
def test_hr_track_stack_empty_roi(crop, expected_box, expected_shape):
	"""Vérifie une animation sans trajectoire conservée dans la ROI."""
	pt = PALMTracer()
	pt._stack = np.zeros((3, 5, 5), dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	pt.results["trc"] = pd.DataFrame([[1, 2, 6, 6, 100]], columns=["Track", "Plane", "X", "Y", "Integrated Intensity"])
	pt.settings.hr["Dimension"].value = 3
	pt.settings.hr["Ratio"].value = 1
	pt.settings.hr["Crop"].value = crop
	hr_data = pt.hr()
	viz, plot = hr_data["visualization"], hr_data["plot_data"]
	assert pt.settings.rois.hr_box == expected_box
	assert viz.shape == expected_shape
	assert plot.shape == (0, 4)
	assert not np.any(viz)


# --------------------------------------------------
@pytest.mark.parametrize("raw_background, background_color, expected_shape", [
		pytest.param(False, 20, (2, 3, 3), id="uniform-background"),
		pytest.param(True, 0, (2, 3, 3, 3), id="raw-background"),
		pytest.param(False, 0, (2, 1, 2), id="black-background")])
def test_hr_track_stack_crop_background(raw_background, background_color, expected_shape):
	"""Caractérise l'autocrop d'un track stack déjà recadré sur une ROI, selon son fond."""
	pt = PALMTracer()
	pt._stack = np.full((2, 5, 5), 25700, dtype=np.uint16)
	pt.settings.rois.set_size(5, 5)
	pt.settings.rois.set_xy_roi(1, 4, 1, 4, add=False)
	pt.settings.filters["ROI"].active = True
	pt.results["trc"] = pd.DataFrame([[1, 1, 1, 2, 100], [1, 2, 2, 2, 100]],
									 columns=["Track", "Plane", "X", "Y", "Integrated Intensity"])
	s = pt.settings.hr
	s["Dimension"].value = 3
	s["Ratio"].value = 1
	s["Background"].value = background_color
	s["Drift Correction"].value = False
	s.track_stack["Head"].value = 1
	s.track_stack["Width"].value = 1
	s.track_stack["Length"].value = -1
	s.track_stack["Background"].value = raw_background

	viz = pt.hr()["visualization"]
	cropped = pt.crop(viz, margin=0)

	assert viz.shape == ((2, 3, 3, 3) if raw_background else (2, 3, 3))
	assert cropped.shape == expected_shape


# --------------------------------------------------
def test_hr_track_stack_dimension_switch(qtbot):
	"""Vérifie le type sélectionné et la réactivation des localisations en quittant le mode animé."""
	pt = PALMTracer()
	s = pt.settings.hr
	ui = s.get_ui()
	qtbot.addWidget(ui.widget)
	s["Dimension"].value = 3
	assert s["Type"].value == 1
	assert cast(Combo, s["Source"]).current_text == "Track ID"
	assert not s["Type"]._uis["default"].boxes[0].isEnabled()
	for dimension in [0, 1, 2]:
		s["Dimension"].value = dimension
		assert s["Type"]._uis["default"].boxes[0].isEnabled()
		if dimension != 0: assert s["Type"].value == 0
		s["Dimension"].value = 3


# ==================================================
# endregion Haute résolution
# ==================================================

# ==================================================
# region Préparation des données HR
# ==================================================
@pytest.mark.parametrize("shape", [
		pytest.param(None, id="spots"), pytest.param(0, id="fixed-size"),
		pytest.param(1, id="isotropic"), pytest.param(2, id="anisotropic")])
@pytest.mark.parametrize("dimension", [pytest.param(0, id="2d"), pytest.param(1, id="z-stack")])
def test_hr_data_crop(shape, dimension, input_stack):
	"""Compare le premier crop au rendu complet et vérifie sa désactivation sur le même objet."""
	pt = get_fake_pt(input_stack)
	pt._stack = np.zeros((1, 100, 100), dtype=np.uint16)
	pt.settings.rois.set_size(100, 100)
	s = pt.settings.hr
	s["Dimension"].value = dimension
	s["Ratio"].value = 2
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False
	s.gaussian.active = shape is not None
	if shape is not None: s.gaussian["Shape"].value = shape
	data = pt.results["loc"].copy()
	data["X"], data["Y"] = 40.25, 50.25
	data["Sigma X"], data["Sigma Y"] = 1.0, 2.0
	pt.results["loc"] = data
	pt.results["f_loc"] = data.copy()
	s["Crop"].value = False
	hr_data = pt.hr()
	full, full_plot = hr_data["visualization"], hr_data["plot_data"]
	s["Crop"].value = True
	hr_data = pt.hr()
	cropped, cropped_plot = hr_data["visualization"], hr_data["plot_data"]
	x0, x1, y0, y1 = pt.settings.rois.hr_box
	assert cropped.size < full.size
	np.testing.assert_array_equal(cropped, full[..., y0 * 2:y1 * 2, x0 * 2:x1 * 2])
	np.testing.assert_allclose(cropped_plot[:, -2:], full_plot[:, -2:] - [y0 * 2, x0 * 2])
	s["Crop"].value = False
	restored = pt.hr()["visualization"]
	np.testing.assert_array_equal(restored, full)
	assert pt.settings.rois.data_box == (-1, -1, -1, -1)


# --------------------------------------------------
@pytest.mark.parametrize("dimension, raw, head, width", [
		pytest.param(0, False, 1, 1, id="tracks-2d"),
		pytest.param(3, False, 1, 1, id="track-stack"),
		pytest.param(3, True, 1, 1, id="raw-background"),
		pytest.param(3, False, 29, 1, id="large-heads"),
		pytest.param(3, False, 1, 30, id="wide-tails"),
		pytest.param(3, True, 29, 30, id="wide-raw")])
@pytest.mark.parametrize("with_roi", [pytest.param(False, id="full-field"), pytest.param(True, id="partial-roi")])
def test_hr_tracks_data_crop(dimension, raw, head, width, with_roi):
	"""Le premier crop conserve les segments et leur empreinte, avec le même décalage pour le raw et les points."""
	pt = PALMTracer()
	pt._stack = np.full((3, 100, 100), 1000, dtype=np.uint16)
	rois = pt.settings.rois
	rois.set_size(100, 100)
	if with_roi:
		rois.set_xy_roi(36, 90, 20, 90)
		rois.roi_selection.active = True
	pt.results["trc"] = pd.DataFrame({"Track": [1, 1, 1], "Plane": [1, 2, 3],
									  "X":     [30, 40, 50], "Y": [35, 45, 40], "Integrated Intensity": [1000] * 3})
	s = pt.settings.hr
	s["Dimension"].value = dimension
	s["Type"].value = 1
	s["Ratio"].value = 2
	s["Scaling"].value = 1000
	s["Remove Beads"].value = False
	s["Drift Correction"].value = False
	s.track_stack["Head"].value = head
	s.track_stack["Width"].value = width
	s.track_stack["Background"].value = raw
	s["Crop"].value = False
	hr_data = pt.hr()
	full, full_plot = hr_data["visualization"], hr_data["plot_data"]
	base_x, _, base_y, _ = rois.hr_box

	s["Crop"].value = True
	hr_data = pt.hr()
	cropped, cropped_plot = hr_data["visualization"], hr_data["plot_data"]
	x0, x1, y0, y1 = rois.hr_box
	y_slice, x_slice = slice((y0 - base_y) * 2, (y1 - base_y) * 2), slice((x0 - base_x) * 2, (x1 - base_x) * 2)
	assert cropped.size < full.size
	assert np.any(cropped)
	if raw: np.testing.assert_array_equal(cropped, full[:, y_slice, x_slice, :])
	else:
		np.testing.assert_array_equal(cropped, full[..., y_slice, x_slice])
		# Reconstituer l'image entière vérifie aussi qu'aucun signal n'a été coupé hors du nouveau cadre.
		reconstructed = np.zeros_like(full)
		reconstructed[..., y_slice, x_slice] = cropped
		np.testing.assert_array_equal(reconstructed, full)
	np.testing.assert_allclose(cropped_plot[:, -2:], full_plot[:, -2:] - [(y0 - base_y) * 2, (x0 - base_x) * 2])
	np.testing.assert_array_equal(cropped_plot[:, :2], full_plot[:, :2])
	if with_roi: assert rois.hr_box[0] == 36

	s["Crop"].value = False
	restored = pt.hr()["visualization"]
	np.testing.assert_array_equal(restored, full)
	assert rois.data_box == (-1, -1, -1, -1)


# ==================================================
# endregion Préparation des données HR
# ==================================================

# ==================================================
# region Recadrage et sauvegarde
# ==================================================
def test_crop(input_stack):
	"""Vérifie le recadrage des images et volumes, avec ou sans marge et lorsque le recadrage est désactivé."""

	pt = get_fake_pt(input_stack)
	img: np.ndarray = np.zeros((1, 1), dtype=np.uint16)
	res = pt.crop(img)  # .										Crop à True, image noire
	assert np.allclose(img, res)  # .							Crop à True, avec un carré à 1 et une marge (par défaut) de 5

	img = np.zeros((10, 10), dtype=np.uint16)
	img[2:4, 6:] = 1  # Carré de 1.
	ref = img[:-1, 1:].copy()  # .								Le crop avec une marge de 5 va très peu recadrer
	assert np.allclose(pt.crop(img), ref)  # .					Crop à True, avec un carré à 1 et une marge (par défaut) de 5
	assert np.allclose(pt.crop(img, 0), np.ones((2, 4)))  # .	Crop à True, avec aucune marge donc uniquement les points à 1

	vol: np.ndarray = np.zeros((10, 10, 10), dtype=np.uint16)
	vol[0, 2:4, 6:] = 1
	assert np.allclose(pt.crop(vol, 0), np.ones((1, 2, 4)))  # .Crop à True, avec aucune marge donc uniquement les points à 1

	pt.settings.hr["Crop"].value = False
	assert np.allclose(pt.crop(img), img)  # .					Crop à False, aucun changement dans l'image


# --------------------------------------------------
def test_crop_track_stack_rgb():
	"""Préserve les trois canaux RGB, même si un seul canal est non nul ou si le volume est noir."""
	pt = PALMTracer()
	img: np.ndarray = np.zeros((3, 10, 10, 3), dtype=np.uint8)
	img[1, 2:4, 6:8, 0] = 255
	cropped = pt.crop(img, margin=0)
	assert cropped.shape == (1, 2, 2, 3)
	np.testing.assert_array_equal(cropped, img[1:2, 2:4, 6:8])
	assert pt.crop(np.zeros_like(img)).shape == (1, 1, 1, 3)


# --------------------------------------------------
def test_process_visualization_hr(capsys, pt, sequential_timestamps, input_stack, output_folder):
	"""Vérifie le process de visualization HR."""

	add_basic_file(pt, [str(input_stack)])
	add_fake_process(pt, True, True, output_folder)  # Ajout d'un fichier de localisations et de tracking

	pt.settings.hr.active = True
	pt.settings.hr["Crop"].value = False
	pt.process()

	check_output(output_folder, csv=[3], log=[1], json=[1], png=[1], clean=False)
	check_capsys(capsys, 18, [5, 7, 8, 10, 11, 12, 13, 14])

	pt.settings.hr["Dimension"].value = 1  # Génération de Z-stack
	pt.process()

	check_output(output_folder, csv=[3], log=[2], json=[2], png=[1], tif=[1], clean=False)
	check_capsys(capsys, 18, [5, 7, 8, 10, 11, 12, 13, 14])

	pt.settings.hr["Dimension"].value = 2  # Génération de la rotation 3D
	pt.process()

	check_output(output_folder, csv=[3], log=[3], json=[3], png=[1], tif=[2])
	check_capsys(capsys, 18, [5, 7, 8, 10, 11, 12, 13, 14])

# ==================================================
# endregion Recadrage et sauvegarde
# ==================================================

# ==================================================
# endregion Visualisation
# ==================================================


# ==================================================
# region Rendus spéciaux
# ==================================================
# --------------------------------------------------
def _fit_mean_msd(lags: NDArray[np.float64], mean_msd: NDArray[np.float64], time_step: float):
	"""
	Ajuste les trois modèles sur le MSD moyen, avec un temps caractéristique exprimé en plans.

	:param lags: Écarts entre les détections, en plans.
	:param mean_msd: Moyenne des MSD des trajectoires, en µm².
	:param time_step: Temps entre deux plans, en secondes.
	:return: Prédictions et scores pour le rendu, puis diffusion, exposant, vitesse et rayon ajustés.
	"""
	slope, intercept = np.polyfit(lags, mean_msd, 1)
	linear = slope * lags + intercept

	# Les trois modèles utilisent les mêmes écarts et les définitions du cœur natif.
	def power_model(x, alpha, scale, offset):
		"""Évalue la loi de puissance avec son ordonnée à l'origine."""
		return scale * x**alpha + offset

	initial_alpha = np.log2(mean_msd[1] / mean_msd[0])
	power_fit = least_squares(lambda params: power_model(lags, *params) - mean_msd, (initial_alpha, mean_msd[0], 0), method="lm")
	alpha, scale, _ = power_fit.x
	power = power_model(lags, *power_fit.x)

	def exponential_model(x, plateau, tau, origin):
		"""Évalue la montée vers le plateau."""
		return origin - (plateau - origin) * np.expm1(-x / tau)

	tau = lags[-1] / 3
	plateau = mean_msd[-1]
	origin = plateau + (mean_msd[0] - plateau) * np.exp(lags[0] / tau)
	exponential_fit = least_squares(
			lambda params: exponential_model(lags, *params) - mean_msd, (plateau, tau, origin),
			bounds=([-np.inf, lags[0], -np.inf], [np.inf, lags[-1], np.inf]))
	plateau, _, origin = exponential_fit.x
	exponential = exponential_model(lags, *exponential_fit.x)

	fits = {name: (prediction, float(np.corrcoef(mean_msd, prediction)[0, 1]**2))
			for name, prediction in (("linear", linear), ("power", power), ("exponential", exponential))}
	if not power_fit.success: fits["power"] = (power, -1.0)
	radius = np.nan
	# Une borne imposée ne démontre pas de transition vers un plateau dans la plage mesurée.
	if not exponential_fit.success or exponential_fit.active_mask[1] != 0:
		fits["exponential"] = (exponential, -1.0)
	elif plateau > origin: radius = np.sqrt(plateau - origin)
	return fits, slope / (4 * time_step), alpha, np.sqrt(max(0, scale)) / time_step, radius


# --------------------------------------------------
def _make_track_analysis_figure(time: NDArray[np.float64],
							   msd: Mapping[str, NDArray[np.float64]],
							   fits: Mapping[tuple[str, str], tuple[NDArray[np.float64], float]]) -> "Figure":
	"""
	Construit la matrice de comparaison des mouvements et des modèles.

	:param time: Temps en secondes entre les deux positions, commun aux trois mouvements.
	:param msd: Pour chaque mouvement, tableau en µm² avec une ligne par trajectoire et une colonne par écart.
	:param fits: Pour chaque couple mouvement et modèle, prédiction du MSD moyen en µm² sur cet axe et score du fit.
	:return: Figure 3 × 3 à exporter par le test, avec une échelle verticale commune aux panneaux de chaque mouvement.
	"""
	from matplotlib.backends.backend_agg import FigureCanvasAgg
	from matplotlib.figure import Figure

	figure = Figure(figsize=(13, 9), dpi=180, layout="constrained")
	FigureCanvasAgg(figure)
	axes = figure.subplots(3, 3, sharex=True, sharey="row")
	figure.suptitle("Trois mouvements et trois modèles du MSD", fontsize=17, weight="bold")

	for row, (motion, (motion_label, _)) in enumerate(TRACK_ANALYSIS_RENDER_INPUTS.items()):
		trajectories = msd[motion]
		mean_msd = trajectories.mean(axis=0)
		for column, (model, model_label) in enumerate(TRACK_ANALYSIS_RENDER_MODELS.items()):
			axis = axes[row, column]
			prediction, quality = fits[motion, model]
			# Toutes les courbes pâles partagent une seule entrée dans la légende.
			lines = axis.plot(time, trajectories.T, color="#7796a8", alpha=0.28, lw=0.8)
			lines[0].set_label("MSD individuels")
			axis.plot(time, mean_msd, color="#12344a", lw=2.1, label="MSD moyen")
			if quality >= 0:
				axis.plot(time, prediction, color="#a74230", lw=1.8, ls="--", label="Fit du MSD moyen")
				quality_label = f"Qualité {quality:.3f}".replace(".", ",")
			else: quality_label = "Fit inexploitable"
			axis.text(0.97, 0.06, quality_label, transform=axis.transAxes, ha="right", fontsize=9,
					  bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.86})
			axis.grid(alpha=0.19)
			axis.set_xlim(0, 5)
			if row == 0: axis.set_title(model_label, fontsize=12, weight="bold")
			if column == 0: axis.set_ylabel(f"{motion_label}\nMSD (µm²)", fontsize=10)
			if row == len(TRACK_ANALYSIS_RENDER_INPUTS) - 1: axis.set_xlabel("Écart temporel (s)")

	axes[0, 0].legend(loc="upper left", fontsize=8, framealpha=0.94)
	return figure


# --------------------------------------------------
def test_track_analysis_render(pt):
	"""Exporte les MSD et leurs ajustements pour les trois mouvements de référence."""
	indices = range(1, 100)
	lags = np.arange(indices.start, indices.stop, dtype=float)
	msd = {}
	fits = {}
	for motion, (_, path) in TRACK_ANALYSIS_RENDER_INPUTS.items():
		tracks = pd.read_csv(path)
		result = pt.palm.track_analysis(tracks, False, pixel_size=1, time_step=TRACK_ANALYSIS_RENDER_TIME_STEP, fit_length=4)
		table = result["MSD"]
		columns = Parsing.track_series_columns(table, "MSD")
		assert sorted(columns) == list(indices)
		msd[motion] = table[[columns[index] for index in indices]].to_numpy(dtype=float)
		assert msd[motion].shape == (10, 99)
		assert np.isfinite(msd[motion]).all() and (msd[motion] >= 0).all()
		models, diffusion, alpha, speed, radius = _fit_mean_msd(lags, msd[motion].mean(axis=0), TRACK_ANALYSIS_RENDER_TIME_STEP)
		for model, fit in models.items(): fits[motion, model] = fit
		if motion == "linear": assert diffusion == pytest.approx(0.02, abs=0.004)
		elif motion == "power":
			assert models[motion][1] == pytest.approx(1)
			assert alpha == pytest.approx(2, abs=1e-8)
			assert speed == pytest.approx(0.2, abs=1e-8)
		else: assert radius == pytest.approx(0.5, abs=0.04)

	figure = _make_track_analysis_figure(lags * TRACK_ANALYSIS_RENDER_TIME_STEP, msd, fits)
	figure.savefig(OUTPUT_DIR / "track-analysis-models.png")


# ==================================================
# endregion Rendus spéciaux
# ==================================================
