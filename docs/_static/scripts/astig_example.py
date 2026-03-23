"""Traite la pile Astig 3D simulée et enregistre le Z-Stack final."""

from argparse import ArgumentParser  # .	Lit les chemins fournis dans la commande.
from pathlib import Path  # .				Manipule les chemins des piles et des résultats.
from typing import cast  # .				Précise le type des réglages pour l’éditeur.

from palm_tracer import PALMTracer
from palm_tracer.Settings.Groups.HR import DATA_SRC
from palm_tracer.Settings.Types import CheckRangeInt, FileList
from palm_tracer.Tools.FileIO import save_tif


def main(stack: Path, model: Path, pixel_size: int = 160) -> Path:
	"""
	Traite la pile sur le champ entier avec le modèle calibré.

	:param stack: Chemin de la pile TIFF ou STK à traiter.
	:param model: Chemin du modèle d'astigmatisme calibré au format CSV.
	:param pixel_size: Taille du pixel d'acquisition en nanomètres.
	:return: Chemin du TIFF reconstruit.
	"""
	tracer = PALMTracer()  # .													Crée l’objet qui effectuera le traitement.
	settings = tracer.settings  # .												Donne accès aux mêmes réglages que dans l’interface.
	cast(FileList, settings.batch["Files"]).items = [str(stack.resolve())]  # .	Le traitement par lot attend une liste de chemins.
	settings.calibration["Pixel Size"].value = pixel_size  # .					Taille du pixel d’acquisition, en nanomètres.
	settings.calibration["Exposure"].value = 0.050  # .							Intervalle entre les plans, en secondes.

	# Ajuster les deux sigmas à angle fixe, puis utiliser leur asymétrie pour estimer Z.
	localization = settings.localization
	localization.active = True  # .												Active la détection et la localisation.
	localization["Threshold"].value = 14  # .									Retient les signaux faibles que les filtres départageront ensuite.
	localization["ROI Radius"].value = 3  # .									Utilise une fenêtre d’ajustement de 7 × 7 pixels.
	localization["Watershed"].value = True  # .									Aide à séparer les taches lumineuses voisines.
	localization["Fit"].value = 1  # .											Sélectionne l’ajustement gaussien.

	gaussian = localization.gaussian
	gaussian["Mode"].value = 2  # .												Ajuste la position et les largeurs sur X et Y à angle fixe.
	gaussian["Sigma"].value = 1.0  # .											Largeur initiale de la PSF, en pixels.
	gaussian["Theta"].value = 10.0  # .											Utilise la même orientation que pour la calibration.
	gaussian["Z"].value = True  # .												Estime une position axiale à partir des deux largeurs.
	gaussian["Z max"].value = 500  # .											Limite la recherche de Z à la plage calibrée de ±500 nm.
	gaussian["Default Model"].value = False  # .								Sélectionne le modèle fourni à la commande.
	gaussian["Model"].value = str(model.resolve())

	# Chercher la bille sur toute la pile avant de filtrer les localisations.
	settings.filters.active = False
	settings.beads.active = True
	settings.beads["Max Distance"].value = 0.50  # .							Déplacement maximal de la bille entre deux plans, en pixels.
	tracer.process()  # .														Lance la localisation 3D et l’extraction de la bille.
	if tracer.stack is None:
		raise RuntimeError("La pile n’a pas été chargée.")
	if tracer.results["loc"]["Z"].nunique() < 2:
		raise RuntimeError("L’estimation de Z n’a pas produit de positions axiales distinctes. Vérifiez le modèle CSV.")
	if tracer.results.beads.empty:
		raise RuntimeError("Aucune bille fiduciaire extraite pour la correction de dérive.")

	# Appliquer les deux filtres du tutoriel sur le champ entier.
	settings.filters.active = True
	z = cast(CheckRangeInt, settings.filters.localization["Z"])
	z.value = [-350, 350]  # .													Limite la sélection à la plage axiale centrale, en nanomètres.
	z.active = True
	intensity = cast(CheckRangeInt, settings.filters.localization["Intensity"])
	intensity.value = [1100, 10_000_000]  # .									Écarte les signaux sous 1 100 ADU.
	intensity.active = True
	tracer.update_filtered(last=False)  # .										Applique les deux filtres aux résultats bruts.
	if tracer.results.localizations.empty:
		raise RuntimeError("Aucune localisation après filtrage.")

	# À ×8, 160 nm par pixel d'acquisition donnent un pas XY de 20 nm.
	_, height, width = tracer.stack.shape
	settings.rois.set_size(width, height)  # .									Fixe les dimensions du champ entier pour le rendu sans interface.
	hr = settings.hr
	hr["Dimension"].value = 1  # .												Sélectionne le mode Z-Stack.
	hr["Type"].value = 0  # .													Reconstruit les localisations individuelles.
	hr["Source"].value = DATA_SRC["Localization"].index("Z")  # .				Encode la profondeur dans l’intensité du rendu.
	hr["Ratio"].value = 8  # .													Subdivise chaque pixel d’acquisition en huit par axe XY.
	hr.hr_3d["Z Step"].value = 20  # .											Espace les coupes axiales de 20 nm.
	hr["Crop"].value = False  # .												Garde tout le champ d’acquisition.
	hr["Drift Correction"].value = True  # .									Aligne les plans à partir des déplacements de la bille.
	hr["Remove Beads"].value = True  # .										Retire la bille fiduciaire du rendu final.

	volume = tracer.hr()["visualization"]
	if volume.ndim != 3 or volume.shape[0] < 2:
		raise RuntimeError("La reconstruction n’a pas produit de pile Z.")
	output = Path(tracer.path) / "z_stack.tif"
	save_tif(volume, output)  # .												Enregistre toutes les coupes dans un seul TIFF.
	return output


if __name__ == "__main__":
	parser = ArgumentParser(description=__doc__)
	parser.add_argument("stack", type=Path, help="Pile d’analyse TIFF ou STK.")
	parser.add_argument("model", type=Path, help="Modèle d’astigmatisme 3D calibré (CSV).")
	parser.add_argument("--pixel-size", type=int, default=160, help="Taille du pixel d’acquisition en nanomètres (160 par défaut).")
	args = parser.parse_args()  # .												Lit les arguments passés depuis le terminal.
	if not args.stack.is_file(): parser.error(f"Pile introuvable — {args.stack}")
	if not args.model.is_file(): parser.error(f"Modèle introuvable — {args.model}")
	if not 1 <= args.pixel_size <= 1000: parser.error("--pixel-size doit être compris entre 1 et 1 000 nm.")
	print(f"Pile Z enregistrée dans {main(args.stack, args.model, args.pixel_size)}")
