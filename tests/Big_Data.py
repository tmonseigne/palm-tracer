"""Teste les traitements PALM sur des jeux de données volumineux."""

import time

import psutil
import pytest

from palm_tracer.Processing import Palm, Parsing
from palm_tracer.Processing.Drift import extract_beads, get_drift, remove_drift
from palm_tracer.Tools import FileIO
from tests.Utils import *

FILE_0 = "sequence-as-stack-MT0.N1.LD-AS-Exp.tif"
FILE = "uTub_Cy3"

STACK_PATH = INPUT_DIR / "big input" / (FILE + ".tif")
LOC_PATH = INPUT_DIR / "big input" / f"{FILE}-localizations-{get_loc_suffix(threshold=450)}.csv"
TRC_PATH = INPUT_DIR / "big input" / f"{FILE}-tracking-{get_trc_suffix()}.csv"
# Export complet ayant servi à l'extraction des billes sur les 40 000 plans.
DRIFT_LOC_PATH = INPUT_DIR / "big input" / f"{FILE}_PALM_Tracer" / "localizations-20261123_113931.csv"


# --------------------------------------------------
def _measure_call(function, /, *args, **kwargs):
	"""Renvoie le résultat de l'appel et son temps écoulé en secondes."""
	start = time.perf_counter()
	result = function(*args, **kwargs)
	return result, time.perf_counter() - start


# --------------------------------------------------
def _measure_benchmark(function, /, *args, **kwargs):
	"""Mesure le calcul et relève la mémoire du processus de part et d'autre de l'appel."""
	process = psutil.Process()
	memory_before = process.memory_info()
	result, elapsed = _measure_call(function, *args, **kwargs)
	return result, elapsed, (memory_before, process.memory_info())


# --------------------------------------------------
def _measure_native(monkeypatch, palm, symbol):
	"""Enregistre la durée de chaque appel à la fonction native d'origine."""
	native = getattr(palm._dll, symbol)
	timings = []

	def measured(*args):
		"""Transmet les arguments à la DLL et renvoie son résultat."""
		result, elapsed = _measure_call(native, *args)
		timings.append(elapsed)
		return result

	monkeypatch.setattr(palm._dll, symbol, measured)
	return timings


# --------------------------------------------------
def _print_benchmark(label, elapsed, *, memory, **phases):
	"""Affiche les durées en secondes et les relevés mémoire avant et après le calcul."""
	timings = [f"total={elapsed:.3f} s"]
	timings.extend(f"{name}={duration:.3f} s" for name, duration in phases.items())
	print(f"[PALM BENCH] {label}, {', '.join(timings)}", flush=True)
	memory_before, memory_after = memory
	print(f"[PALM BENCH] RSS: {memory_before.rss / 2 ** 20:.1f} -> {memory_after.rss / 2 ** 20:.1f} Mio")
	if hasattr(memory_before, "private"):
		print(f"[PALM BENCH] Mémoire privée: {memory_before.private / 2 ** 20:.1f} -> {memory_after.private / 2 ** 20:.1f} Mio")


# --------------------------------------------------
def test_palm_cpu(monkeypatch):
	"""
	Mesure la localisation de la pile entière avec la DLL CPU courante.

	[PALM BENCH] Localisation CPU, uTub_Cy3.tif, 40_000 plans, 14_702_028 localisations, 15 appels DLL, total=76.194 s, natif=73.196 s
	[PALM BENCH] RSS: 20452.6 -> 22316.6 Mio
	[PALM BENCH] Mémoire privée: 21912.5 -> 23802.5 Mio
	"""
	if not STACK_PATH.is_file(): pytest.skip(f"Pile volumineuse absente : {STACK_PATH}")
	palm = Palm()
	n_planes, height, width = FileIO.read_tif_shape(STACK_PATH)
	# La pile entière est chargée en mémoire, puis l'API dimensionne ses blocs de sortie.
	stack_bytes = n_planes * height * width * np.dtype(np.uint16).itemsize
	if stack_bytes >= psutil.virtual_memory().available:
		pytest.skip(f"RAM insuffisante pour charger la pile {STACK_PATH.name}")

	stack = FileIO.open_tif(STACK_PATH)
	assert stack.shape == (n_planes, height, width)
	fit = 2
	fit_params = get_fit_params(fit)
	native_times = _measure_native(monkeypatch, palm, "Localization")
	localizations, elapsed, memory = _measure_benchmark(palm.localization, stack, default_threshold, default_watershed, fit, fit_params)
	assert not localizations.empty, "Aucune localisation trouvée"
	_print_benchmark(f"Localisation CPU, {STACK_PATH.name}, {n_planes:_} plans, {len(localizations):_} localisations, "
					 f"{len(native_times):_} appels DLL", elapsed, memory=memory, natif=sum(native_times))


# --------------------------------------------------
def test_tracking(monkeypatch):
	"""
	Test pour le process sur des données importantes.

	[PALM BENCH] Suivi, 5_205_035 localisations en entrée, 5_191_466 points suivis, total=3.986 s, natif=0.722 s
	[PALM BENCH] RSS: 1176.1 -> 1534.3 Mio
	[PALM BENCH] Mémoire privée: 2598.3 -> 2956.9 Mio
	"""
	if not LOC_PATH.is_file(): pytest.skip(f"Localisations volumineuses absentes : {LOC_PATH}")

	# Le CSV a été produit avant le renommage des colonnes de qualité.
	localizations = pd.read_csv(LOC_PATH).rename(columns={"MSE XY": "XY Quality", "MSE Z": "Z Quality"})
	palm = Palm()
	native_times = _measure_native(monkeypatch, palm, "Tracking")
	tracks, elapsed, memory = _measure_benchmark(palm.tracking, localizations, max_distance)
	assert len(tracks) > 0, "Aucune localisation trouvée"
	assert len(native_times) == 1
	_print_benchmark(f"Suivi, {len(localizations):_} localisations en entrée, {len(tracks):_} points suivis", elapsed,
					 memory=memory, natif=native_times[0])
	if save_output: tracks.to_csv(TRC_PATH, index=False)


# --------------------------------------------------
def test_track_analysis(monkeypatch):
	"""
	Mesure Track Analysis sur un lot reproductible de trajectoires 2D continues.

	[PALM BENCH] Track Analysis 2D, 240_000 trajectoires × 150 points, fit_length=4, last_to_exclude=4, total=39.586 s, natif=35.995 s
	[PALM BENCH] RSS: 3200.2 -> 4089.0 Mio
	[PALM BENCH] Mémoire privée: 4626.3 -> 5524.1 Mio
	"""
	track_count, point_count = 240_000, 150
	fit_length, last_to_exclude = 4, 4
	pixel_size, time_step = 0.1, 0.02  # µm et s/plan.
	rng = np.random.default_rng(42)
	track_ids = np.arange(1, track_count + 1)
	point_total = track_count * point_count

	# Une diffusion faiblement confinée, avec une mobilité variable selon la trajectoire.
	step_sigma = rng.uniform(0.15, 0.45, size=(track_count, 1, 1))
	xy = rng.normal(size=(track_count, point_count, 2)) * step_sigma
	for plane in range(1, point_count):
		xy[:, plane] += 0.96 * xy[:, plane - 1]
	xy += rng.uniform(10.0, 90.0, size=(track_count, 1, 2))
	x, y = xy.reshape(-1, 2).T
	tracks = pd.DataFrame({"Track": np.repeat(track_ids, point_count), "Plane": np.tile(np.arange(1, point_count + 1), track_count),
						   "Id":    np.arange(1, point_total + 1), "X": x, "Y": y, "Z": 0.0, "Integrated Intensity": 1_000.0, "Surface": 7})

	palm = Palm()
	native_times = _measure_native(monkeypatch, palm, "TrackAnalysis")
	results, elapsed, memory = _measure_benchmark(palm.track_analysis, tracks, False, pixel_size, time_step, fit_length, last_to_exclude)

	assert len(native_times) == 1
	assert set(results) == {"MSD", "InD", "InV", "Fit"}
	assert all(not table.empty for table in results.values())

	_print_benchmark(f"Track Analysis 2D, {track_count:_} trajectoires × {point_count} points, "
					 f"fit_length={fit_length}, last_to_exclude={last_to_exclude}", elapsed, memory=memory, natif=native_times[0])


# --------------------------------------------------
def test_drift():
	"""Mesure l'extraction des billes et la correction de dérive sur un export complet."""
	if not DRIFT_LOC_PATH.is_file(): pytest.skip(f"Localisations de dérive absentes : {DRIFT_LOC_PATH}")
	columns = set(Parsing.FILES_COLUMNS["Beads"]["columns"])
	localizations = pd.read_csv(DRIFT_LOC_PATH, usecols=lambda name: name in columns)
	localizations = localizations.loc[localizations["Integrated Intensity"] > 0]

	# --------------------------------------------------
	def calculate_drift():
		"""Extrait les billes et corrige la dérive sur une bille de référence."""
		beads, extraction = _measure_call(extract_beads, localizations, 1, is_3d=False, strict=False, k=2)
		assert not beads.empty, "Aucune bille trouvée"
		# Une seule bille permet de vérifier que la dérive résiduelle est nulle après correction.
		reference_bead = beads[beads["Bead"] == 1]
		drift, estimation = _measure_call(get_drift, reference_bead, False)
		corrected_beads, correction = _measure_call(remove_drift, reference_bead, drift, False)
		return beads, drift, corrected_beads, {"extraction": extraction, "estimation": estimation, "correction": correction}

	(beads, drift, corrected_beads, phases), elapsed, memory = _measure_benchmark(calculate_drift)
	assert not corrected_beads.empty, "Aucune bille corrigée"
	_print_benchmark(f"Dérive 2D, {len(localizations):_} localisations en entrée", elapsed, memory=memory, **phases)
	if save_output:
		beads.to_csv(f"{OUTPUT_DIR}/{FILE}-beads.csv", index=False)
		drift.to_csv(f"{OUTPUT_DIR}/{FILE}-drift.csv", index=False)
		corrected_beads.to_csv(f"{OUTPUT_DIR}/{FILE}-corrected_beads.csv", index=False)
	drift = get_drift(corrected_beads, False)
	assert np.allclose(drift[["X", "Y", "Z"]].to_numpy(), 0)
