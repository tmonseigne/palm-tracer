"""Fournit les filtres applicables aux localisations et aux trajectoires."""

from __future__ import annotations

from typing import cast

import numpy as np
import pandas as pd

from palm_tracer.Settings import ROIManager
from palm_tracer.Settings.Groups import Filters
from palm_tracer.Settings.Types import CheckIntSelection, CheckRangeFloat, CheckRangeInt


# --------------------------------------------------
class Filtering:
	"""
	Applique les paramètres de filtrage aux localisations et aux trajectoires.

	:param filters: Groupe des paramètres de filtrage.
	:param rois: Gestionnaire des zones d'intérêt utilisées pour le filtrage spatial.
	"""

	filters: Filters
	"""Paramètres de filtrage appliqués aux données."""
	rois: ROIManager
	"""Gestionnaire des zones d'intérêt du filtrage spatial."""

	# --------------------------------------------------
	def __init__(self, filters: Filters, rois: ROIManager):
		"""
		Initialise l'instance.

		:param filters: Groupe des Paramètres de filtrage.
		:param rois: Gestionnaire des zones d'intérêt utilisées pour le filtrage spatial.
		"""
		self.filters = filters
		self.rois = rois

	# --------------------------------------------------
	def localization(self, datas: pd.DataFrame) -> pd.DataFrame:
		"""
		Filtre un DataFrame de localisation.

		:param datas: DataFrame à filtrer.
		:return: :class:`DataFrame <pandas.DataFrame>` filtré.
		"""
		if datas.empty or not self.filters.active: return datas
		res = self.rois.filtering_dataframe(datas)
		f = self.filters.localization
		filters = [[self.filters["Plane"], "Plane"], [f["Z"], "Z"],
				   [f["Intensity"], "Integrated Intensity"],
				   [f["Sigma X"], "Sigma X"], [f["Sigma Y"], "Sigma Y"],
				   [f["Theta"], "Theta"], [f["Circularity"], "Circularity"],
				   [f["XY Quality"], "XY Quality"], [f["Z Quality"], "Z Quality"]]

		for filt, col in filters:
			if isinstance(filt, (CheckRangeFloat, CheckRangeInt)) and filt.active:
				limits = filt.value
				res = res[res[col].between(limits[0], limits[1])]  # Bornes incluses
		return res

	# --------------------------------------------------
	def tracking(self, datas: pd.DataFrame) -> pd.DataFrame:
		"""
		Filtre un DataFrame de trajectoires.
		Limite d'abord les points aux plans sélectionnés, puis filtre les trajectoires par identifiant,
		longueur et pourcentage de points dans la ROI. Ces deux derniers critères portent sur les points retenus.
		La ROI est ignorée lorsque le critère de pourcentage est désactivé. Sinon, elle sélectionne
		les trajectoires sans retirer leurs points extérieurs ; le filtre des plans reste indépendant.

		:param datas: DataFrame à filtrer.
		:return: :class:`DataFrame <pandas.DataFrame>` filtré.
		"""
		if datas.empty or not self.filters.active: return datas
		plane_filter = cast(CheckRangeInt, self.filters["Plane"])
		track_filter = cast(CheckIntSelection, self.filters.tracking["Track"])
		length_filter = cast(CheckRangeInt, self.filters.tracking["Length"])
		time_filter = cast(CheckRangeInt, self.filters.tracking["ROI Time"])
		if not any((plane_filter.active, track_filter.active, length_filter.active, time_filter.active)): return datas

		res = datas
		# Filtre sur les plans, avec bornes incluses.
		if plane_filter.active:
			limits = plane_filter.value
			res = res[res["Plane"].between(limits[0], limits[1])]

		# Filtre sur les identifiants de trajectoire
		if track_filter.active and not res.empty:
			mask: np.ndarray = np.zeros(len(res), dtype=bool)
			for minimum, maximum in track_filter.ranges: mask |= res["Track"].between(minimum, maximum).to_numpy()
			res = res[mask]

		# Length Filter
		if length_filter.active and not res.empty:
			limits = length_filter.value
			counts = res.groupby("Track").size()  # .								  Comptage par trajectoire
			keep_ids = counts.index[(counts >= limits[0]) & (counts <= limits[1])]  # IDs de trajectoires gardées: min_len <= nb points <= max_len
			res = res[res["Track"].isin(keep_ids)]  # .								  Filtrage (on garde l'ordre original)

		# La ROI sélectionne des trajectoires entières, uniquement lorsque le critère de pourcentage est actif.
		if not time_filter.active or res.empty: return res
		points = res.reset_index(drop=True)
		inside = self.rois.filtering_dataframe(points)  # .									  Liste des points à l'intérieur de la ROI
		counts = points.groupby("Track").size()  # .										  Nombre de points par trajectoires
		inside_counts = inside.groupby("Track").size().reindex(counts.index, fill_value=0)  # Nombre de points par trajectoires dans la ROI
		percentages = inside_counts.mul(100.0).div(counts)  # .								  Pourcentage à l'intérieur
		limits = time_filter.value
		keep_ids = percentages.index[percentages.between(limits[0], limits[1])]
		# Conserve tous les points des trajectoires retenues, y compris ceux à l'extérieur de la ROI.
		res = res[res["Track"].isin(keep_ids)]
		return res

	# --------------------------------------------------
	def track_analysis(self, tracks: pd.DataFrame, msd: pd.DataFrame, instant_d: pd.DataFrame, instant_v: pd.DataFrame,
					   fit: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
		"""
		Filtre un DataFrame d'analyse des trajectoires.

		:param tracks: DataFrame de trajectoires.
		:param msd: DataFrame de calcul des MSD.
		:param instant_d: DataFrame de calcul de la diffusion instantanée.
		:param instant_v: DataFrame de calcul de la vitesse instantanée.
		:param fit: DataFrame de calcul de l'ajustement.
		:return: DataFrames filtrés.
		"""
		o_trc = self.tracking(tracks)
		o_msd = msd.copy()
		o_ind = instant_d.copy()
		o_inv = instant_v.copy()
		o_fit = fit.copy()
		if not self.filters.active: return o_trc, o_msd, o_ind, o_inv, o_fit
		if o_trc.empty: return o_trc, o_msd.iloc[0:0], o_ind.iloc[0:0], o_inv.iloc[0:0], o_fit.iloc[0:0]

		f = self.filters.tracking

		# ----- Base : Identifiants communs aux séries disponibles -----
		id_sets: list[set[int]] = []
		for df in (o_trc, o_msd, o_ind, o_inv, o_fit):
			# Évite d'ajouter un ensemble vide qui annulerait l'intersection
			if not df.empty and "Track" in df.columns: id_sets.append(set(df["Track"].unique().tolist()))
		keep_ids = set.intersection(*id_sets)

		# ----- Filtre sur Instant D -----
		f_tmp = cast(CheckRangeInt, f["Instant D"])
		if f_tmp.active and not o_ind.empty:
			limits_d = f_tmp.value
			o_ind = o_ind[o_ind["Track"].isin(keep_ids)]  # .					 Restreindre aux trajectoires admissibles jusqu'ici
			if not o_ind.empty:
				val_cols = [c for c in o_ind.columns if c != "Track"]  # .		 Colonnes de valeurs : toutes sauf Track
				vals = o_ind[val_cols]
				vals_np = vals.to_numpy(dtype=float)  # .						 Convertir en numpy pour un contrôle fin
				finite = np.isfinite(vals_np)  # .								 Masque des valeurs finies (ni NaN, ni ±inf)
				outside = (vals_np <= limits_d[0]) | (vals_np >= limits_d[1])  # Valeurs hors bornes (sur le numpy brut)
				outside &= finite  # .											 On ne compte les "outside" que là où c'est vraiment une valeur finie
				n_valid, n_out = finite.sum(axis=1), outside.sum(axis=1)  # .	 Nombre de valeurs valides/hors bornes par ligne
				pct_out_np = np.zeros_like(n_out, dtype=float)  # .				 Pourcentage hors bornes (évite la division par 0 avec where=)
				np.divide(n_out, n_valid, out=pct_out_np, where=n_valid > 0)
				pct_out = pd.Series(pct_out_np * 100.0, index=o_ind.index)

				# avec une troisième valeur limit[2] qui serait le pourcentage maximal d'échecs autorisé
				# Ou alors un nouveau type de paramètre Instant D Failure Tolerance (%), je vais mettre 50% ici
				ok_ids = set(map(int, np.unique(o_ind.loc[pct_out <= 50.0, "Track"].to_numpy())))
				keep_ids &= ok_ids

		# ----- Filtre sur l'ajustement -----
		if not o_fit.empty:
			o_fit = o_fit[o_fit["Track"].isin(keep_ids)]  # Restreindre aux trajectoires admissibles jusqu'ici
			if not o_fit.empty:
				filters = [
						# Quel que soit l'ajustement.
						[f["D Coeff"], "D(0) (μm²/s)"],
						# Ajustement par loi de puissance
						[f["Alpha"], "Alpha"],
						[f["Speed"], "Average Speed (Last-First)(μm/s)"],
						# Ajustement exponentiel
						[f["Confinement"], "Confinement Radius (μm)"]]

				for filt, col in filters:
					if col in o_fit.columns and isinstance(filt, (CheckRangeFloat, CheckRangeInt)) and filt.active:
						limits = filt.value
						o_fit = o_fit[o_fit[col].between(limits[0], limits[1])]  # Bornes incluses

				keep_ids &= set(o_fit["Track"].unique().tolist())

		# ----- Filtre final des trajectoires restantes -----
		if not o_trc.empty: o_trc = o_trc[o_trc["Track"].isin(keep_ids)]
		if not o_msd.empty: o_msd = o_msd[o_msd["Track"].isin(keep_ids)]
		if not o_ind.empty: o_ind = o_ind[o_ind["Track"].isin(keep_ids)]
		if not o_inv.empty: o_inv = o_inv[o_inv["Track"].isin(keep_ids)]
		if not o_fit.empty: o_fit = o_fit[o_fit["Track"].isin(keep_ids)]
		return o_trc, o_msd, o_ind, o_inv, o_fit
