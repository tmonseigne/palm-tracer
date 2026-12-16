# Changelog

Toutes les modifications notables de ce projet seront documentées dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/) et ce projet adhère à [Semantic Versioning](https://semver.org/lang/fr/).

## [1.0.0]

Première version de PALM-Tracer, une extension Napari pour l’analyse de données de microscopie de localisation de molécules uniques (SMLM).

### Ajouté

- **Traitement des acquisitions** — Prévisualisation et traitement par lot de piles TIFF, détection avec seuil automatique ou manuel et localisation par ajustement gaussien. Estimation de la position axiale à partir d’une calibration par astigmatisme 3D.
- **Suivi de molécules uniques** — Construction des trajectoires, reconnexion après scintillement et analyse de la mobilité, notamment par déplacement quadratique moyen (MSD) et estimation de la diffusion.
- **Filtrage et correction** — Sélection par régions d’intérêt et par critères de localisation ou de trajectoire. Extraction de billes fiduciaires pour corriger la dérive ou les exclure de la reconstruction.
- **Reconstruction et visualisation** — Rendus haute résolution des localisations et trajectoires, rendu gaussien, génération de piles en Z, visualisation 3D et exploration interactive des résultats par graphiques.
- **Outils complémentaires** — Alignement de piles, calibration de l’astigmatisme 3D et migration des résultats de l’ancienne version MetaMorph.
- **Installation et prise en main** — Binaires natifs pour Windows, Linux et macOS, documentation en français et en anglais, et exemple guidé d’analyse de trajectoires.
