"""Calibre l’astigmatisme 3D à partir de la pile de bille du tutoriel."""

from argparse import ArgumentParser  # .	Lit les chemins fournis dans la commande.
from pathlib import Path  # .				Manipule les chemins des piles et des résultats.
from typing import cast  # .				Précise le type des réglages pour l’éditeur.

from palm_tracer import PALMTracer
from palm_tracer.Settings.Types import FileList
from palm_tracer.Tools.FileIO import read_tif_shape


def main(stack: Path) -> Path:
	"""
	Localise la bille à angle fixe et enregistre le modèle axial.

	:param stack: Chemin de la pile TIFF de calibration.
	:return: Chemin du modèle CSV créé dans le dossier de résultats.
	"""
	planes, _, _ = read_tif_shape(stack)  # .									Lit le nombre de plans à vérifier après la détection.
	tracer = PALMTracer()  # .													Crée l’objet qui effectuera le traitement.
	settings = tracer.settings  # .												Donne accès aux mêmes réglages que dans l’interface.
	cast(FileList, settings.batch["Files"]).items = [str(stack.resolve())]  # .	Le traitement par lot attend une liste de chemins.
	settings.calibration["Pixel Size"].value = 160  # .							Taille du pixel d’acquisition, en nanomètres.
	settings.calibration["Exposure"].value = 0.050  # .							Intervalle entre les plans, en secondes.
	settings.filters.active = False  # .										Garde tous les plans pour calibrer les deux extrémités de la courbe.

	# La fenêtre doit contenir la PSF jusque dans les plans les plus défocalisés.
	localization = settings.localization
	localization.active = True  # .												Active la détection et la localisation.
	localization["Threshold"].value = 10  # .									Détecte aussi la bille défocalisée, dont le pic est plus faible.
	localization["Watershed"].value = False  # .								La bille isolée n’a pas besoin d’être séparée de taches voisines.
	localization["ROI Radius"].value = 7  # .									Utilise une fenêtre de 15 × 15 pixels pour ajuster la PSF.
	localization["Fit"].value = 1  # .											Sélectionne l’ajustement gaussien.

	gaussian = localization.gaussian
	gaussian["Mode"].value = 2  # .	Ajuste la position et les largeurs sur X et Y à angle fixe.
	gaussian["Sigma"].value = 1.0  # .	Largeur initiale de la PSF, en pixels.
	gaussian["Theta"].value = 10.0  # .	Fixe l’orientation mesurée dans le tutoriel, en degrés.
	tracer.process()  # .	Localise la bille et sauvegarde le tableau des localisations.

	# Pour une bille isolée, chaque plan doit fournir exactement une mesure.
	points = tracer.results["loc"].sort_values("Plane")  # .	Remet les mesures dans l’ordre des plans d’acquisition.
	if points["Plane"].tolist() != list(range(1, planes + 1)):
		raise RuntimeError("La calibration nécessite exactement une localisation par plan.")

	# Le plan central correspond à Z = 0. Chaque pas axial vaut 10 nm.
	points["Z"] = (points["Plane"] - (planes + 1) / 2) * 10
	pixel_size = settings.calibration["Pixel Size"].value
	# Ajuste les courbes et situe leur croisement près de Z = 0.
	model = tracer.palm.astigmatism_3d_calibration(points[["Sigma X", "Sigma Y", "Z"]].to_numpy(dtype=float), pixel_size, center=True)
	output = Path(tracer.path) / "astigmatism_3d_model.csv"  # .	Enregistre le modèle à côté du CSV des localisations.
	model.to_csv(output, lineterminator="\n")
	return output


if __name__ == "__main__":
	parser = ArgumentParser(description=__doc__)
	parser.add_argument("stack", type=Path, help="Pile TIFF de la bille de calibration.")
	args = parser.parse_args()  # .	Lit les arguments passés depuis le terminal.
	if not args.stack.is_file():
		parser.error(f"Pile introuvable — {args.stack}")
	print(f"Modèle enregistré dans {main(args.stack)}")
