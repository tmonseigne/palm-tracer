"""Analyse la pile SPT simulée et compare les rendus avec et sans correction de dérive."""

from argparse import ArgumentParser  # .	Lit le chemin du TIFF fourni dans la commande.
from pathlib import Path  # .				Manipule les chemins de fichiers et de dossiers.
from typing import cast  # .				Précise le type des réglages pour l’éditeur, sans modifier leur valeur.

from palm_tracer import PALMTracer
from palm_tracer.Settings.Types import CheckInt, CheckRangeFloat, CheckRangeInt, FileList
from palm_tracer.Tools.FileIO import read_tif_shape, save_tif


def main(path: Path):
	"""
	Traite le TIFF et enregistre deux reconstructions au même agrandissement.

	:param path: Chemin de la pile TIFF simulée.
	"""
	# Charger une seule pile et renseigner les valeurs de calibration de l’exemple.
	planes, height, width = read_tif_shape(path)  # .							Lit les dimensions du TIFF.
	pt = PALMTracer()  # .														Crée l’objet qui effectuera le traitement.
	s = pt.settings  # .														Donne accès aux mêmes réglages que dans l’interface.

	# Le traitement par lot attend une liste de chemins, même pour un seul TIFF.
	cast(FileList, s.batch["Files"]).items = [str(path.resolve())]
	s.calibration["Pixel Size"].value = 160  # .								Taille d’un pixel en nanomètres.
	s.calibration["Exposure"].value = 0.020  # .								Intervalle entre deux plans, en secondes.

	# Détecter les taches lumineuses, puis ajuster leur position.
	s.localization.active = True  # .											Active la localisation.
	s.localization["Threshold"].value = 13  # .									Garde les points faibles, quitte à filtrer ensuite.
	s.localization["Watershed"].value = True  # .								Aide à séparer les taches voisines.
	s.localization["ROI Radius"].value = 3  # .									Rayon de la fenêtre d’ajustement, en pixels.
	s.localization["Fit"].value = 1  # .										Sélectionne l’ajustement gaussien.
	s.localization.gaussian["Mode"].value = 2  # .								Ajuste la position et la largeur sur X et Y.
	s.localization.gaussian["Sigma"].value = 1.0  # .							Largeur initiale (écart-type), en pixels.
	s.localization.gaussian["Theta"].value = 0.0  # .							Angle initial de la tache, en degrés.

	# Limiter l’analyse aux localisations de bonne qualité dans la zone choisie.
	s.filters.active = True  # .												Active les filtres sélectionnés ci-dessous.
	quality = cast(CheckRangeFloat, s.filters.localization["XY Quality"])  # .	Récupère le filtre de qualité.
	quality.value = [0.70, 1.00]  # .											Fixe les bornes du score de qualité XY.
	quality.active = True  # .													Active ce filtre pour les localisations.
	s.rois.set_size(width, height)  # .											Définit la taille du champ dans lequel dessiner la ROI.
	s.rois.set_xy_roi(10, 118, 15, 120)  # .									Rectangle en pixels : X min, X max, Y min, Y max.
	cast(CheckInt, s.filters["ROI"]).active = True  # .							Applique le rectangle à la sélection des localisations.
	length = cast(CheckRangeInt, s.filters.tracking["Length"])  # .				Récupère le filtre de durée.
	length.value = [6, planes]  # .												Garde les trajectoires qui couvrent au moins six plans, interruptions comprises.
	length.active = True  # .													Applique le filtre aux trajectoires.
	s.filters["Save"].value = True  # .											Enregistre aussi les tableaux filtrés en CSV.

	# Extraire la bille fiduciaire, suivre les particules et reconnecter les suivis interrompus.
	s.beads.active = True  # .													Recherche la bille qui sert de référence pour la dérive.
	s.beads["Max Distance"].value = 0.50  # .									Distance maximale de la bille entre deux plans, en pixels.
	s.tracking.active = True  # .												Associe les localisations de plan en plan.
	# La reconnexion reprend automatiquement la distance maximale du suivi.
	s.tracking["Max Distance"].value = 2.25  # .								Distance maximale entre deux plans, en pixels.
	s.blinking.active = True  # .												Tente de relier les segments séparés par un clignotement.
	s.blinking["Mode"].value = 1  # .											Sélectionne le mode Diffuse.
	s.blinking["Max Duration"].value = 2  # .									Nombre maximal de plans manquants à reconnecter.
	pt.process()  # .															Lance les étapes activées sur la pile.

	# Préparer les réglages communs aux deux reconstructions haute résolution.
	s.hr["Type"].value = 1  # .													Sélectionne Tracks pour dessiner les trajectoires.
	s.hr["Source"].value = 4  # .												Sélectionne Track Duration pour les colorer d’après leur durée.
	s.hr["Color mode"].value = 1  # .											Conserve la valeur maximale quand des tracés se superposent.
	s.hr["Ratio"].value = 8  # .												Agrandit chaque dimension de l’image d’un facteur huit.
	s.hr["Crop"].value = False  # .												Désactive le recadrage automatique pour comparer le même champ.
	s.hr["Remove Beads"].value = True  # .										Retire le tracé de la bille de l’image finale.

	output = Path(pt.path)  # .													Dossier de résultats créé par PALM Tracer.
	# Génère d’abord l’image sans correction, puis la même image avec correction.
	for drift_correction, filename in ((False, "tracks_without_drift.tif"), (True, "tracks_with_drift.tif")):
		s.hr["Drift Correction"].value = drift_correction  # .					Active ou désactive la correction pour ce rendu.
		save_tif(pt.hr()["visualization"], output / filename)  # .				Calcule le rendu et l’enregistre en TIFF.


if __name__ == "__main__":  # .													Exécute ces lignes quand le script est lancé depuis un terminal.
	parser = ArgumentParser(description=__doc__)  # .							Prépare la lecture du chemin et l’aide de la commande.
	parser.add_argument("tiff", type=Path, help="Chemin de la pile SPT simulée.")
	main(parser.parse_args().tiff)  # .											Lance le traitement sur le fichier indiqué.
