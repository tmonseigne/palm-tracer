"""Teste le widget de calibration et d'estimation axiale par astigmatisme 3D."""

import numpy as np
import pytest
from qtpy.QtCore import Qt

from palm_tracer._tests.Utils import *
from palm_tracer._tests.Utils import _FakeDownload
from palm_tracer.Processing.Astigmatism3D import model_projection_validity, model_validity, sigma_model
from palm_tracer.UI.Astigmatism3DWidget import Astigmatism3DWidget  # Classe

LOC_FILE = INPUT_DIR / "astigmatism_3d_calibration.csv"
MODEL_FILE = "astigmatism_3d_model.csv"
PNG_FILE = "astigmatism_3d_model.png"


# ==================================================
# region Initialisation
# ==================================================
##################################################
def test_widget_creation(qtbot):
	"""Vérifie la création du widget."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	assert "blank" not in w._sanity[0]
	assert list(w._sanity[0])[-1] == "slope_mean"
	assert list(w._sanity[1])[-1] == "astigmatism"
	assert w._sanity[0]["slope_mean"]["label"].text() == "Slope:"
	assert w._sanity[0]["slope_mean"]["unit"].text() == "px/nm"
	assert w._sanity[1]["astigmatism"]["label"].text() == "Astigmatism:"
	assert w._sanity[1]["astigmatism"]["unit"].text() == "nm"
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)
	w.close()


##################################################
def test_sync_spin(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie vérification de lien entre les spins pixel size."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	init = w._spin_z_compute.value()
	w._spin_z_compute.setValue(init + 1)
	assert w._spin_z_estimate.value() == init + 1, "Mise à jour du spin sur Z invalide"

	init = w._spin_px_compute.value()
	w._spin_px_compute.setValue(init + 0.1)
	assert w._spin_px_estimate.value() == init + 0.1, "Mise à jour du spin sur Pixel Size invalide"

	w.close()


# ==================================================
# endregion Initialisation
# ==================================================

# ==================================================
# region Interface utilisateur
# ==================================================
##################################################
@pytest.mark.parametrize("z_max", [100, 250], ids=["small-range", "large-range"])
def test_sanity_check_filters_z_limits(qtbot, z_max):
	"""Vérifie les scores affichés avec les vrais calculs après exclusion des points aux bornes ou au-delà."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w._spin_z_compute.setValue(z_max)
	model = np.array([[-50, 100, 0, 0, 30], [50, 100, 0, 0, 30]], dtype=float)
	pixel_size = 160
	z = np.array([-0.999999, -0.5, 0, 0.5, 0.999999]) * z_max
	valid_points = np.column_stack((sigma_model(model[0], z, pixel_size), sigma_model(model[1], z, pixel_size), z))
	points = np.vstack(([[100, 200, -2 * z_max], [100, 200, -z_max]], valid_points, [[100, 200, z_max], [100, 200, 2 * z_max]]))
	original = points.copy()
	expected_sigma = model_validity(valid_points, model, pixel_size, 1)
	expected_projection = model_projection_validity(valid_points, model, z_max, pixel_size)

	w._update_sanity_values(points, model, pixel_size)

	np.testing.assert_array_equal(points, original)
	for key, value in expected_sigma.items():
		expected_text = f"{100 * value:0.2f}" if "r2" in key else f"{value:0.4f}"
		assert w._sanity[0][key]["value"].text() == expected_text
	for key, value in expected_projection.items():
		column = 0 if key == "slope_mean" else 1
		assert w._sanity[column][key]["value"].text() == f"{value:0.4f}"
	assert w._sanity[0]["r2_x"]["value"].text() == "100.00"
	assert w._sanity[0]["r2_y"]["value"].text() == "100.00"
	w.close()


##################################################
@pytest.mark.parametrize("points", [
		pytest.param(np.empty((0, 3)), id="empty-data"),
		pytest.param(np.array([[1, 2, -101], [1, 2, -100], [1, 2, 100], [1, 2, 101]], dtype=float), id="all-excluded")])
def test_sanity_check_without_valid_points(qtbot, points):
	"""Vérifie la remise à zéro de l'affichage quand aucun point n'est utilisable."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w._spin_z_compute.setValue(100)
	for column in w._sanity:
		for metric in column.values():
			metric["value"].setText("123.45")

	model = np.array([[-50, 100, 0, 0, 30], [50, 100, 0, 0, 30]], dtype=float)
	w._update_sanity_values(points, model, 160)

	for column in w._sanity:
		for metric in column.values():
			assert metric["value"].text().strip() == "--"
	w.close()


# ==================================================
# endregion Interface utilisateur
# ==================================================

# ==================================================
# region Fonctions de rappel
# ==================================================
##################################################
def test_check_loc(qtbot, capsys):
	"""Vérifie le lancement de la calibration sans fichier chargé."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	w._loc = pd.read_csv(LOC_FILE)
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "There are 47 planes and 2 beads in file." in lines[0]

	w._loc.drop(columns=["Bead"], inplace=True)
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "There are 47 planes and at least two localizations per plane. The 'Only one bead' option can't be used." in lines[0]

	w._loc = w._loc.iloc[:-10]
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "There are 47 planes and some planes contain multiple localizations. It is recommended to use the 'Only one bead' option." in lines[0]

	w._loc = w._loc.iloc[:-37]
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "There are 47 planes and only one bead." in lines[0]

	w._loc.drop(columns=["Plane"], inplace=True)
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "No 'Plane' Column in file. 'Get Z from plane' and 'Only one bead' options can't be used." in lines[0]

	w._loc = pd.read_csv(LOC_FILE)
	w._loc["Z"] = 0
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "There are 47 planes and 2 beads in file." in lines[0]

	w._loc.drop(columns=["Z"], inplace=True)
	w._check_loc()
	lines = get_lines_output(capsys)
	assert "There are 47 planes and 2 beads in file." in lines[0]
	w.close()


##################################################
def test_bad_load_loc(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie la gestion des erreurs avec la boîte de dialogue d'ouverture de fichier."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Simuler un "Cancel" sur le QFileDialog
	fake_qfiledialog(Astigmatism3DWidget, None)
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "No file selected." in lines[0]  # On vérifie juste que le warning attendu est bien passé par print_warning

	# Bad file Input
	fake_qfiledialog(Astigmatism3DWidget, "nofile.csv")
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: nofile.csv." in lines[0]
	assert "Unable to read the CSV file" in lines[1]
	assert w._loc.empty

	# Bad Localization Input
	fake_qfiledialog(Astigmatism3DWidget, f"{INPUT_DIR}/tracking.csv")
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file:" in lines[0]
	assert "The localization file is not in the correct format." in lines[1]
	assert w._loc.empty

	# Simuler un "Cancel" sur le QFileDialog
	fake_qfiledialog(Astigmatism3DWidget, None)
	qtbot.mouseClick(w._btn_load_loc_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "No file selected." in lines[0]  # On vérifie juste que le warning attendu est bien passé par print_warning

	# Bad file Input
	fake_qfiledialog(Astigmatism3DWidget, "nofile.csv")
	qtbot.mouseClick(w._btn_load_loc_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: nofile.csv." in lines[0]
	assert "Unable to read the CSV file" in lines[1]
	assert w._loc.empty

	# Bad Localization Input
	fake_qfiledialog(Astigmatism3DWidget, f"{INPUT_DIR}/tracking.csv")
	qtbot.mouseClick(w._btn_load_loc_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file:" in lines[0]
	assert "The localization file is not in the correct format." in lines[1]
	assert w._loc.empty

	w.close()


##################################################
def test_bad_load_model(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie la gestion des erreurs avec la boîte de dialogue d'ouverture de fichier."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Simuler un "Cancel" sur le QFileDialog
	fake_qfiledialog(Astigmatism3DWidget, None)
	qtbot.mouseClick(w._btn_load_model_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "No model file selected." in lines[0]  # On vérifie juste que le warning attendu est bien passé par print_warning

	# Bad Coeffs Input
	fake_qfiledialog(Astigmatism3DWidget, "nofile.txt")
	qtbot.mouseClick(w._btn_load_model_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: nofile.txt." in lines[0]
	assert "Unable to read the model file:" in lines[1]
	assert w._model.empty

	# Bad Model Input
	fake_qfiledialog(Astigmatism3DWidget, f"{INPUT_DIR}/tracking.csv")
	qtbot.mouseClick(w._btn_load_model_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file:" in lines[0]
	assert "The model file is not in the correct format. Expected format: two lines of five values (2x5)." in lines[1]
	assert w._model.empty

	w.close()


##################################################
def test_bad_compute(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration sans fichier chargé."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Compute sans Tif
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Can't Compute model without correct file loaded." in lines[0]
	w.close()


##################################################
def test_compute(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)

	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Lancement du calcul
	w._spin_px_compute.setValue(0.2)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 13  # 4 par modèle affiché + ligne finale
	assert "Model saved successfully." in lines[-1]

	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model_centered.csv", index_col=0)
	assert np.allclose(w._model, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{w._model}"

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	w.close()


##################################################
def test_compute_mean_beads(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)

	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	w._loc.loc[w._loc["Bead"] == 2, "Z"] *= 3  # La deuxième bille a une amplitude 3 fois supérieure (pour avoir une moyenne de 2 × z sur les 2 billes).

	# Lancement du calcul
	w._spin_px_compute.setValue(0.2)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 13  # 4 par modèle affiché + ligne finale
	assert "Model saved successfully." in lines[-1]

	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model_centered.csv", index_col=0)
	# Il n'y a que 2 colonnes ou l'amplitude sur Z a eu une influence : Z0 et W.
	ref["Z0"] *= 2
	ref["W"] *= 2
	assert np.allclose(w._model, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{w._model}"

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	w.close()


##################################################
def test_compute_remove_bead_col(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)

	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	w._loc.drop(columns=["Bead"], inplace=True)  # On supprime la colonne Bead

	# Lancement du calcul
	w._spin_px_compute.setValue(0.2)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 5  # 4 par modèle affiché + ligne finale
	assert "Model saved successfully." in lines[-1]

	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model_centered.csv", index_col=0)
	assert np.allclose(w._model, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{w._model}"

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	w.close()


##################################################
def test_compute_remove_multi(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)

	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Ajout des colonnes
	w._loc["Plane"] = range(1, len(w._loc) + 1)
	w._loc["X"] = 5
	w._loc["Y"] = 5
	w._loc.loc[4:6, "Plane"] = 3  # Même plan pour ceux-là
	w._loc.loc[4:6, "X"] = 3  # Mais x différent

	# Lancement du calcul
	w._spin_px_compute.setValue(0.2)
	qtbot.mouseClick(w._check_only_one, Qt.MouseButton.LeftButton)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 5  # 4 par modèle affiché + ligne finale
	assert "Model saved successfully." in lines[-1]

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	w.close()


##################################################
def test_compute_z(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)

	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Passage de Zmax à 460, coche de Get Z from plane et Z flip
	w._spin_px_compute.setValue(0.2)
	w._spin_z_compute.setValue(460)
	w._check_z_from_plane.setChecked(True)
	w._check_z_flip.setChecked(True)

	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 13  # 4 par modèle affiché + ligne finale
	assert "Model saved successfully." in lines[-1]

	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model_centered.csv", index_col=0)
	assert np.allclose(w._model, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{w._model}"

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	# Suppression de la colonne Plane
	w._loc.drop(columns=["Plane"], inplace=True)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "No Plane Column in file. We can't use it to initialize Z." in lines[0]

	# Ajout d'une colonne Plane de 1 à N.
	w._loc["Plane"] = range(1, len(w._loc) + 1)

	w.close()


##################################################
def test_compute_center_z(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)

	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Lancement du calcul
	w._spin_px_compute.setValue(0.2)
	qtbot.mouseClick(w._check_z_center, Qt.MouseButton.LeftButton)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 13  # 4 par modèle affiché + ligne finale
	assert "Model saved successfully." in lines[-1]

	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model.csv", index_col=0)
	assert np.allclose(w._model, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{w._model}"

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	w.close()


##################################################
def test_compute_bad_model(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de la calibration."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	rng = np.random.default_rng(42)
	w._loc["Sigma X"] = rng.normal(loc=1.0, scale=1.0, size=len(w._loc))
	w._loc["Sigma Y"] = rng.normal(loc=1.0, scale=1.0, size=len(w._loc))

	# Lancement du calcul
	w._spin_px_compute.setValue(0.2)
	qtbot.mouseClick(w._btn_compute, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert len(lines) == 17  # 4 par modèle affiché + 4 lignes Fail Calibration + ligne finale
	assert "Model saved successfully." in lines[-1]

	(INPUT_DIR / MODEL_FILE).unlink(missing_ok=True)

	w.close()


##################################################
def test_bad_estimate(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le lancement de l'estimation sans fichier chargé."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Estimation sans localisation
	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Can't estimate without correct localization file loaded." in lines[0]

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(LOC_FILE))
	qtbot.mouseClick(w._btn_load_loc_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Estimation sans model
	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Can't estimate without correct model file loaded." in lines[0]

	w.close()


##################################################
def test_estimate(qtbot, capsys, monkeypatch, fake_qfiledialog, tmp_path):
	"""Vérifie le lancement de l'estimation."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	localization_file = tmp_path / LOC_FILE.name
	shutil.copy2(LOC_FILE, localization_file)
	backup_dir = tmp_path / "backup"

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(localization_file))
	qtbot.mouseClick(w._btn_load_loc_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Chargement du fichier model
	fake_qfiledialog(Astigmatism3DWidget, str(REF_DIR / MODEL_FILE))
	qtbot.mouseClick(w._btn_load_model_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "Model loaded successfully." in lines[1]
	assert not w._model.empty

	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert f"Backup done at" in lines[0]
	assert (backup_dir / "astigmatism_3d_calibration.csv").is_file()

	w.close()


##################################################
def test_estimate_backup(qtbot, capsys, monkeypatch, fake_qfiledialog, tmp_path):
	"""Vérifie le lancement de l'estimation."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	localization_file = tmp_path / LOC_FILE.name
	shutil.copy2(LOC_FILE, localization_file)
	backup_dir = tmp_path / "backup"

	# Chargement du fichier de localisation
	fake_qfiledialog(Astigmatism3DWidget, str(localization_file))
	qtbot.mouseClick(w._btn_load_loc_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "CSV loaded successfully with 94 points and 11 columns." in lines[1]
	assert not w._loc.empty

	# Chargement du fichier model
	fake_qfiledialog(Astigmatism3DWidget, str(REF_DIR / MODEL_FILE))
	qtbot.mouseClick(w._btn_load_model_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "Model loaded successfully." in lines[1]
	assert not w._model.empty

	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert f"Backup done at" in lines[0]
	assert (backup_dir / "astigmatism_3d_calibration.csv").is_file()

	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)  # Test de multiple backup
	lines = get_lines_output(capsys)
	assert f"Backup done at" in lines[0]
	assert (backup_dir / "astigmatism_3d_calibration_1.csv").is_file()

	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)  # Test de multiple backup
	lines = get_lines_output(capsys)
	assert f"Backup done at" in lines[0]
	assert (backup_dir / "astigmatism_3d_calibration_2.csv").is_file()

	w._check_b_estimate.setChecked(False)  # On recommence sans le backup
	qtbot.mouseClick(w._btn_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert f"Localization file with estimation saved successfully." in lines[0]

	w.close()


# ==================================================
# endregion Fonctions de rappel
# ==================================================

# ==================================================
# region Export Plotly hérité
# ==================================================
##################################################
def test_download(qtbot, capsys, monkeypatch, fake_qfiledialog):
	"""Vérifie le callback de téléchargement du graphique."""
	w = Astigmatism3DWidget()
	qtbot.addWidget(w)
	w.resize(1000, 600)
	w.show()
	qtbot.waitExposed(w)

	# Chargement du fichier model
	fake_qfiledialog(Astigmatism3DWidget, str(REF_DIR / MODEL_FILE))
	qtbot.mouseClick(w._btn_load_model_estimate, Qt.MouseButton.LeftButton)
	lines = get_lines_output(capsys)
	assert "Selected file: " in lines[0]
	assert "Model loaded successfully." in lines[1]
	assert not w._model.empty

	# Simuler un "Cancel" sur le QFileDialog
	fake_qfiledialog(Astigmatism3DWidget, None)
	dl = _FakeDownload("astigmatism.png")
	w._on_download_requested(dl)
	assert dl.canceled

	# Test d'enregistrement de l'image (avec le callback)
	target = Path(REF_DIR / PNG_FILE)
	fake_qfiledialog(Astigmatism3DWidget, str(target))
	dl = _FakeDownload("astigmatism.png")
	w._on_download_requested(dl)

	assert dl.accepted
	assert dl.directory == str(target.parent)
	assert dl.filename == target.name

	w.close()

# ==================================================
# endregion Export Plotly hérité
# ==================================================
