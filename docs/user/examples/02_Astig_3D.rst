Cas 2 : Astigmatisme 3D
=======================

Calibrez un modèle d':term:`astigmatisme <Astigmatisme 3D>` à partir d'une pile de calibration contenant une bille. Appliquez-le ensuite à une acquisition pour estimer la position axiale Z de chaque localisation et reconstruire le volume.

Ouvrir les piles simulées
-------------------------

:download:`Télécharger la pile de calibration <../../_static/samples/astig_bead.tif>` (101 plans de 20 × 20 pixels, 73 ko). La même bille est centrée sur chaque plan, de **−500 à +500 nm**, par pas de **10 nm**.

:download:`Télécharger la pile simulée <../../_static/samples/astig_stack.tif>` (80 plans de 96 × 96 pixels, 841 ko). La pile contient une bille et des points situés à différentes profondeurs.

Après l':ref:`installation <install_page>`, ouvrez :menuselection:`Plugins --> PALM Tracer --> PALM Tracer` dans Napari.
Dans :guilabel:`Batch`, cliquez sur :guilabel:`Add` et sélectionnez :file:`astig_bead.tif`. Gardez :guilabel:`Only one`.

Dans :guilabel:`Calibration`, saisissez **160 nm** dans :guilabel:`Pixel Size (nm)`. Utilisez cette taille de pixel pour les deux piles simulées.

.. note::

   Pour vos propres acquisitions, vérifiez la **taille des pixels** de chaque pile et le **pas axial entre deux plans de calibration** dans les métadonnées.
   Si l'une de ces valeurs manque, retrouvez-la dans les réglages d'acquisition avant de poursuivre.
   Le pas axial se renseigne dans :guilabel:`Plane Interval (nm)` au moment de calculer le modèle. Il vaut **10 nm** pour la pile simulée.

.. figure:: ../../_static/img/examples/astig/sim_batch_setup.svg
   :figclass: centered-caption
   :alt: Fichier astig_bead.tif sélectionné dans Batch, mode Only one et taille de pixel réglée à 160 nm.
   :align: center
   :width: 40%

   Chargement de la pile de calibration et réglage de la taille des pixels

Avec le curseur sous l'image, comparez le premier plan, le plan central et le dernier plan.
La bille est presque ronde au centre. Aux deux extrémités, elle s'allonge selon deux directions perpendiculaires.

.. note::

   Les indices affichés dans Napari commencent à **0**. Les indices **0, 50 et 100** correspondent aux plans **1, 51 et 101** dans la colonne ``Plane`` du CSV.

.. list-table::
   :align: center
   :widths: 1 1 1
   :class: image-grid

   * - .. figure:: ../../_static/img/examples/astig/calibration_raw_000.png
          :figclass: centered-caption
          :alt: Bille allongée au premier plan, indice 0 dans Napari.
          :width: 100%

          Premier plan, indice 0 (−500 nm)

     - .. figure:: ../../_static/img/examples/astig/calibration_raw_050.png
          :figclass: centered-caption
          :alt: Bille presque ronde au plan central, indice 50 dans Napari.
          :width: 100%

          Plan central, indice 50 (0 nm)

     - .. figure:: ../../_static/img/examples/astig/calibration_raw_100.png
          :figclass: centered-caption
          :alt: Bille allongée dans l'autre direction au dernier plan, indice 100 dans Napari.
          :width: 100%

          Dernier plan, indice 100 (+500 nm)

Mesurer l'angle de la PSF
^^^^^^^^^^^^^^^^^^^^^^^^^

L'angle :math:`\theta` décrit l'orientation des axes de la PSF par rapport aux axes de la caméra. On l'estime sur plusieurs plans où la bille est nettement allongée, car l'orientation est moins bien déterminée quand la PSF est presque ronde.

Fixez ensuite cet angle pour la calibration et l'analyse. Les largeurs :math:`\sigma_x` et :math:`\sigma_y` sont ainsi mesurées suivant les mêmes axes dans les deux piles. Fixer l'orientation évite aussi que les fluctuations d'un angle ajusté séparément pour chaque détection perturbent les largeurs utilisées pour estimer Z.

Dans :guilabel:`Processing`, activez :guilabel:`Localization` et :guilabel:`Preview`. Comme la bille est isolée, désactivez :guilabel:`Watershed`. Réglez :guilabel:`ROI Radius` sur **7 pixels** pour que la fenêtre de **15 × 15 pixels** couvre les formes les plus allongées de la PSF.

Dans :guilabel:`Fit`, sélectionnez :guilabel:`Gaussian Fit`, puis :guilabel:`X, Y, SigmaX, SigmaY, Theta`. Laissez :guilabel:`θ` à **0°** comme point de départ de l'ajustement et :guilabel:`3D` décoché.

Cliquez sur :guilabel:`Auto Threshold` au plan central. Sur cette pile, le bouton propose environ **10**. Parcourez les plans jusqu'aux deux extrémités et vérifiez que la bille est détectée une fois sur chacun des **101 plans**. Baissez le seuil si elle disparaît sur les plans où le signal s'étale, ou remontez-le si des points parasites apparaissent.

.. figure:: ../../_static/img/examples/astig/calibration_setup.svg
   :figclass: centered-caption
   :align: center
   :width: 80%
   :alt: Aperçu de la bille avec les commandes de localisation et le mode d'ajustement à angle libre.

   Aperçu de la bille avec les commandes de localisation et le mode d'ajustement à angle libre.

Tracer l'histogramme des orientations
"""""""""""""""""""""""""""""""""""""

Pour mesurer l'angle sur toute la pile, gardez le mode :guilabel:`X, Y, SigmaX, SigmaY, Theta` et lancez :guilabel:`Start Processing` avec la localisation seule et les filtres désactivés.
Les **101 orientations** sont enregistrées en degrés dans la colonne ``Theta`` du CSV des localisations.

Dans :guilabel:`Visualization`, ouvrez le :ref:`Graph Viewer <viewer_graph_page>`. Choisissez :guilabel:`Histogram`, :guilabel:`Localization` et :guilabel:`Theta`.
Dans :guilabel:`Display`, activez :guilabel:`Count` et saisissez **50** dans :guilabel:`Bins`. Activez :guilabel:`Apply Limits` pour retrouver le cadrage de la figure. Décochez cette option pour afficher les valeurs isolées.
La classe la plus peuplée est proche de **10°**. Près du plan central, la PSF presque ronde donne un angle moins bien déterminé, ce qui explique des valeurs éloignées du pic.

.. figure:: ../../_static/img/examples/astig/graph_theta.svg
   :figclass: centered-caption
   :align: center
   :width: 100%
   :alt: Graph Viewer avec la source Theta, 50 classes, le compteur de localisations et le pic autour de 10 degrés.

   Distribution de Theta pour les 101 localisations de la calibration

Estimer l'angle dans la console
"""""""""""""""""""""""""""""""

Vous pouvez aussi estimer l'angle approximativement avec les messages de la console, sans lancer le traitement de toute la pile.
Avec :guilabel:`Preview` actif, la console affiche l'indice du plan courant et les statistiques d'orientation sous ``Theta mean`` et ``Theta median (robust)``.
La moyenne et la médiane résument les orientations lorsque plusieurs points sont localisés sur le même plan. Avec une seule détection, les deux valeurs correspondent à l'angle mesuré pour ce point.

Parcourez, par exemple, les indices **10, 20, 30, 70, 80 et 90** et notez l'angle affiché sur chacun.
La PSF y est assez allongée pour que l'orientation soit mesurable.


.. dropdown:: Voir le journal de l'aperçu dans la console

   .. code-block:: console

      Preview of plane 0 : 2 detected points (1 on the current frame, 0 on the previous frame, 1 on the next frame).
      Sigma X mean: 0.82, Sigma X median (robust): 0.82
      Sigma Y mean: 3.14, Sigma Y median (robust): 3.14
      Theta mean: 10.68°, Theta median (robust): 10.68°, Concentration R: 1.000
      Preview of plane 10 : 3 detected points (1 on the current frame, 1 on the previous frame, 1 on the next frame).
      Sigma X mean: 0.59, Sigma X median (robust): 0.59
      Sigma Y mean: 2.40, Sigma Y median (robust): 2.40
      Theta mean: 9.88°, Theta median (robust): 9.88°, Concentration R: 1.000
      Preview of plane 20 : 3 detected points (1 on the current frame, 1 on the previous frame, 1 on the next frame).
      Sigma X mean: 0.51, Sigma X median (robust): 0.51
      Sigma Y mean: 1.97, Sigma Y median (robust): 1.97
      Theta mean: 10.74°, Theta median (robust): 10.74°, Concentration R: 1.000
      Preview of plane 30 : 3 detected points (1 on the current frame, 1 on the previous frame, 1 on the next frame).
      Sigma X mean: 0.51, Sigma X median (robust): 0.51
      Sigma Y mean: 1.51, Sigma Y median (robust): 1.51
      Theta mean: 9.95°, Theta median (robust): 9.95°, Concentration R: 1.000
      Preview of plane 70 : 3 detected points (1 on the current frame, 1 on the previous frame, 1 on the next frame).
      Sigma X mean: 1.46, Sigma X median (robust): 1.46
      Sigma Y mean: 0.48, Sigma Y median (robust): 0.48
      Theta mean: 9.53°, Theta median (robust): 9.53°, Concentration R: 1.000
      Preview of plane 80 : 3 detected points (1 on the current frame, 1 on the previous frame, 1 on the next frame).
      Sigma X mean: 1.91, Sigma X median (robust): 1.91
      Sigma Y mean: 0.49, Sigma Y median (robust): 0.49
      Theta mean: 10.45°, Theta median (robust): 10.45°, Concentration R: 1.000
      Preview of plane 90 : 3 detected points (1 on the current frame, 1 on the previous frame, 1 on the next frame).
      Sigma X mean: 2.35, Sigma X median (robust): 2.35
      Sigma Y mean: 0.58, Sigma Y median (robust): 0.58
      Theta mean: 9.43°, Theta median (robust): 9.43°, Concentration R: 1.000
      Preview of plane 100 : 2 detected points (1 on the current frame, 1 on the previous frame, 0 on the next frame).
      Sigma X mean: 3.12, Sigma X median (robust): 3.12
      Sigma Y mean: 0.78, Sigma Y median (robust): 0.78
      Theta mean: 10.13°, Theta median (robust): 10.13°, Concentration R: 1.000

Retenez **10°** pour le réglage de l'angle fixe.

Choisir la fenêtre et calculer le modèle
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Repassez en mode :guilabel:`X, Y, SigmaX, SigmaY` et saisissez **10°** dans :guilabel:`θ`. Si vous voulez voir les bords de la fenêtre d'ajustement dans Napari, sélectionnez :guilabel:`Square` dans :guilabel:`ROI Shape` et affichez :guilabel:`ROI Present`. Aux indices **0** et **100** dans Napari, comparez le signal au même contraste avec un rayon de **3**, puis de **7 pixels**. La fenêtre de **7 × 7 pixels** coupe une partie de la PSF allongée. Dans l'essai de référence, l'axe long atteint environ **3,1 pixels** d'écart-type et l'axe court **0,8 pixel**. À contraste constant, la bille paraît moins lumineuse aux extrémités. Le même flux intégré s'étale sur plus de pixels et l'intensité de crête baisse.

.. figure:: ../../_static/img/examples/astig/calibration_roi_radius.png
   :figclass: centered-caption
   :align: center
   :width: 95%
   :alt: Dernier plan avec les fenêtres de rayons 3 et 7 pixels superposées.

   Dernier plan avec les fenêtres de rayons 3 et 7 pixels superposées.

Gardez le rayon de **7 pixels** et cliquez sur :guilabel:`Start Processing` avec la localisation seule, même si vous avez déjà calculé l'histogramme à angle libre. On obtient **101 localisations** avec l'angle fixe, une par plan. Dans :guilabel:`Information`, utilisez :guilabel:`Open results folder` et repérez le CSV de ce dernier traitement pour la calibration.

.. figure:: ../../_static/img/examples/astig/calibration_info.svg
   :figclass: centered-caption
   :alt: Panneau Information avec les 101 localisations de la pile de calibration et le bouton Open results folder.
   :align: center
   :width: 40%

   Résultats de la localisation à angle fixe sur la pile de calibration

Ouvrez :menuselection:`Plugins --> PALM Tracer --> Astigmatism 3D Tool`. Dans :guilabel:`Compute Model`, chargez le CSV avec :guilabel:`Load Localization file (CSV)`. Renseignez **160 nm/px** dans :guilabel:`Pixel Size (nm/px)` et **500 nm** dans :guilabel:`Z Max (nm)`. Activez :guilabel:`Get Z from plane`, entrez **10 nm** dans :guilabel:`Plane Interval (nm)` et laissez :guilabel:`Flip Z` décoché.

Choisissez :guilabel:`Cross` dans :guilabel:`Graph Type`. Vérifiez que les points suivent les deux courbes et que celles-ci se croisent près de Z = 0. Dans :guilabel:`Sigma Sanity Check`, les deux **R²** mesurent la qualité d'ajustement des largeurs de la PSF sur X et sur Y, séparément. Pour ce parcours, visez **plus de 99 %** sur chacun des axes avant de passer à la reconstruction 3D. Ici, R² atteint **99,95 %** sur X et **99,97 %** sur Y.

Pour vos acquisitions, isolez une ou plusieurs billes dans un fichier de calibration séparé, comme ici. Laissez assez de marge autour d'elles pour contenir les PSF les plus étirées et faciliter une détection régulière sur toute la pile.

Le modèle :file:`astigmatism_3d_model.csv` est enregistré à côté du CSV chargé. Gardez son chemin pour traiter la seconde pile. La :ref:`page de l'outil d'astigmatisme 3D <tool_astig_page>` détaille les autres graphes et les métriques d'erreur sur Z.

.. figure:: ../../_static/img/examples/astig/calibration_cross.svg
   :figclass: centered-caption
   :align: center
   :width: 100%
   :alt: Onglet Compute Model avec la taille de pixel, le pas axial, les deux courbes Cross et les points mesurés.

   Onglet Compute Model avec la taille de pixel, le pas axial, les deux courbes Cross et les points mesurés.

Estimer Z et repérer la bille fiduciaire
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Sélectionnez :file:`astig_stack.tif` dans :guilabel:`Batch`. Dans :guilabel:`Calibration`, gardez **160 nm** pour :guilabel:`Pixel Size (nm)`.
Dans :guilabel:`Processing`, ouvrez la section :guilabel:`Localization`. Activez :guilabel:`Watershed`, réglez :guilabel:`ROI Radius` sur **3 pixels** et gardez l'angle fixe de **10°** pour :guilabel:`θ` dans :guilabel:`Gaussian Fit`.

Essayez :guilabel:`Auto Threshold` sur plusieurs plans. Vers le milieu de cette pile, il peut proposer environ **16,7**. Baissez le seuil pour retenir des signaux plus faibles, quitte à garder quelques faux positifs que les filtres permettront de trier. Remontez-le si les détections parasites deviennent trop nombreuses. Le traitement de référence utilise **14**. Vérifiez dans l'aperçu que les détections restent distinctes sur plusieurs plans.

Dans :guilabel:`Gaussian Fit`, cochez :guilabel:`3D`, laissez :guilabel:`Use default model` décoché et indiquez le fichier calibré dans :guilabel:`Specific Model`. Réglez :guilabel:`Z max (nm)` sur **500**. L'estimation recherche ainsi Z entre **−500 et +500 nm**, ce qui évite d'extrapoler les courbes au-delà de la plage de calibration. Activez :guilabel:`Beads Extraction` et réglez :guilabel:`Max Distance` sur **0,50 pixel**. Cliquez sur :guilabel:`Start Processing` avec les filtres désactivés pour extraire la bille sur tout le champ.

.. figure:: ../../_static/img/examples/astig/analysis_controls.svg
   :figclass: centered-caption
   :align: center
   :width: 100%
   :alt: Réglages de localisation avec l'estimation 3D, le modèle sélectionné et la distance d'extraction de la bille.

   Réglages de localisation avec l'estimation 3D, le modèle sélectionné et la distance d'extraction de la bille.

Le traitement de référence donne **4 041 localisations** et une bille suivie sur **80 plans**. Dans le :ref:`HR Viewer <viewer_hr_page>`, choisissez :guilabel:`2D`, :guilabel:`Localization` et :guilabel:`Count`. Décochez :guilabel:`Auto Crop` et :guilabel:`Remove Beads`. Dans la liste des calques, activez les icônes en forme d’œil devant :guilabel:`Beads`, :guilabel:`Points` et :guilabel:`Points Filtered`. Masquez :guilabel:`Visualization` pour distinguer la bille orange, les localisations conservées en vert et, après filtrage, les localisations écartées en rouge.

.. figure:: ../../_static/img/examples/astig/hr_filter_layers.svg
   :figclass: centered-caption
   :align: center
   :width: 100%
   :alt: HR Viewer avant correction de dérive, avec les calques Beads, Points et Points Filtered visibles.

   Affichage de la bille et des localisations dans le HR Viewer.

À zoom et contraste identiques, comparez les positions de la bille avec et sans :guilabel:`Drift Correction`. En bas à gauche, la trace orange se resserre après correction.

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/astig/hr_without_drift.png
          :figclass: centered-caption
          :alt: Sans correction, la dérive étale la trace orange de la bille et disperse les localisations vertes.

          Sans correction de dérive.

     - .. figure:: ../../_static/img/examples/astig/hr_with_drift.png
          :figclass: centered-caption
          :alt: Les positions de la bille, en orange, se regroupent dans le coin inférieur gauche après correction.

          Avec correction de dérive.

Filtrer en deux passes
^^^^^^^^^^^^^^^^^^^^^^

Dans le :ref:`Graph Viewer <viewer_graph_page>`, sélectionnez :guilabel:`Histogram`, :guilabel:`Localization` et :guilabel:`Z`. Activez :guilabel:`Count` et :guilabel:`Apply Limits`, puis réglez :guilabel:`Bins` sur **200** pour retrouver le cadrage des figures.

Dans :guilabel:`Filters`, limitez :guilabel:`Z` à **−350 à +350 nm** et cliquez sur :guilabel:`Update`. Le traitement de référence conserve **3 265 localisations**. Les axes de l’histogramme s’adaptent aux données affichées après filtrage. Dans le HR Viewer, gardez le même cadrage et cliquez sur :guilabel:`Generate` pour faire la comparaison.

.. list-table::
   :align: center
   :width: 95%
   :widths: 50 50
   :class: image-grid

   * - .. figure:: ../../_static/img/examples/astig/graph_z_before.svg
          :target: ../../_static/img/examples/astig/graph_z_before.svg
          :figclass: centered-caption
          :alt: Graph Viewer avant le filtre Z, avec 4 041 localisations et la case Z décochée.

          Avant le filtre Z.

     - .. figure:: ../../_static/img/examples/astig/graph_z_after.svg
          :target: ../../_static/img/examples/astig/graph_z_after.svg
          :figclass: centered-caption
          :alt: Graph Viewer après le filtre Z de −350 à +350 nm, avec 3 265 localisations retenues.

          Après le filtre Z.

Gardez :guilabel:`Drift Correction` active dans les deux vues. Déplacez le curseur pour voir les localisations écartées par le filtre Z, affichées en rouge.

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/astig/hr_with_drift.png
          :figclass: centered-caption
          :alt: Projection XY avant filtrage.

          Avant le filtre Z.

     - .. figure:: ../../_static/img/examples/astig/hr_with_drift_filter_z.png
          :figclass: centered-caption
          :alt: Projection XY après correction de dérive, avec les localisations hors de la plage de Z en rouge.

          Après le filtre Z.

Avec le filtre Z toujours actif, affichez l'histogramme :guilabel:`Integrated Intensity`. Comparez-le avec et sans une borne basse de **1 100 ADU** dans :guilabel:`Intensity`. Après :guilabel:`Update` puis :guilabel:`Generate` dans le HR Viewer, il reste **2 672 localisations** dans l'essai de référence. Les axes de l’histogramme s’adaptent aux valeurs affichées après filtrage.

.. list-table::
   :align: center
   :width: 95%
   :widths: 50 50
   :class: image-grid

   * - .. figure:: ../../_static/img/examples/astig/graph_i_before.svg
          :target: ../../_static/img/examples/astig/graph_i_before.svg
          :figclass: centered-caption
          :alt: Graph Viewer avec le filtre Z seul et 3 265 localisations, dont certaines sous 1 100 ADU.

          Filtre Z seul.

     - .. figure:: ../../_static/img/examples/astig/graph_i_after.svg
          :target: ../../_static/img/examples/astig/graph_i_after.svg
          :figclass: centered-caption
          :alt: Graph Viewer avec les filtres Z et intensité actifs. Il reste 2 672 localisations au seuil de 1 100 ADU.

          Filtres Z et intensité.

La correction de dérive reste active dans les deux vues. Déplacez le curseur pour repérer les points verts qui passent en rouge quand le seuil d’intensité s’ajoute au filtre Z. Les points encore verts dessinent la couronne et le tronc du palmier.

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/astig/hr_with_drift_filter_z.png
          :figclass: centered-caption
          :alt: Rendu corrigé de la dérive avec le filtre Z seul. Des points verts subsistent autour du palmier.

          Filtre Z seul.

     - .. figure:: ../../_static/img/examples/astig/hr_with_drift_filter_zi.png
          :figclass: centered-caption
          :alt: Rendu corrigé de la dérive avec les filtres Z et intensité. La couronne et le tronc se détachent en vert.

          Filtres Z et intensité.


Afficher la profondeur en projection XY
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Gardez les filtres Z et intensité actifs. Dans le HR Viewer, sélectionnez :guilabel:`Z` dans :guilabel:`Source` en mode :guilabel:`2D`. Cochez :guilabel:`Remove Beads` et :guilabel:`Drift Correction`, puis cliquez sur :guilabel:`Generate`.

Affichez :guilabel:`Visualization` et masquez les calques :guilabel:`Beads`, :guilabel:`Points` et :guilabel:`Points Filtered`. Dans les contrôles du calque, choisissez :guilabel:`inferno` pour :guilabel:`colormap`. La position Z des localisations détermine leur intensité dans la projection et la palette rend les différences de profondeur visibles sur les palmes.

.. figure:: ../../_static/img/examples/astig/hr_z_projection.svg
   :figclass: centered-caption
   :align: center
   :width: 100%
   :alt: HR Viewer en mode 2D avec la source Z et les filtres actifs. Les palmes apparaissent en violet, orange et jaune selon leur profondeur.

   Projection XY du palmier où l’intensité code la position Z.


Reconstruire en 3D
^^^^^^^^^^^^^^^^^^

Dans le HR Viewer, gardez les filtres Z et intensité et choisissez :guilabel:`Z-Stack`. Avec un :guilabel:`Upscaling ratio` de **8**, le pas du rendu en XY vaut **20 nm**. Réglez :guilabel:`Z Step (nm)` sur **20** pour obtenir le même pas dans les trois directions, puis cliquez sur :guilabel:`Generate`.

Parcourez les coupes, puis passez Napari en affichage 3D et faites tourner la vue. Certaines palmes visibles ensemble dans la projection XY occupent des profondeurs différentes.

.. figure:: ../../_static/img/examples/astig/z_stack.png
   :target: ../../_static/img/examples/astig/z_stack.gif
   :figclass: centered-caption
   :align: center
   :width: 40%
   :alt: Coupe du Z-Stack du palmier simulé. Le lien ouvre l’animation des coupes.

   Pile Z du palmier simulé.

Version scriptée
----------------

Placez les deux scripts Python et les deux piles TIFF téléchargés dans un même dossier, puis ouvrez un terminal dans ce dossier.

Créer le modèle d’astigmatisme
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

:download:`Télécharger le script de calibration <../../_static/scripts/astig_calibration.py>`. Le script localise la bille à **10°** avec une fenêtre de rayon **7 pixels**. Il associe les plans à des positions espacées de **10 nm** et enregistre :file:`astigmatism_3d_model.csv` dans le dossier de résultats de la pile de calibration.

.. code-block:: console

   python astig_calibration.py astig_bead.tif

.. dropdown:: Voir le script de calibration
   :icon: code

   .. literalinclude:: ../../_static/scripts/astig_calibration.py
      :language: python
      :linenos:
      :tab-width: 4

Reconstruire la pile Z
^^^^^^^^^^^^^^^^^^^^^^

:download:`Télécharger le script de reconstruction <../../_static/scripts/astig_example.py>`. Donnez-lui le chemin de la pile simulée et celui du modèle produit par la première commande. Le script estime Z, extrait la bille pour corriger la dérive, puis applique les filtres Z et intensité sur le champ entier. Il écrit :file:`z_stack.tif` dans le dossier de résultats de la pile simulée, avec un pas de reconstruction de **20 nm** dans les trois directions.

.. code-block:: console

   python astig_example.py astig_stack.tif astig_bead_PALM_Tracer/astigmatism_3d_model.csv

.. dropdown:: Voir le script de reconstruction
   :icon: code

   .. literalinclude:: ../../_static/scripts/astig_example.py
      :language: python
      :linenos:
      :tab-width: 4
