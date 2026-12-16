"""Génère le palmier filaire et la bille de calibration du tutoriel Astig 3D."""

from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path
from typing import cast

import numpy as np
import tifffile
from scipy.spatial import Delaunay, cKDTree

from palm_tracer.Processing.Astigmatism3D import sigma_model

N_FRAMES = 80
SIZE = 96
PIXEL_NM = 160
THETA_DEG = 10.0
COS_THETA = np.cos(np.deg2rad(THETA_DEG))
SIN_THETA = np.sin(np.deg2rad(THETA_DEG))
SEED = 908576
BEAD_XY = np.array([13.0, 76.0])
CALIBRATION_Z = np.arange(-500, 501, 10)
# Les rangées suivent le format du modèle PALM Tracer (Z0, W, C3, C4, A).
# La largeur au croisement reste proche de 0,81 pixel.
ASTIGMATISM_MODEL = np.array([[-250.0, 205.0, 0.0, 0.150, 77.25081324267508], [250.0, 205.0, 0.0, 0.150, 77.25081324267508]])
# Flux intégré du palmier, des points extérieurs, des points faibles et de la bille.
FLUX = ((1_500, 2_250), (1_550, 2_250), (455, 820), (3_500, 3_900))


def psf_stamp(shape: tuple[int, ...], x: float, y: float, sx: float, sy: float) -> tuple[tuple[slice, slice], np.ndarray]:
	"""
	Évalue une PSF gaussienne dans le repère astigmatique tourné de THETA_DEG.

	:param shape: Dimensions Y et X du plan.
	:param x: Position selon X en pixels.
	:param y: Position selon Y en pixels.
	:param sx: Largeur selon le premier axe du modèle, en pixels.
	:param sy: Largeur selon le second axe du modèle, en pixels.
	:return: Fenêtre et valeurs de la gaussienne de hauteur unitaire.
	"""
	radius = int(np.ceil(3.2 * max(sx, sy)))
	x0, x1 = max(0, int(x) - radius), min(shape[1], int(x) + radius + 1)
	y0, y1 = max(0, int(y) - radius), min(shape[0], int(y) + radius + 1)
	yy, xx = np.ogrid[y0:y1, x0:x1]
	dx, dy = xx - x, yy - y
	# Reprend la convention de rotation employée par l'ajustement gaussien.
	u, v = COS_THETA * dx - SIN_THETA * dy, SIN_THETA * dx + COS_THETA * dy
	return (slice(y0, y1), slice(x0, x1)), np.exp(-0.5 * ((u / sx) ** 2 + (v / sy) ** 2))


def sample_wire(vertices: np.ndarray) -> np.ndarray:
	"""
	Échantillonne une ligne à intervalles réguliers dans l'espace physique.

	:param vertices: Sommets de la ligne, en pixels sur XY et en nanomètres sur Z.
	:return: Positions échantillonnées de la ligne.
	"""
	metric = np.diff(vertices, axis=0) / [1, 1, PIXEL_NM]
	distance = np.r_[0, np.cumsum(np.linalg.norm(metric, axis=1))]
	s = np.linspace(0, distance[-1], int(np.ceil(distance[-1] / 0.38)) + 1)
	return np.column_stack([np.interp(s, distance, axis) for axis in vertices.T])


def trunk(t: np.ndarray, angle: np.ndarray) -> np.ndarray:
	"""
	Évalue la surface du tronc recourbé et effilé.

	:param t: Position relative de la base à la couronne.
	:param angle: Angle autour du tronc, en radians.
	:return: Positions des points sur la surface.
	"""
	return np.column_stack(
		(
			44 + 5 * t**2 + (4.4 - 2.2 * t) * np.cos(angle),
			76 - 41 * t,
			90 * np.sin(np.pi * t) - 25 * t + (200 - 80 * t) * np.sin(angle),
		)
	)


def wireframe() -> np.ndarray:
	"""Construit les arêtes d'un palmier avec un tronc annelé, des nervures et des palmes cambrées."""
	t = np.linspace(0, 1, 100)
	angles = np.linspace(0, 2 * np.pi, 96)
	wires = [trunk(t, np.full_like(t, angle)) for angle in angles[:-1:16]]
	wires.extend(trunk(np.full_like(angles, height), angles) for height in np.linspace(0.03, 0.98, 9))

	root = np.array([49.0, 35.0, -25.0])
	# Chaque palme a son propre axe, avec des pointes devant et derrière la couronne.
	for dx, dy, tip_z, arch_z in (
		(-33, 12, -260, -40),
		(-32, -4, 225, 75),
		(-22, -15, -230, -60),
		(-4, -18, 245, 100),
		(16, -14, -220, -80),
		(32, -3, 245, 70),
		(33, 15, -260, -45),
	):
		norm = np.hypot(dx, dy)
		camber = np.sin(np.pi * t)
		center = root + np.column_stack((dx * t, dy * t - 10 * camber, tip_z * t + arch_z * camber))
		side = np.column_stack((-dy / norm * 4.5 * camber, dx / norm * 4.5 * camber, 49 * camber))
		wires.extend((center - side, center, center + side))
		for node in (23, 41, 58, 76):
			wires.append(np.vstack((center[node] - side[node], center[node], center[node] + side[node])))

	points = np.vstack([sample_wire(wire) for wire in wires])
	# Réunit les jonctions communes sans suréchantillonner le centre de la couronne.
	_, indices = np.unique(np.rint(points / [0.45, 0.45, 65]).astype(int), axis=0, return_index=True)
	return points[np.sort(indices)]


def clutter(rng: np.random.Generator, palm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
	"""
	Crée les parasites de part et d'autre du volume et des points faibles dans la silhouette.

	:param rng: Générateur pseudo-aléatoire de la pile.
	:param palm: Positions des arêtes du palmier.
	:return: Points extérieurs et intérieurs, avec leur profondeur simulée.
	"""
	candidates = rng.uniform([7, 7], [89, 84], (18_000, 2))
	candidates = candidates[np.linalg.norm(candidates - BEAD_XY, axis=1) >= 6.5]
	inside = Delaunay(palm[:, :2]).find_simplex(candidates) >= 0
	distance = cKDTree(palm[:, :2]).query(candidates)[0]
	outer = candidates[~inside & (distance > 4)][:760]
	inner = candidates[inside & (distance > 1.55)][:640]
	high = rng.uniform(423, 490, len(outer)) * rng.choice([-1, 1], len(outer))
	return np.column_stack((outer, high)), np.column_stack((inner, rng.uniform(-225, 225, len(inner))))


def simulate_palms() -> tuple[np.ndarray, np.ndarray]:
	"""
	Simule le palmier, les deux populations parasites et la bille de référence.

	Chaque émetteur du palmier ou du fond n'apparaît que sur un plan.
	La bille apparaît à Z = 0 sur tous les plans et subit la même dérive XY.

	:return: Pile uint16 et positions (indice du plan, X, Y, Z, classe), en pixels sur XY et nanomètres sur Z.
	"""
	rng = np.random.default_rng(SEED + 3)
	palm = wireframe()
	outer, inner = clutter(rng, palm)
	centers = np.vstack((palm, outer, inner))
	classes: np.ndarray = np.repeat([0, 1, 2], [len(palm), len(outer), len(inner)])
	streams: list[list[tuple[float, float, float, int]]] = [[] for _ in range(N_FRAMES)]
	available: np.ndarray = np.ones((N_FRAMES, len(centers)), dtype=bool)
	neighbors = cast(list[list[int]], np.asarray(cKDTree(centers[:, :2]).query_ball_point(centers[:, :2], 5.3)).tolist())
	order = rng.permutation(len(centers)).tolist()
	order.sort(key=lambda i: len(neighbors[i]), reverse=True)
	for index in order:
		free = np.flatnonzero(available[:, index])
		if not free.size:
			# Dans les jonctions denses, limite le nombre de points plutôt que de superposer les PSF.
			continue
		plane = int(rng.choice(free))
		x, y, z = centers[index]
		streams[plane].append((float(x), float(y), float(z), int(classes[index])))
		available[plane, neighbors[index]] = False

	t = np.linspace(0, 1, N_FRAMES)
	drift = np.column_stack((-2.5 * t, 3.2 * t + 0.15 * np.sin(2 * np.pi * t)))
	frames: np.ndarray = np.empty((N_FRAMES, SIZE, SIZE), dtype=np.uint16)
	truth: list[tuple[int, float, float, float, int]] = []
	for plane, (emitters, (dx, dy)) in enumerate(zip(streams, drift, strict=True)):
		frame = np.full((SIZE, SIZE), 72.0)
		emitters.append((float(BEAD_XY[0]), float(BEAD_XY[1]), 0.0, 3))
		for x, y, z, kind in emitters:
			x += dx
			y += dy
			sx, sy = (float(sigma_model(row, z, PIXEL_NM)) for row in ASTIGMATISM_MODEL)
			flux = rng.uniform(*FLUX[kind])
			window, psf = psf_stamp(frame.shape, x, y, sx, sy)
			frame[window] += (flux / psf.sum()) * psf
			truth.append((plane, x, y, z, kind))
		values = rng.poisson(frame) + rng.normal(0, 4, frame.shape)
		frames[plane] = np.clip(np.rint(values), 0, np.iinfo(np.uint16).max)
	return frames, np.asarray(truth)


def simulate_calibration() -> np.ndarray:
	"""Génère 101 plans de 20 × 20 pixels contenant chacun la même bille centrée."""
	rng = np.random.default_rng(SEED + 2)
	stack: np.ndarray = np.empty((len(CALIBRATION_Z), 20, 20), dtype=np.uint16)
	for plane, z in enumerate(CALIBRATION_Z):
		sx, sy = (float(sigma_model(row, float(z), PIXEL_NM)) for row in ASTIGMATISM_MODEL)
		window, psf = psf_stamp(stack.shape[1:], 9.5, 9.5, sx, sy)
		signal = np.full(stack.shape[1:], 80.0)
		signal[window] += (3_600 / psf.sum()) * psf
		stack[plane] = np.clip(np.rint(rng.poisson(signal) + rng.normal(0, 5, signal.shape)), 0, np.iinfo(np.uint16).max)
	return stack


def main(output: Path):
	"""
	Écrit les piles de localisations TYX et de calibration ZYX au format TIFF ImageJ.

	:param output: Dossier où enregistrer les deux piles simulées.
	"""
	output.mkdir(parents=True, exist_ok=True)
	palm, _ = simulate_palms()
	write_options = {
		"imagej": True,
		"compression": "zlib",
		"compressionargs": {"level": 9},
		"predictor": True,
		"resolution": (1000 / PIXEL_NM,) * 2,
	}
	tifffile.imwrite(output / "astig_stack.tif", palm, metadata={"axes": "TYX", "unit": "um"}, **write_options)
	tifffile.imwrite(
		output / "astig_bead.tif",
		simulate_calibration(),
		metadata={"axes": "ZYX", "unit": "um", "spacing": 0.01, "z_origin_nm": -500},
		**write_options,
	)


if __name__ == "__main__":
	parser = ArgumentParser(description=__doc__)
	parser.add_argument("output", type=Path, help="Dossier où écrire les deux TIFF.")
	main(parser.parse_args().output)
