"""Teste l'encapsulation et l'utilisation de la DLL PALM."""

from palm_tracer._tests.Utils import *
from palm_tracer.Processing import Palm, Parsing
from palm_tracer.Processing.Parsing import MODEL_ROWS
from palm_tracer.Tools import FileIO


# ==================================================
# region Initialisation
# ==================================================
##################################################
def test_palm_dll_valid():
	"""Vérifie sur la présence d ela DLL PALM."""
	palm = Palm()
	assert palm.is_valid(), "Erreur lors du chargement de la DLL"


# ==================================================
# endregion Initialisation
# ==================================================

# ==================================================
# region Appels de la DLL
# ==================================================
##################################################
def test_palm_cpu_empty_result():
	"""Vérifie sur le lancement de PALM sur une noire."""
	palm = Palm()
	stack = np.zeros((10, 10, 10), dtype=np.uint16)
	res = palm.localization(stack, default_threshold, default_watershed, default_fit, get_fit_params(default_fit))
	assert res.empty


##################################################
def test_palm_cpu_image():
	"""Vérifie sur le lancement de PALM sur une frame."""
	palm = Palm()
	file = "stack"
	stack = FileIO.open_tif(f"{INPUT_DIR}/{file}.tif")
	for plane in range(stack.shape[0]):
		for fit in range(6):
			suffix = get_loc_suffix(fit)

			localizations = palm.localization(stack[plane], default_threshold, default_watershed, fit, get_fit_params(fit))
			if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-{plane}_{suffix}.csv", index=False)

			assert len(localizations) > 0, "Aucune localisation trouvé"

			path = REF_DIR / f"{file}-localizations-{plane}_{suffix}.csv"
			if path.exists() and path.is_file():
				print(f"Comparaison avec : '{path}'")
				ref = pd.read_csv(path)
				assert compare_points(localizations, ref), f"Test invalide pour les paramètres {plane}_{suffix}"


##################################################
def test_palm_cpu_stack():
	"""Vérifie sur le lancement de PALM sur une pile."""
	palm = Palm()
	file = "stack"
	stack = FileIO.open_tif(f"{INPUT_DIR}/{file}.tif")
	for watershed in [True, False]:
		for fit in range(6):
			suffix = get_loc_suffix(fit, watershed)

			localizations = palm.localization(stack, default_threshold, watershed, fit, get_fit_params(fit))
			if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-{suffix}.csv", index=False)

			assert len(localizations) > 0, "Aucune localisation trouvé"

			path = REF_DIR / f"{file}-localizations-{suffix}.csv"
			if path.exists() and path.is_file():
				print(f"Comparaison avec : '{path}'")
				ref = pd.read_csv(path)
				assert compare_points(localizations, ref, 0.001), f"Test invalide pour les paramètres {suffix}"


##################################################
def test_palm_cpu_stack_plane_selection():
	"""Vérifie sur le lancement de PALM sur une pile."""
	palm = Palm()
	file = "stack"
	stack = FileIO.open_tif(f"{INPUT_DIR}/{file}.tif")
	suffix = get_loc_suffix()

	localizations = palm.localization(stack, default_threshold, default_watershed, default_fit, get_fit_params(default_fit), [2, 3, 4, 5, 6])
	if save_output: localizations.round(6).to_csv(f"{OUTPUT_DIR}/{file}-localizations-plane_select-{suffix}.csv", index=False)
	assert len(localizations) > 0, "Aucune localisation trouvé"
	path = REF_DIR / f"{file}-localizations-plane_select-{suffix}.csv"
	if path.exists() and path.is_file():
		print(f"Comparaison avec : '{path}'")
		ref = pd.read_csv(path)
		assert compare_points(localizations, ref, 0.001), f"Test invalide pour les paramètres {suffix}"


##################################################
def test_palm_cpu_stack_dll_check_quadrant():
	"""Vérifie sur le lancement de PALM sur une pile."""
	palm = Palm()
	suffix = get_loc_suffix()
	file = "stack_quadrant"
	stack = FileIO.open_tif(f"{INPUT_DIR}/{file}.tif")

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

	path = REF_DIR / f"{file}-localizations-{suffix}.csv"
	if path.exists() and path.is_file():
		ref = pd.read_csv(path)
		assert compare_points(localizations, ref), "Test invalide pour la vérification des quadrants."


##################################################
def test_cpu_auto_threshold():
	"""Vérifie l'auto-seuillage avec la DLL CPU."""
	palm = Palm()
	image = FileIO.open_tif(f"{INPUT_DIR}/stack.tif")
	ref = [63.639888, 65.789447, 63.192296, 64.375352, 63.954150,
		   63.400043, 66.521994, 63.373237, 62.515444, 63.866017]
	for i in range(image.shape[0]):
		res = palm.auto_threshold(image[i], get_fit_params(0))
	# print(f"Image {i} : {res:.6f} VS {ref[i]:.6f}")
		assert is_closed(res, ref[i]), f"Le seuil pour l'image {i} vaut {res} au lieu de {ref[i]}"


##################################################
def test_tracking():
	"""Vérifie le tracking."""
	palm = Palm()
	file = "stack"
	for watershed in [True, False]:
		for fit in range(6):
			suffix = get_loc_suffix(fit, watershed)
			suffix_trc = suffix + "-" + get_trc_suffix()

			path = REF_DIR / f"{file}-localizations-{suffix}.csv"
			if path.exists() and path.is_file():
				localizations = pd.read_csv(path)
				tracks = palm.tracking(localizations, max_distance)
				if save_output: tracks.round(6).to_csv(f"{OUTPUT_DIR}/{file}-tracking-{suffix_trc}.csv", index=False)

				assert len(tracks) > 0, "Aucun Tracking trouvé"

				path = REF_DIR / f"{file}-tracking-{suffix_trc}.csv"
				if path.exists() and path.is_file():
					print(f"Comparaison avec : '{path}'")
					ref = pd.read_csv(path)
					assert compare_points(tracks, ref, group_cols=["Track"]), f"Test invalide pour les paramètres {suffix_trc}"
			else:
				Ui.print_warning(f"Fichier de localisations '{path}' indisponible.")

	tracks = palm.tracking(pd.DataFrame(np.zeros((3, Parsing.N_COL_LOC)), columns=Parsing.FILES_COLUMNS["Localization"]["columns"]), max_distance)
	assert tracks.empty

	tracks = palm.tracking(pd.DataFrame(), max_distance)
	assert tracks.empty


##################################################
def test_tracking_discontinuous():
	"""Vérifie sur le tracking avec un fichier qui possède des plans sans localisations."""
	palm = Palm()
	path = INPUT_DIR / f"localizations_discontinuous.csv"
	if path.exists() and path.is_file():
		localizations = pd.read_csv(path)
		tracks = palm.tracking(localizations, max_distance)
		if save_output: tracks.round(6).to_csv(f"{OUTPUT_DIR}/discontinuous-tracking.csv", index=False)


##################################################
def test_blinking_reconnection():
	"""Vérifie le tracking."""
	palm = Palm()
	file = "tracking"
	path = Path(f"{INPUT_DIR}/{file}.csv")
	if path.exists() and path.is_file():
		t_input = pd.read_csv(path)
		for i in range(3):
			t_output = palm.blinking_reconnection(t_input, 1, i, 4, 2)
			if save_output: t_output.round(6).to_csv(f"{OUTPUT_DIR}/{file}-blinking-{i}.csv", index=False)

			assert len(t_output) > 0, "Aucun Tracking trouvé"

			ref_path = REF_DIR / f"{file}-blinking-{i}.csv"
			if ref_path.exists() and ref_path.is_file():
				print(f"Comparaison avec : '{ref_path}'")
				ref = pd.read_csv(ref_path)
				assert compare_points(t_output, ref, group_cols=["Track", "Plane"]), f"Test invalide pour les paramètres {i}"
	else:
		Ui.print_warning(f"Fichier de Tracking '{path}' indisponible.")

	tracks = palm.blinking_reconnection(pd.DataFrame(), 1, 0, 4, 2)
	assert tracks.empty


##################################################
def test_tracks_compute():
	"""Vérifie le tracking."""
	palm = Palm()
	file = "tracking2"
	path = Path(f"{INPUT_DIR}/{file}.csv")
	if path.exists() and path.is_file():
		t_input = pd.read_csv(path)
		# Test avec ou sans les mises à jour de log et la 3D
		for p in [True, False]:
			t_output = palm.tracks_compute(t_input, True, p, p, p, 1, 1, 1, np.array([4], dtype=np.float64))
			for name in ["MSD", "InD", "Fit"]:
				if t_output[name].empty: continue
				if save_output: t_output[name].round(6).to_csv(f"{OUTPUT_DIR}/{file}-{name}-{p}.csv", index=False)

				ref_path = REF_DIR / f"{file}-{name}-{p}.csv"
				if ref_path.exists() and ref_path.is_file():
					print(f"Comparaison avec : '{ref_path}'")
					ref = pd.read_csv(ref_path)
					# Comparaison entre le DataFrame t_output[name] et ref avec une tolérance de 1e-5 et ignore les NaN
					np.testing.assert_allclose(t_output[name].to_numpy(float), ref.to_numpy(float), rtol=1e-5, atol=1e-5, equal_nan=True)

		# Test sur différents modes d'ajustement.
		for mode in range(4):
			t_output = palm.tracks_compute(t_input, False, False, False, False, 1, 1, mode, np.array([4], dtype=np.float64))
			for name in ["MSD", "InD", "Fit"]:
				if t_output[name].empty: continue
				if save_output: t_output[name].round(6).to_csv(f"{OUTPUT_DIR}/{file}-{name}-{mode}.csv", index=False)

				ref_path = REF_DIR / f"{file}-{name}-{mode}.csv"
				if ref_path.exists() and ref_path.is_file():
					print(f"Comparaison avec : '{ref_path}'")
					ref = pd.read_csv(ref_path)
					# Comparaison entre le DataFrame t_output[name] et ref avec une tolérance de 1e-5 et ignore les NaN
					np.testing.assert_allclose(t_output[name].to_numpy(float), ref.to_numpy(float), rtol=1e-5, atol=1e-5, equal_nan=True)

		# Dernier True/False pour la couverture de code
		palm.tracks_compute(t_input, False, True, False, False, 1, 1, 1, np.array([4], dtype=np.float64))
		df = t_input.iloc[[0]].copy()  # Note : les doubles crochets → DataFrame, pas Series
		palm.tracks_compute(df, True, True, False, False, 1, 1, 1, np.array([18], dtype=np.float64))
		palm.tracks_compute(pd.DataFrame(), True, True, False, False, 1, 1, 1, np.array([18], dtype=np.float64))
	else:
		Ui.print_warning(f"Fichier de Tracking '{path}' indisponible.")


##################################################
def test_align():
	"""Vérifie le comportement de l'alignement."""
	palm = Palm()

	# --- Lecture stack ---
	file = "stack"
	stack = FileIO.open_tif(f"{INPUT_DIR}/{file}.tif")
	z, h, w = stack.shape

	# --- Facteurs de test (identité) ---
	factors = np.zeros((2, 10), dtype=np.float64)
	factors[0, 7] = 1.0
	factors[1, 8] = 1.0

	aligned = palm.align(stack, factors, 1)
	if save_output: FileIO.save_tif(aligned, f"{OUTPUT_DIR}/{file}-aligned-copy.tif")
	assert aligned.shape == stack.shape, "Mode Copie : les dimensions doivent être identiques"
	assert np.allclose(aligned, stack, atol=0, rtol=0), "Mode Copie : le résultat doit être IDENTIQUE au stack d'origine."

	aligned = palm.align(stack, factors, 2)
	if save_output: FileIO.save_tif(aligned, f"{OUTPUT_DIR}/{file}-aligned-upsampling.tif")
	assert aligned.shape == (z, 2 * h, 2 * w), "Mode Upscale : pour un stack 3D seule X et Y doivent être doublées."

	def up2_nn(arr): return np.repeat(np.repeat(arr, 2, axis=-2), 2, axis=-1)

	ref = np.stack([up2_nn(stack[z]) for z in range(stack.shape[0])], axis=0)
	assert np.allclose(aligned[..., :-1, :-1], ref[..., :-1, :-1], atol=0, rtol=0), "Mode Upscale : le résultat doit être IDENTIQUE au stack d'origine."
	# On supprime la dernière ligne et colonne, car 0 padding en cas de débord dans l'algo original.

	# --- Facteurs de test (transposition) ---
	factors = np.zeros((2, 10), dtype=np.float64)
	factors[0][8] = 1.0
	factors[1][7] = 1.0

	aligned = palm.align(stack, factors, 1)
	if save_output: FileIO.save_tif(aligned, f"{OUTPUT_DIR}/{file}-aligned-transpose.tif")
	assert aligned.shape == stack.shape, "Mode Transpose : les dimensions doivent être identiques malgrè la transposition."


##################################################
def test_wavelett():
	"""Vérifie le comportement de récupérer un plan d'ondelette."""
	palm = Palm()

	# --- Lecture stack ---
	file = "stack"
	stack = FileIO.open_tif(f"{INPUT_DIR}/{file}.tif")

	for i in range(5):
		wavelett = palm.wavelett(stack, i)
		if save_output: FileIO.save_tif(wavelett, f"{OUTPUT_DIR}/{file}-wavelett-{i}.tif")
		assert wavelett.shape == stack.shape, "Les dimensions doivent être identiques"


##################################################
def test_astigmatism_3d_calibration():
	"""Vérifie le comportement de la calibration de l'astigatisme 3D."""
	palm = Palm()

	# --- Lecture d'un fichier de localisation ---
	localizations = pd.read_csv(INPUT_DIR / "astigmatism_3d_calibration.csv")
	points = localizations.loc[:, ["Sigma X", "Sigma Y", "Z"]].to_numpy(dtype=float, copy=True)
	res = palm.astigmatism_3d_calibration(points, 200, False)
	if save_output: res.round(6).to_csv(OUTPUT_DIR / "astigmatism_3d_model.csv", index=MODEL_ROWS)
	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model.csv", index_col=0)
	assert np.allclose(res, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{res}"

	# Version centrée du modèlle (quasiment aucune différence pour Z0 et aucune pour le reste)
	res = palm.astigmatism_3d_calibration(points, 200, True)
	if save_output: res.round(6).to_csv(OUTPUT_DIR / "astigmatism_3d_model_centered.csv", index=MODEL_ROWS)
	ref = pd.read_csv(REF_DIR / f"astigmatism_3d_model_centered.csv", index_col=0)
	assert np.allclose(res, ref, atol=0.1, rtol=0), f"Résultat incorrect.\nAttendu : \n\t{ref}\nObtenu : \n\t{res}"


##################################################
def test_astigmatism_3d_estimation():
	"""Vérifie le comportement de l'estimation de l'astigmatisme 3D."""
	palm = Palm()

	# --- Lecture des fichiers ---
	localizations = pd.read_csv(INPUT_DIR / "astigmatism_3d_calibration.csv")
	localizations = localizations[localizations["Bead"] == localizations.loc[0, "Bead"]]
	points = localizations.loc[:, ["Sigma X", "Sigma Y", "Z"]].to_numpy(dtype=float, copy=True)
	model = pd.read_csv(REF_DIR / "astigmatism_3d_model.csv", index_col=0)
	res = palm.astigmatism_3d_estimation(points[:, :-1], 200, model.to_numpy(), 460)
	ref = localizations["Z"].to_numpy()

	# Vérification que Z est trié en ordre décroissant
	assert np.all(res[:-1, 0] >= res[1:, 0]), "Le fichier contient les éléments Z en ordre décroissant, le résultat doit donc être dans le même ordre."

	# Vérification très permissive (arrondi et estimateurs sont les fautifs)
	assert np.allclose(res[:, 0], ref, atol=40, rtol=0), f"Résultat incorrect.\nAttendu : {ref}\nObtenu : {res[:, 0]}"

	# Vérification de l'erreur maximale en pixel²
	assert np.max(res[:, 1]) < 0.15, f"Résultat incorrect.\tAttendu : 0.15\tObtenu : {np.max(res[:, 1])}"

# ==================================================
# endregion Appels de la DLL
# ==================================================
