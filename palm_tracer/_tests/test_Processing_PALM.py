""" Fichier des tests pour l'utilisation de la DLL CPU. """
import pandas as pd
import pytest

from palm_tracer._tests.Utils import *
from palm_tracer.Processing import Palm
from palm_tracer.Tools import open_tif

os.makedirs(OUTPUT_DIR, exist_ok=True)  # Créer le dossier de sorties (la première fois, il n'existe pas)


# ==================================================
# region Appels de la DLL
# ==================================================
##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_palm_cpu_image():
	"""Test sur le lancement de PALM sur une frame."""
	palm = Palm()
	file = "stack"
	stack = open_tif(f"{INPUT_DIR}/{file}.tif")
	for plane in range(stack.shape[0]):
		for fit in range(6):
			suffix = get_loc_suffix(fit)

			localizations = palm.localization(stack[plane], default_threshold, default_watershed, fit, get_fit_params(fit))
			if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-{plane}_{suffix}.csv", index=False)

			assert len(localizations) > 0, "Aucune localisation trouvé"

			path = Path(f"{INPUT_DIR}/ref/{file}-localizations-{plane}_{suffix}.csv")
			if path.exists() and path.is_file():
				print(f"Comparaison avec : '{path}'")
				ref = pd.read_csv(path)
				assert compare_points(localizations, ref), f"Test invalide pour les paramètres {plane}_{suffix}"
	assert True


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_palm_cpu_stack():
	"""Test sur le lancement de PALM sur une pile."""
	palm = Palm()
	file = "stack"
	stack = open_tif(f"{INPUT_DIR}/{file}.tif")
	for watershed in [True, False]:
		for fit in range(6):
			suffix = get_loc_suffix(fit, watershed)

			localizations = palm.localization(stack, default_threshold, watershed, fit, get_fit_params(fit))
			if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-{suffix}.csv", index=False)

			assert len(localizations) > 0, "Aucune localisation trouvé"

			path = Path(f"{INPUT_DIR}/ref/{file}-localizations-{suffix}.csv")
			if path.exists() and path.is_file():
				print(f"Comparaison avec : '{path}'")
				ref = pd.read_csv(path)
				assert compare_points(localizations, ref, 0.001), f"Test invalide pour les paramètres {suffix}"
	assert True


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_palm_cpu_stack_plane_selection():
	"""Test sur le lancement de PALM sur une pile."""
	palm = Palm()
	file = "stack"
	stack = open_tif(f"{INPUT_DIR}/{file}.tif")
	suffix = get_loc_suffix()

	localizations = palm.localization(stack, default_threshold, default_watershed, default_fit, get_fit_params(default_fit), [2, 3, 4, 5, 6])
	if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-plane_select-{suffix}.csv", index=False)
	assert len(localizations) > 0, "Aucune localisation trouvé"
	path = Path(f"{INPUT_DIR}/ref/{file}-localizations-plane_select-{suffix}.csv")
	if path.exists() and path.is_file():
		print(f"Comparaison avec : '{path}'")
		ref = pd.read_csv(path)
		assert compare_points(localizations, ref, 0.001), f"Test invalide pour les paramètres {suffix}"


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_palm_cpu_stack_dll_check_quadrant():
	"""	Test sur le lancement de PALM sur une pile."""
	palm = Palm()
	suffix = get_loc_suffix()
	file = "stack_quadrant"
	stack = open_tif(f"{INPUT_DIR}/{file}.tif")

	localizations = palm.localization(stack, default_threshold, default_watershed, default_fit, get_fit_params(default_fit))
	if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-{suffix}.csv", index=False)

	quadrant = {"Top":    localizations['Plane'].isin([3, 4, 7, 8]),
				"Bottom": localizations['Plane'].isin([1, 2, 5, 6, 9, 10]),
				"Left":   localizations['Plane'].isin([1, 4, 5, 8, 9]),
				"Right":  localizations['Plane'].isin([2, 3, 6, 7, 10])}
	assert (localizations.loc[quadrant["Top"], 'Y'] <= 128).all(), "Des éléments ont été trouvé dans la zone noire en haut de l'image."
	assert (localizations.loc[quadrant["Bottom"], 'Y'] >= 128).all(), "Des éléments ont été trouvé dans la zone noire en bas de l'image."
	assert (localizations.loc[quadrant["Left"], 'X'] <= 128).all(), "Des éléments ont été trouvé dans la zone noire à gauche de l'image."
	assert (localizations.loc[quadrant["Right"], 'X'] >= 128).all(), "Des éléments ont été trouvé dans la zone noire à droite de l'image."

	path = Path(f"{INPUT_DIR}/ref/{file}-localizations-{suffix}.csv")
	if path.exists() and path.is_file():
		ref = pd.read_csv(path)
		assert compare_points(localizations, ref), "Test invalide pour la vérification des quadrants."
	assert True


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_cpu_auto_threshold():
	""" Test basique sur l'auto-seuillage avec la DLL CPU. """
	palm = Palm()
	image = open_tif(f"{INPUT_DIR}/stack.tif")
	ref = [63.639888, 65.789447, 63.192296, 64.375352, 63.954150,
		   63.400043, 66.521994, 63.373237, 62.515444, 63.866017]
	for i in range(image.shape[0]):
		res = palm.auto_threshold(image[i], get_fit_params(0))
	# print(f"Image {i} : {res:.6f} VS {ref[i]:.6f}")
		assert is_closed(res, ref[i]), f"Le seuil pour l'image {i} vaut {res} au lieu de {ref[i]}"


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_tracking():
	"""Test basique sur le tracking."""
	palm = Palm()
	file = "stack"
	for watershed in [True, False]:
		for fit in range(6):
			suffix = get_loc_suffix(fit, watershed)
			suffix_trc = suffix + "-" + get_trc_suffix()

			path = Path(f"{INPUT_DIR}/ref/{file}-localizations-{suffix}.csv")
			if path.exists() and path.is_file():
				localizations = pd.read_csv(path)
				tracks = palm.tracking(localizations, max_distance, min_life, decrease, cost_birth)
				if save_output: tracks.round(6).to_csv(f"{OUTPUT_DIR}/{file}-tracking-{suffix_trc}.csv", index=False)

				assert len(tracks) > 0, "Aucun Tracking trouvé"

				path = Path(f"{INPUT_DIR}/ref/{file}-tracking-{suffix_trc}.csv")
				if path.exists() and path.is_file():
					print(f"Comparaison avec : '{path}'")
					ref = pd.read_csv(path)
					assert compare_points(tracks, ref, group_cols=["Track"]), f"Test invalide pour les paramètres {suffix_trc}"
			else:
				print_warning(f"Fichier de localisations '{path}' indisponible.")

	tracks = palm.tracking(pd.DataFrame(), max_distance, min_life, decrease, cost_birth)
	assert tracks.empty


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_blinking_reconnection():
	"""Test basique sur le tracking."""
	palm = Palm()
	file = "tracking"
	path = Path(f"{INPUT_DIR}/{file}.csv")
	if path.exists() and path.is_file():
		t_input = pd.read_csv(path)
		for i in range(3):
			t_output = palm.blinking_reconnection(t_input, 1, i, 4, 2)
			if save_output: t_output.round(6).to_csv(f"{OUTPUT_DIR}/{file}-blinking-{i}.csv", index=False)

			assert len(t_output) > 0, "Aucun Tracking trouvé"

			ref_path = Path(f"{INPUT_DIR}/ref/{file}-blinking-{i}.csv")
			if ref_path.exists() and ref_path.is_file():
				print(f"Comparaison avec : '{ref_path}'")
				ref = pd.read_csv(ref_path)
				assert compare_points(t_output, ref, group_cols=["Track", "Plane"]), f"Test invalide pour les paramètres {i}"
	else:
		print_warning(f"Fichier de Tracking '{path}' indisponible.")

	tracks = palm.blinking_reconnection(pd.DataFrame(), 1, 0, 4, 2)
	assert tracks.empty


##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_tracks_compute():
	"""Test basique sur le tracking."""
	palm = Palm()
	file = "tracking2"
	path = Path(f"{INPUT_DIR}/{file}.csv")
	if path.exists() and path.is_file():
		t_input = pd.read_csv(path)
		# Test avec ou sans les mise à jour de log et la 3D
		for p in [True, False]:
			t_output = palm.tracks_compute(t_input, True, p, p, p, 1, 1, 1, np.array([4], dtype=np.float64))
			for name in ["MSD", "InstantD", "Fit"]:
				if t_output[name].empty: continue
				if save_output: t_output[name].round(6).to_csv(f"{OUTPUT_DIR}/{file}-{name}-{p}.csv", index=False)

				# ref_path = Path(f"{INPUT_DIR}/ref/{file}-{name}-{p}.csv")
				# if ref_path.exists() and ref_path.is_file():
				# 	print(f"Comparaison avec : '{ref_path}'")
				# 	ref = pd.read_csv(ref_path)
				# 	assert compare_points(t_output[name], ref, group_cols=["Track"]), f"Test invalide pour le calcul {name}."

		# Test sur différents mode de fit
		for mode in range(4):
			t_output = palm.tracks_compute(t_input, False, False, False, False, 1, 1, mode, np.array([4], dtype=np.float64))
			for name in ["MSD", "InstantD", "Fit"]:
				if t_output[name].empty: continue
				if save_output: t_output[name].round(6).to_csv(f"{OUTPUT_DIR}/{file}-{name}-{mode}.csv", index=False)

				# ref_path = Path(f"{INPUT_DIR}/ref/{file}-{name}-{mode}.csv")
				# if ref_path.exists() and ref_path.is_file():
				# 	print(f"Comparaison avec : '{ref_path}'")
				# 	ref = pd.read_csv(ref_path)
				# 	assert compare_points(t_output[name], ref, group_cols=["Track"]), f"Test invalide pour le calcul {name}."

		# Dernier True/False pour la couverture de code
		palm.tracks_compute(t_input, False, True, False, False, 1, 1, 1, np.array([4], dtype=np.float64))
		df = t_input.iloc[[0]].copy()  # note les double crochets → DataFrame, pas Series
		palm.tracks_compute(df, True, True, False, False, 1, 1, 1, np.array([18], dtype=np.float64))
		palm.tracks_compute(pd.DataFrame(), True, True, False, False, 1, 1, 1, np.array([18], dtype=np.float64))
	else:
		print_warning(f"Fichier de Tracking '{path}' indisponible.")
	assert True

# ==================================================
# endregion Appels de la DLL
# ==================================================
##################################################
@pytest.mark.skipif(is_not_dll_friendly(), reason="DLL uniquement sur Windows")
def test_spline():
	"""Test basique pour la spline."""
	palm = Palm()
	file = "sequence-as-stack-MT0.N1.LD-2D-Exp"
	# file = "spline_stack"
	stack = open_tif(f"{INPUT_DIR}/{file}.tif")
	# print("GAUSSIAN FIT")
	# localizations = palm.localization(stack, default_threshold, True, 4, get_fit_params(4), [0])
	print("SPLINE FIT")
	localizations = palm.localization(stack, default_threshold, True, 5, get_fit_params(5), [0])
	# localizations = palm.localization(stack, default_threshold, True, 5, get_fit_params(5))
	suffix = get_loc_suffix(5)
	if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-{suffix}.csv", index=False)
	assert True
