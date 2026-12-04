"""Teste la gestion des résultats de PALMTracer."""

from pathlib import Path
from threading import Thread

import numpy as np
import pandas as pd
import pytest
from pandas.testing import assert_frame_equal
from qtpy.QtCore import Qt, QThread
from qtpy.QtGui import QDesktopServices

from palm_tracer.Results import Results
from palm_tracer.Tools import FileIO


# --------------------------------------------------
def make_dataframe(row_count: int) -> pd.DataFrame:
	"""
	Construit un DataFrame minimal contenant le nombre de lignes demandé.

	:param row_count: Nombre de lignes à créer.
	:return: DataFrame construit.
	"""
	return pd.DataFrame(np.arange(row_count), columns=["Value"])


# --------------------------------------------------
@pytest.fixture
def results() -> Results:
	"""Retourne un conteneur de résultats vide."""
	return Results()


# ==================================================
# region Initialisation
# ==================================================
def test_accessors(results, tmp_path):
	"""Vérifie les accès aux résultats et la génération des noms de fichiers."""
	expected_keys = ["loc", "dft", "bds", "trc", "blk", "MSD", "InD", "InV", "Fit",
					 "f_loc", "f_dft", "f_trc", "f_blk", "f_MSD", "f_InD", "f_InV", "f_Fit"]

	assert list(results) == expected_keys, "Les clés des résultats ne sont pas valides."

	data = make_dataframe(2)
	results["loc"] = data
	assert results["loc"] is data, "Le DataFrame retourné doit être celui affecté."

	assert results.stack_name == "", "Le nom de pile initial doit être vide."
	results.stack_name = "stack.tif"
	assert results.stack_name == "stack", "Le nom de pile n'a pas été normalisé."

	expected = tmp_path.resolve() / "localizations-20260827_120000.csv"
	assert results.output_name("localizations", tmp_path, "20260827_120000") == expected
	assert results.output_name_by_key("loc", tmp_path, "20260827_120000") == expected
	assert results.output_name("settings", tmp_path, "20260827_120000", "json") == tmp_path.resolve() / "settings-20260827_120000.json"


# --------------------------------------------------
def test_load(results, tmp_path, monkeypatch, capsys):
	"""Vérifie le chargement d'un fichier, une absence et une erreur de lecture."""
	timestamp = "20260827_120000"
	results.KEYS_TO_FILE = {"loc": "localizations", "bds": "beads", "trc": "tracking"}
	localizations = make_dataframe(2)
	localizations.to_csv(results.output_name_by_key("loc", tmp_path, timestamp), index=False)
	make_dataframe(1).to_csv(results.output_name_by_key("bds", tmp_path, timestamp), index=False)

	real_read_csv = pd.read_csv

	# --------------------------------------------------
	def fake_read_csv(path, *args, **kwargs):
		"""Simule une erreur limitée au fichier de billes."""
		if Path(path).name.startswith("beads-"):
			raise ValueError("invalid beads file")
		return real_read_csv(path, *args, **kwargs)

	monkeypatch.setattr(pd, "read_csv", fake_read_csv)
	results._data["Fit"] = make_dataframe(1)
	notifications = []
	results.connect(lambda _: notifications.append(results["loc"].copy()))
	results.load("stack.tif", tmp_path, timestamp)

	assert len(notifications) == 1
	assert_frame_equal(notifications[0], localizations)
	assert results.stack_name == "stack"
	assert_frame_equal(results["loc"], localizations)
	assert results.results_folder == tmp_path.resolve()
	assert results["bds"].empty
	assert results["trc"].empty
	assert results["Fit"].empty, "Le chargement doit commencer par réinitialiser les anciens résultats."

	output = capsys.readouterr().out
	assert f"Loading files from the '{str(tmp_path.resolve())}' folder with the timestamp {timestamp}." in output
	assert "File 'localizations' loaded successfully." in output
	assert "Error loading file 'beads': invalid beads file" in output
	assert "File 'tracking' not found." in output


# --------------------------------------------------
def test_reset(results):
	"""Vérifie les réinitialisations partielles et complète des résultats."""
	for key in results:
		results._data[key] = make_dataframe(1)

	results.reset_filtered()
	for key in results:
		if key.startswith("f_"):
			assert results[key].empty, f"Le résultat filtré '{key}' devrait être vide."
		else:
			assert not results[key].empty, f"Le résultat original '{key}' devrait être conservé."

	results.reset()
	assert all(results[key].empty for key in results), "Tous les résultats devraient être vides."


# ==================================================
# endregion Initialisation
# ==================================================

# ==================================================
# region Accesseurs
# ==================================================
@pytest.mark.parametrize(("filename", "expected_name"), [
		pytest.param("stack.tif", "stack", id="tiff-file"),
		pytest.param("stack.ome.tif", "stack.ome", id="multiple-suffixes"),
		pytest.param("stack", "stack", id="no-extension")])
def test_stack_name_normalization(results, qtbot, tmp_path, filename, expected_name):
	"""Vérifie le nom normalisé et le chemin complet en infobulle dans les vues existantes et nouvelles."""
	first_ui = results.get_ui("first")
	qtbot.addWidget(first_ui.widget)
	path = tmp_path / "subfolder" / filename

	results.stack_name = str(path)
	second_ui = results.get_ui("second")
	qtbot.addWidget(second_ui.widget)

	assert results.stack_name == expected_name
	assert results.get_status()["File"] == (expected_name, str(path))
	for ui in (first_ui, second_ui):
		assert ui.labels["File"].text() == expected_name
		assert ui.labels["File"].toolTip() == str(path)

	results.stack_name = ""
	assert results.stack_name == ""
	for ui in (first_ui, second_ui):
		assert ui.labels["File"].text() == "No File"
		assert ui.labels["File"].toolTip() == ""


# --------------------------------------------------
@pytest.mark.parametrize("same_path", [
		pytest.param(True, id="same-stack-path"),
		pytest.param(False, id="same-name-different-folder")])
def test_stack_name_results_folder(results, tmp_path, same_path):
	"""Vérifie que le dossier reste associé uniquement lorsque le chemin complet de la pile est inchangé."""
	path = tmp_path / "first" / "stack.tif"
	results.stack_name = str(path)
	results.results_folder = tmp_path

	results.stack_name = str(path if same_path else tmp_path / "second" / "stack.tif")

	assert results.stack_name == "stack"
	assert results.results_folder == (tmp_path.resolve() if same_path else None)


# --------------------------------------------------
def test_active_results(results):
	"""Vérifie les priorités de sélection des différentes variantes de résultats."""
	assert results.get_localization_key() == "loc"
	assert results.localizations is results["loc"]
	for key in ("loc", "f_loc", "dft", "f_dft"):
		results._data[key] = make_dataframe(1)
		assert results.get_localization_key() == key, f"La clé de localisation active devrait être '{key}'."
		assert results.localizations is results[key]

	assert results.get_tracks_key() == "trc"
	assert results.tracks is results["trc"]
	for key in ("trc", "f_trc", "blk", "f_blk"):
		results._data[key] = make_dataframe(1)
		assert results.get_tracks_key() == key, f"La clé de trajectoires active devrait être '{key}'."
		assert results.tracks is results[key]

	assert results.get_track_analysis_key() == ["MSD", "InD", "InV", "Fit"]
	results._data["f_MSD"] = make_dataframe(1)
	results._data["f_Fit"] = make_dataframe(1)
	assert results.get_track_analysis_key() == ["f_MSD", "InD", "InV", "f_Fit"]
	assert results.track_analysis == {
			"MSD": results["f_MSD"],
			"InD": results["InD"],
			"InV": results["InV"],
			"Fit": results["f_Fit"],
			}

	results._data["bds"] = make_dataframe(1)
	assert results.beads is results["bds"]


# --------------------------------------------------
def test_status(results):
	"""Vérifie exactement l'ensemble des statuts dans chaque configuration."""
	expected = {"File":               ("No File", ""),
				"Localizations":      ("0", "0 localizations"),
				"Beads":              ("0", "0 beads"),
				"Tracks":             ("0", "0 tracks"),
				"Tracks Reconnected": ("0", "0 reconnected tracks"),
				"MSD":                ("0", "0 tracks"),
				"Instant D":          ("0", "0 tracks"),
				"Instant V":          ("0", "0 tracks"),
				"MSD Fit":            ("0", "0 tracks")}
	assert results.get_status() == expected

	results.stack_name = "stack.tif"
	for key in ("loc", "bds", "trc", "blk", "MSD", "InD", "InV", "Fit"):
		results._data[key] = make_dataframe(2)
	for key in ("f_loc", "f_trc", "f_blk", "f_MSD", "f_InD", "f_InV", "f_Fit"):
		results._data[key] = make_dataframe(1)

	percentages = "50.00% retained; 50.00% filtered out."
	expected = {"File":               ("stack", "stack.tif"),
				"Localizations":      ("1/2", f"1/2 localizations\n{percentages}"),
				"Beads":              ("2", "2 beads"),
				"Tracks":             ("1/2", f"1/2 tracks\n{percentages}"),
				"Tracks Reconnected": ("1/2", f"1/2 reconnected tracks\n{percentages}"),
				"MSD":                ("1/2", f"1/2 tracks\n{percentages}"),
				"Instant D":          ("1/2", f"1/2 tracks\n{percentages}"),
				"Instant V":          ("1/2", f"1/2 tracks\n{percentages}"),
				"MSD Fit":            ("1/2", f"1/2 tracks\n{percentages}")}
	assert results.get_status() == expected

	results._data["f_blk"] = pd.DataFrame()
	expected["Tracks Reconnected"] = ("2", "2 reconnected tracks")
	assert results.get_status() == expected

	for key in ("f_loc", "f_trc", "f_MSD", "f_InD", "f_InV", "f_Fit"):
		results._data[key] = pd.DataFrame()
	results._data["blk"] = pd.DataFrame()
	expected = {"File":               ("stack", "stack.tif"),
				"Localizations":      ("2", "2 localizations"),
				"Beads":              ("2", "2 beads"),
				"Tracks":             ("2", "2 tracks"),
				"Tracks Reconnected": ("0", "0 reconnected tracks"),
				"MSD":                ("2", "2 tracks"),
				"Instant D":          ("2", "2 tracks"),
				"Instant V":          ("2", "2 tracks"),
				"MSD Fit":            ("2", "2 tracks")}
	assert results.get_status() == expected


# --------------------------------------------------
def test_status_counts_unique_beads(results):
	"""Vérifie que le statut des billes compte leurs identifiants distincts plutôt que leurs localisations."""
	results._data["bds"] = pd.DataFrame({"Bead": [1, 1, 2, 2, 2], "Plane": [1, 2, 1, 2, 3]})
	assert results.get_status()["Beads"] == ("2", "2 beads")


# --------------------------------------------------
@pytest.mark.parametrize(("original_count", "filtered_count", "prefix", "expected"), [
		pytest.param(0, 0, "", ("0", "0 tracks"), id="no-tracks"),
		pytest.param(2, 0, "", ("2", "2 tracks"), id="original-tracks-only"),
		pytest.param(2000, 2000, "", ("2\u00a0000", "2\u00a0000 tracks"), id="all-tracks-preserved"),
		pytest.param(2000, 1000, "", ("1\u00a0000/2\u00a0000", "1\u00a0000/2\u00a0000 tracks\n50.00% retained; 50.00% filtered out."),
					 id="partially-filtered-tracks"),
		pytest.param(2, 1, "Reconnected", ("1/2", "1/2 reconnected tracks\n50.00% retained; 50.00% filtered out."),
					 id="reconnected-filtered-tracks")])
def test_dataframe_status(original_count, filtered_count, prefix, expected):
	"""Vérifie chaque forme de statut individuel."""
	status = Results.get_df_status(make_dataframe(original_count), make_dataframe(filtered_count), "tracks", prefix)
	assert status == expected, f"Statut incorrect.\nAttendu : {expected}\nObtenu : {status}"


# --------------------------------------------------
def test_dataframe_status_counts_unique_tracks():
	"""Vérifie que le statut compte les trajectoires et non leurs points."""
	original = pd.DataFrame({"Track": [1, 1, 2, 2, 2, 3], "X": [0, 1, 2, 3, 4, 5], "Y": [5, 4, 3, 2, 1, 0]})
	filtered = pd.DataFrame({"Track": [1, 1, 3], "X": [0, 1, 5], "Y": [5, 4, 0]})

	status = Results.get_df_status(original, filtered, "tracks")

	assert status == ("2/3", "2/3 tracks\n66.67% retained; 33.33% filtered out.")


# ==================================================
# endregion Accesseurs
# ==================================================

# ==================================================
# region Entrées / sorties
# ==================================================
def test_save(results, tmp_path, monkeypatch):
	"""Vérifie l'enregistrement individuel et celui des résultats filtrés utiles."""
	timestamp = "20260827_120000"
	results._data["loc"] = make_dataframe(3)
	results.save("loc", tmp_path, timestamp)
	filename = results.output_name_by_key("loc", tmp_path, timestamp)
	assert filename.is_file()
	assert_frame_equal(pd.read_csv(filename), results["loc"])
	assert results.results_folder == tmp_path.resolve()

	results._data["f_loc"] = make_dataframe(2)
	results._data["trc"] = make_dataframe(1)
	results._data["f_trc"] = make_dataframe(1)
	results.save_filtered(tmp_path, timestamp)
	assert results.output_name_by_key("f_loc", tmp_path, timestamp).is_file()
	assert not results.output_name_by_key("f_trc", tmp_path, timestamp).exists()

	automatic_timestamp = "20260827_130000"
	monkeypatch.setattr(FileIO, "get_timestamp_for_files", lambda: automatic_timestamp)
	results.save_filtered(tmp_path)
	assert results.output_name_by_key("f_loc", tmp_path, automatic_timestamp).is_file()


# ==================================================
# endregion Entrées / sorties
# ==================================================

# ==================================================
# region Interface
# ==================================================
@pytest.mark.parametrize("folder_kind", [
		pytest.param("unset", id="unset-folder"),
		pytest.param("missing", id="missing-folder")])
def test_open_results_folder_unavailable(results, tmp_path, monkeypatch, folder_kind):
	"""Vérifie qu'aucune ouverture n'est demandée sans dossier disponible."""
	opened_urls = []
	monkeypatch.setattr(QDesktopServices, "openUrl", lambda url: opened_urls.append(url))
	results.results_folder = None if folder_kind == "unset" else tmp_path / "missing"

	results._open_results_folder()

	assert opened_urls == []


# --------------------------------------------------
@pytest.mark.parametrize("folder_kind", [
		pytest.param("existing", id="existing-folder"),
		pytest.param("missing", id="missing-folder"),
		pytest.param("unset", id="unset-folder")])
def test_open_results_folder_button(results, qtbot, tmp_path, monkeypatch, folder_kind):
	"""Vérifie l'ouverture du dossier courant par clic et la désactivation sans dossier disponible."""
	opened_urls = []
	monkeypatch.setattr(QDesktopServices, "openUrl", lambda url: opened_urls.append(url))
	first_ui = results.get_ui("first")
	qtbot.addWidget(first_ui.widget)
	results.stack_name = str(tmp_path / "stack.tif")
	folder = None if folder_kind == "unset" else tmp_path / "results folder"
	if folder_kind == "existing": folder.mkdir()
	results.results_folder = folder
	second_ui = results.get_ui("second")
	qtbot.addWidget(second_ui.widget)

	for ui in (first_ui, second_ui):
		assert ui.open_folder_button.isEnabled() == (folder_kind == "existing")
		assert ui.open_folder_button.toolTip() == (str(folder.resolve()) if folder is not None else "")
	qtbot.mouseClick(first_ui.open_folder_button, Qt.MouseButton.LeftButton)

	if folder_kind == "existing":
		assert len(opened_urls) == 1
		assert opened_urls[0].isLocalFile()
		assert Path(opened_urls[0].toLocalFile()) == folder.resolve()
	else:
		assert opened_urls == []

	# Le changement de pile doit empêcher l'ouverture du dossier de la pile précédente.
	results.stack_name = str(tmp_path / "other-stack.tif")
	assert results.results_folder is None
	for ui in (first_ui, second_ui):
		assert not ui.open_folder_button.isEnabled()
		assert ui.open_folder_button.toolTip() == ""


# --------------------------------------------------
@pytest.mark.parametrize(("category", "cleared_keys"), [
		pytest.param("Localizations", ("loc", "f_loc", "dft", "f_dft"), id="localizations"),
		pytest.param("Beads", ("bds",), id="beads"),
		pytest.param("Tracks", ("trc", "f_trc"), id="tracks"),
		pytest.param("Tracks Reconnected", ("blk", "f_blk"), id="reconnected-tracks"),
		pytest.param("MSD", ("MSD", "f_MSD"), id="msd"),
		pytest.param("Instant D", ("InD", "f_InD"), id="instant-diffusion"),
		pytest.param("Instant V", ("InV", "f_InV"), id="instant-speed"),
		pytest.param("MSD Fit", ("Fit", "f_Fit"), id="msd-fit")])
def test_clear_button(results, qtbot, category, cleared_keys):
	"""Vérifie qu'un clic vide les variantes ciblées, préserve les autres résultats et synchronise les vues."""
	results.stack_name = "stack.tif"
	for key in results:
		results[key] = make_dataframe(2 if key.startswith("f_") else 3)
	original_data = {key: results[key].copy(deep=True) for key in results}
	expected_status = results.get_status()
	kind = "localizations" if category == "Localizations" else "beads" if category == "Beads" else "tracks"
	if category == "Tracks Reconnected": kind = "reconnected tracks"
	expected_status[category] = ("0", f"0 {kind}")

	first_ui = results.get_ui("first")
	second_ui = results.get_ui("second")
	qtbot.addWidget(first_ui.widget)
	qtbot.addWidget(second_ui.widget)

	qtbot.mouseClick(first_ui.clear_buttons[category], Qt.MouseButton.LeftButton)

	for key in results:
		if key in cleared_keys:
			assert results[key].empty, f"Le résultat '{key}' devrait être vidé par la corbeille '{category}'."
		else:
			assert_frame_equal(results[key], original_data[key])
	assert results.stack_name == "stack"
	assert results.get_status() == expected_status
	for ui in (first_ui, second_ui):
		for key, (text, tooltip) in expected_status.items():
			assert ui.labels[key].text() == text
			assert ui.labels[key].toolTip() == tooltip


# --------------------------------------------------
def test_interfaces(results, qtbot):
	"""Vérifie la création, la réutilisation et la synchronisation des interfaces."""
	first_ui = results.get_ui("first", margin=7)
	second_ui = results.get_ui("second")
	qtbot.addWidget(first_ui.widget)
	qtbot.addWidget(second_ui.widget)

	assert results.get_ui("first") is first_ui, "Une interface existante doit être réutilisée."
	assert first_ui.margin == 7

	results.stack_name = "stack.tif"
	results["loc"] = make_dataframe(2)
	results["trc"] = pd.DataFrame({"Track": [1, 1, 2]})
	results["blk"] = pd.DataFrame({"Track": [1, 1]})
	for ui in (first_ui, second_ui):
		assert ui.labels["File"].text() == "stack"
		assert ui.labels["File"].toolTip() == "stack.tif"
		assert ui.labels["Localizations"].text() == "2"
		assert ui.labels["Tracks"].text() == "2"
		assert ui.labels["Tracks Reconnected"].text() == "1"

	results.clean_ui("first")
	results.clean_ui("unknown")
	replacement_ui = results.get_ui("first")
	qtbot.addWidget(replacement_ui.widget)
	assert replacement_ui is not first_ui, "Une interface nettoyée doit être recréée."


# ==================================================
# endregion Interface
# ==================================================


# ==================================================
# region Signaux
# ==================================================
def test_worker_groups_view_updates_in_owner_thread(results, qtbot, monkeypatch):
	"""Vérifie qu'un worker diffère les vues et que leur synchronisation finale reste dans le thread graphique."""
	ui = results.get_ui()
	qtbot.addWidget(ui.widget)
	updates: list[QThread] = []
	errors: list[Exception] = []
	update_status = ui.update_status

	# --------------------------------------------------
	def record_update(status):
		"""Relève le thread et conserve la synchronisation réelle des libellés."""
		updates.append(QThread.currentThread())
		update_status(status)

	# --------------------------------------------------
	def compute():
		"""Produit plusieurs résultats depuis un worker et conserve ses éventuelles erreurs."""
		try:
			with results.signal_blocked():
				results["loc"] = make_dataframe(1)
				results["loc"] = make_dataframe(2)
				results.results_folder = None
				assert updates == []
		except Exception as error: errors.append(error)

	monkeypatch.setattr(ui, "update_status", record_update)
	worker = Thread(target=compute)
	worker.start()
	worker.join(timeout=5)
	assert not worker.is_alive()
	assert errors == []
	qtbot.waitUntil(lambda: len(updates) == 1)
	assert updates == [QThread.currentThread()]
	assert ui.labels["Localizations"].text() == "2"


# --------------------------------------------------
@pytest.mark.parametrize("action", ["replace", "reset", "reset-filtered", "clear"], ids=["replace", "reset", "reset-filtered", "clear-category"])
def test_data_changes_notify_without_interface(results, action):
	"""Vérifie que le modèle notifie ses observateurs même sans interface créée."""
	results["loc"] = make_dataframe(2)
	notifications: list[None] = []
	results.connect(notifications.append)
	if action == "replace": results["loc"] = make_dataframe(1)
	elif action == "reset": results.reset()
	elif action == "reset-filtered": results.reset_filtered()
	else: results._clear_result(("loc", "f_loc", "dft", "f_dft"))
	assert notifications == [None]
	assert results._uis == {}


# --------------------------------------------------
def test_disconnect_results_observer(results):
	"""Vérifie la déconnexion ciblée puis la déconnexion de tous les observateurs."""
	first: list[None] = []
	second: list[None] = []
	results.connect(first.append)
	results.connect(second.append)
	assert results.disconnect(first.append) == 1
	results.reset()
	assert first == []
	assert second == [None]
	assert results.disconnect() == 1
	results.reset()
	assert second == [None]


# --------------------------------------------------
@pytest.mark.parametrize("emit_last", [True, False], ids=["emit-final", "discard"])
def test_blocked_results_notifications(results, emit_last):
	"""Vérifie le regroupement des changements imbriqués et la suppression optionnelle des notifications."""
	notifications: list[None] = []
	results.connect(notifications.append)
	with results.signal_blocked(emit_last):
		results["loc"] = make_dataframe(2)
		with results.signal_blocked(): results.reset_filtered()
		results["bds"] = make_dataframe(1)
		assert notifications == []
	assert notifications == ([None] if emit_last else [])


# --------------------------------------------------
def test_metadata_changes_do_not_notify_data(results, tmp_path):
	"""Vérifie que les métadonnées et la synchronisation des vues ne demandent aucun nouveau rendu."""
	notifications: list[None] = []
	results.connect(notifications.append)
	results.stack_name = "stack.tif"
	results.results_folder = tmp_path
	results.update_uis()
	assert notifications == []

# ==================================================
# endregion Signaux
# ==================================================
