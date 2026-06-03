Cas 1 : Single Particle Tracking (SPT)
======================================

Suivez des particules dans une pile de :term:`SPT <SPT (Single-Particle Tracking)>`. Filtrez les détections, reconnectez les trajectoires interrompues,
puis utilisez une bille fiduciaire pour corriger la dérive.

Ouvrir la pile
--------------

:download:`Télécharger la pile simulée <../../_static/samples/spt_stack.tif>` (232 plans de 128 × 128 pixels, 4,4 Mo).
La pile contient une bille brillante, des particules mobiles et des détections parasites.

Après l':ref:`installation <install_page>`, ouvrez :menuselection:`Plugins --> PALM Tracer --> PALM Tracer` dans Napari.
Dans :guilabel:`Batch`, cliquez sur :guilabel:`Add` et sélectionnez le TIFF. Gardez :guilabel:`Only one`.

Dans :guilabel:`Calibration`, saisissez **160 nm** dans :guilabel:`Pixel Size (nm)` et **0,020 s** dans :guilabel:`Time Step (s/plane)`.

.. warning::

   Pour une autre pile, réglez la taille de pixel et l'intervalle entre deux plans d'après les métadonnées du fichier.
   Si une valeur manque, vérifiez les réglages de l'acquisition avant de poursuivre.

.. figure:: ../../_static/img/examples/spt/setup.svg
   :figclass: centered-caption
   :alt: Fichier simulé sélectionné dans Batch, avec la taille de pixel et le pas de temps.
   :align: center
   :width: 40%

   Chargement de la pile et calibration

Dans le volet des calques de Napari, sélectionnez :guilabel:`Raw`. Déplacez les deux poignées de :guilabel:`contrast limits`
pour faire ressortir les signaux faibles du fond. Dans :guilabel:`colormap`, choisissez une palette, par exemple :guilabel:`magma`.
Parcourez la pile avec le curseur sous l’image. Sur le plan central, la bille est le point brillant en bas à gauche.

.. figure:: ../../_static/img/examples/spt/raw_display.svg
   :figclass: centered-caption
   :alt: Contraste et palette magma du calque Raw à gauche, avec le plan central et le curseur de plans à droite.
   :align: center
   :width: 100%

   Réglage du contraste et de la palette du calque Raw dans Napari

Régler la localisation
----------------------

Dans :guilabel:`Processing`, activez :guilabel:`Localization` et cochez :guilabel:`Preview`. Activez :guilabel:`Watershed`
pour aider à séparer les particules voisines. Réglez :guilabel:`ROI Radius` sur **3 pixels** pour définir le rayon de la fenêtre
d’ajustement de la :term:`PSF <PSF (Point Spread Function)>` autour de chaque détection. Dans :guilabel:`Fit`, choisissez :ref:`Gaussian Fit <fit_page>`.
Sélectionnez le mode :guilabel:`X, Y, SigmaX, SigmaY`, un :guilabel:`σ` initial de **1 pixel** et :guilabel:`θ` à **0°**.

Essayez :guilabel:`Auto Threshold`. Sur le plan central, il propose environ **15,8**. Vous pouvez ramener le seuil à **13** pour
détecter des points plus faibles. Ce réglage ajoute aussi des détections parasites que vous pourrez trier avec le filtre de qualité.
Dans le comparatif, un seuil de **6** retient davantage de signaux faibles. À **26**, seules les particules les plus lumineuses sont détectées.
Vérifiez l'aperçu sur plusieurs plans, puis cliquez sur :guilabel:`Start Processing` avec la localisation seule.

.. figure:: ../../_static/img/examples/spt/preview_controls.svg
   :figclass: centered-caption
   :alt: Onglet Processing avec Preview, Auto Threshold et les réglages gaussiens.
   :align: center
   :width: 40%

   Commandes de localisation dans l'onglet Processing

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/spt/preview_06.png
          :figclass: centered-caption
          :alt: À un seuil de 6, de nombreuses détections sont entourées en vert.
          :width: 100%

          Détections avec un seuil de 6

     - .. figure:: ../../_static/img/examples/spt/preview_26.png
          :figclass: centered-caption
          :alt: À un seuil de 26, moins de détections sont entourées en vert sur le même plan.
          :width: 100%

          Détections avec un seuil de 26


.. dropdown:: Voir le journal du premier essai

   .. code-block:: console

      [09-12-2026 10:14:10] Log opened : C:\Git\palm-tracer\docs\_static\samples\spt_stack_PALM_Tracer\log-20261209_101410.log
      [09-12-2026 10:14:10] Start Processing.
      [09-12-2026 10:14:10] Output folder: C:\Git\palm-tracer\docs\_static\samples\spt_stack_PALM_Tracer
      [09-12-2026 10:14:10] Meta file saved.
      [09-12-2026 10:14:10] Settings saved.
      [09-12-2026 10:14:10] Localization enabled.
      [09-12-2026 10:14:10] 	Saving the localization file (8 539 localization(s) found).
      [09-12-2026 10:14:10] Beads Extraction disabled.
      [09-12-2026 10:14:10] Tracking disabled.
      [09-12-2026 10:14:10] Blinking Reconnection disabled.
      [09-12-2026 10:14:10] Track Analysis disabled.
      [09-12-2026 10:14:10] Gallery generation disabled.
      [09-12-2026 10:14:10] Graphical visualization disabled.
      [09-12-2026 10:14:10] High-resolution visualization disabled.
      [09-12-2026 10:14:10] Processing complete.
      [09-12-2026 10:14:10] Log closed : C:\Git\palm-tracer\docs\_static\samples\spt_stack_PALM_Tracer\log-20261209_101410.log


Lire les calques de l'aperçu
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Utilisez le volet des calques de Napari pour afficher ou masquer les repères pendant que vous parcourez la pile.

- :guilabel:`Raw` affiche le plan brut.
- :guilabel:`Points Present` affiche en vert les détections retenues sur le plan courant. :guilabel:`ROI Present` trace les contours verts de leurs fenêtres d'ajustement.
- :guilabel:`Points Past` affiche les détections retenues du plan précédent en cyan et :guilabel:`Points Future` celles du plan suivant en orange.
- :guilabel:`Points Filtered` affiche en rouge les détections écartées sur le plan courant lorsqu'un filtre est actif.
- :guilabel:`ROI Filter` contient les zones de filtrage que vous dessinez dans Napari.

.. figure:: ../../_static/img/examples/spt/preview.svg
   :figclass: centered-caption
   :alt: Vue d’ensemble avec le volet des calques à gauche, les détections colorées au centre et les commandes de localisation à droite.
   :align: center
   :width: 100%

   Aperçu avec les détections des trois plans

Filtrer les localisations
-------------------------

Dans :guilabel:`Visualization`, ouvrez le :ref:`Graph Viewer <viewer_graph_page>`. Gardez les réglages par défaut
(:guilabel:`Histogram`, :guilabel:`Localization` et :guilabel:`Integrated Intensity`). Le compteur indique **8 539 localisations**.

.. figure:: ../../_static/img/examples/spt/graph_initial.svg
   :figclass: centered-caption
   :alt: Graph Viewer avec les réglages par défaut et l'histogramme de l'intensité intégrée avant filtrage.
   :align: center
   :width: 100%

   Histogramme initial avec les réglages par défaut

Dans :guilabel:`Filters`, activez :guilabel:`XY Quality` avec une plage de **0,70 à 1,00**, puis cliquez sur :guilabel:`Update`.
Un score proche de 1 indique que le modèle reproduit bien la PSF observée. Ce filtre garde **5 818 localisations**, soit environ **68 %**.
Dans :guilabel:`Display`, cochez :guilabel:`Show Gaussian Mixture`.
Le Graph Viewer ajuste deux gaussiennes à la distribution des intensités intégrées. La première a une moyenne de **907,05**
et représente **46 %** du mélange. La seconde a une moyenne de **1 449,63** et représente **54 %** du mélange.

.. figure:: ../../_static/img/examples/spt/graph_filtered.svg
   :figclass: centered-caption
   :alt: Graph Viewer avec le filtre XY Quality actif et deux composantes gaussiennes ajustées à l'histogramme filtré.
   :align: center
   :width: 100%

   Histogramme filtré avec le mélange de deux gaussiennes

Dans l'aperçu, affichez :guilabel:`Points Filtered` pour voir en rouge les détections écartées sur le plan courant.

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/spt/preview_13.png
          :figclass: centered-caption
          :alt: Avant le filtre de qualité.
          :width: 100%

          Avant le filtre de qualité

     - .. figure:: ../../_static/img/examples/spt/preview_13_filtered.png
          :figclass: centered-caption
          :alt: Après le filtre de qualité.
          :width: 100%

          Après le filtre de qualité


Vous pouvez affiner la sélection avec deux autres filtres.

- :guilabel:`Intensity` fixe la plage d'intensité intégrée. La borne basse écarte les signaux faibles. Un signal dont l’intensité approche
  le double de la moyenne d’une population peut provenir de deux particules dont les PSF se superposent. Le centre ajusté peut
  alors tomber entre les deux. Vérifiez les signaux très lumineux dans l’aperçu et gardez la bille fiduciaire pour la correction de dérive.
- :guilabel:`Sigma X` et :guilabel:`Sigma Y` limitent la largeur de la PSF ajustée sur chaque axe. Sans astigmatisme, une PSF
  très allongée peut signaler deux PSF superposées que l’ajustement a traitées comme une seule.

Choisir la zone d'intérêt
-------------------------

Dans :guilabel:`Processing`, activez :guilabel:`Beads Extraction` et réglez :guilabel:`Max Distance` sur **0,50 pixel**.
La bille est censée rester immobile. Son déplacement d’un plan au suivant vient de la dérive, ce qui justifie une distance de recherche
plus courte que pour les particules mobiles. Cliquez sur :guilabel:`Start Processing` pour extraire la bille sur le champ entier.

Ouvrez le :ref:`HR Viewer <viewer_hr_page>`. Choisissez :guilabel:`2D`, :guilabel:`Localization` et :guilabel:`Count`,
puis cliquez sur :guilabel:`Generate` pour repérer la zone la plus dense.

.. figure:: ../../_static/img/examples/spt/hr_localization_overview.svg
   :figclass: centered-caption
   :alt: Fenêtre du HR Viewer avec la liste des calques, la carte de densité et les commandes 2D, Localization, Count et Generate.
   :align: center
   :width: 100%

   Vue d’ensemble du HR Viewer après génération de la carte de densité, avant de tracer la ROI.

Une forme se dessine au centre. Le panneau :guilabel:`Information` indique qu’une bille a été suivie. Les options
:guilabel:`Drift Correction` et :guilabel:`Remove Beads` sont cochées. Décochez-les, puis cliquez sur :guilabel:`Generate`.
Le trait oblique vers le bas à gauche montre le déplacement de la bille au cours de l’acquisition. Affichez le calque
:guilabel:`Beads` pour vérifier que ses points se superposent au trait. C’est cette bille qui sert de référence pour la correction.

.. figure:: ../../_static/img/examples/spt/hr_bead_drift.svg
   :figclass: centered-caption
   :alt: HR Viewer en mode Count avec un zoom sur la forme centrale et les positions de la bille en orange le long du trait oblique.
   :align: center
   :width: 100%

   Positions de la bille fiduciaire sans correction de dérive

Dans Napari, sélectionnez le calque :guilabel:`ROI Filter` et dessinez un rectangle autour de la forme centrale. Incluez la bille
et tout son déplacement pour pouvoir l’extraire à nouveau avec le filtre de ROI actif. Dans :guilabel:`Filtering`, activez :guilabel:`ROI`.
La correction à partir d’une bille située hors de la ROI est prévue.

Le calque :guilabel:`ROI Filter` est synchronisé entre le HR Viewer et la fenêtre principale de PALM Tracer. Si vous dessinez
ou modifiez le rectangle dans l’une des deux fenêtres, l’autre se met à jour automatiquement.

.. note::

   Par défaut, seuls les tableaux non filtrés sont enregistrés. Cochez :guilabel:`Save filtered` pour exporter aussi les tableaux
   filtrés en CSV, par exemple pour réanalyser la sélection dans un autre outil.

.. figure:: ../../_static/img/examples/spt/roi_hr.svg
   :figclass: centered-caption
   :alt: Rectangle de filtrage entourant les détections centrales et le déplacement de la bille.
   :align: center
   :width: 100%

   ROI dessinée dans le HR Viewer sur la carte des localisations filtrées

.. figure:: ../../_static/img/examples/spt/roi_lr.svg
   :figclass: centered-caption
   :alt: Même rectangle de filtrage affiché dans la fenêtre principale de PALM Tracer.
   :align: center
   :width: 100%

   Même ROI dans la fenêtre principale de PALM Tracer

Suivre les particules et reconnecter les trajectoires
------------------------------------------------------

Gardez les filtres de localisation et de ROI actifs. Dans :guilabel:`Processing`, conservez les réglages de :guilabel:`Beads Extraction`
et activez les deux étapes suivantes.

- :guilabel:`Tracking`. Réglez :guilabel:`Max Distance` sur **2,25 pixels** entre deux plans.
- :guilabel:`Blinking Reconnection`. Choisissez :guilabel:`Diffuse` et réglez :guilabel:`Max Duration (plane)` sur **2**.
  Les deux champs :guilabel:`Max Distance` sont synchronisés. La reconnexion reprend automatiquement la distance du suivi.

.. figure:: ../../_static/img/examples/spt/tracking_settings.svg
   :figclass: centered-caption
   :alt: Réglages d'extraction de bille, de suivi et de reconnexion.
   :align: center
   :width: 40%

   Réglages avant de relancer le traitement

Cliquez sur :guilabel:`Start Processing`. Avec la ROI illustrée, **5 200 localisations** sont conservées et PALM Tracer suit
**une bille sur les 232 plans**.
Dans :guilabel:`Information`, le nombre de trajectoires passe de **1 321** à **1 224**. La reconnexion relie des segments séparés
par une brève disparition du signal.
Survolez une valeur pour voir la proportion d’éléments écartés par les filtres.
:guilabel:`Open results folder` ouvre le dossier des CSV, du journal et des paramètres.

.. figure:: ../../_static/img/examples/spt/info.svg
   :figclass: centered-caption
   :alt: Compteurs des localisations, de la bille et des trajectoires après le traitement.
   :align: center
   :width: 40%

   Compteurs du traitement avec la ROI

Comparer la dérive et filtrer les trajectoires
-----------------------------------------------

Dans le :ref:`HR Viewer <viewer_hr_page>`, choisissez :guilabel:`2D`, :guilabel:`Tracks` et :guilabel:`Track ID`. Réglez
:guilabel:`Upscaling ratio` sur **8** et choisissez :guilabel:`Max` dans :guilabel:`Intensity mode`.
Décochez :guilabel:`Auto Crop` pour garder le même cadrage. Gardez :guilabel:`Remove Beads` coché et masquez le calque
:guilabel:`Beads`. Cliquez sur :guilabel:`Generate` avec et sans :guilabel:`Drift Correction`. Faites glisser la poignée pour
comparer les deux rendus. Après correction, les arcs des troncs se raccordent mieux à leurs bords.

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/spt/tracks_without_drift.png
          :figclass: centered-caption
          :alt: Trajectoires colorées par identifiant avant correction de dérive.
          :width: 100%

          Sans correction de dérive

     - .. figure:: ../../_static/img/examples/spt/tracks_with_drift.png
          :figclass: centered-caption
          :alt: Mêmes trajectoires après correction de dérive.
          :width: 100%

          Avec correction de dérive

Gardez :guilabel:`Drift Correction` active. Dans :guilabel:`Filters`, cochez :guilabel:`Length` et fixez la borne minimale à **6**.
Cliquez sur la flèche à droite pour placer la borne supérieure au nombre de plans de la pile, puis cliquez sur :guilabel:`Update`.
Le filtre mesure la longueur de chaque trajectoire en nombre de plans, du premier au dernier inclus. Comparez les rendus avant et après filtrage.

.. figure:: ../../_static/img/examples/spt/hr_controls.svg
   :figclass: centered-caption
   :alt: HR Viewer réglé sur Track ID, Max et un agrandissement de 8, avec correction de dérive et filtre Length de 6 à 232 plans.
   :align: center
   :width: 40%

   Filtre de longueur avec la correction de dérive active

.. list-table::
   :align: center
   :width: 80%
   :widths: 50 50
   :class: image-grid image-comparison

   * - .. figure:: ../../_static/img/examples/spt/tracks_with_drift.png
          :figclass: centered-caption
          :alt: Trajectoires corrigées, y compris les suivis courts dispersés dans le champ.
          :width: 100%

          Avant le filtre de longueur

     - .. figure:: ../../_static/img/examples/spt/tracks_filtered.png
          :figclass: centered-caption
          :alt: Trajectoires corrigées après suppression des suivis courts, laissant apparaître les palmiers.
          :width: 100%

          Après le filtre de longueur

Repérer deux populations de trajectoires
----------------------------------------

Dans le :ref:`Graph Viewer <viewer_graph_page>`, choisissez :guilabel:`Histogram`, :guilabel:`Tracks` et :guilabel:`Length`.
Décochez :guilabel:`Apply Limits` pour voir toute la distribution.
Deux groupes se détachent, l’un entre **38 et 47 plans**, l’autre entre **88 et 100 plans**. Le point isolé à **232 plans** correspond
à la bille repérée dans le HR Viewer. Il confirme qu’elle a été suivie du premier au dernier plan.
L’histogramme mesure la durée du premier au dernier plan inclus, même si le signal s’interrompt.

.. figure:: ../../_static/img/examples/spt/graph_track_length.svg
   :figclass: centered-caption
   :alt: Histogramme des durées avec deux groupes autour de 40 et de 95 plans et une bille isolée à 232 plans.
   :align: center
   :width: 100%

   Deux groupes de durées et, à droite, la bille fiduciaire suivie sur les 232 plans.

Pour situer les deux populations, retournez dans le HR Viewer. Choisissez :guilabel:`Track Duration`, puis cliquez sur
:guilabel:`Generate`. Les trajectoires courtes dessinent les troncs. Les plus longues suivent les feuilles.

.. figure:: ../../_static/img/examples/spt/tracks_duration.png
   :figclass: centered-caption
   :alt: Deux palmiers avec les trajectoires des troncs en vert et celles des feuilles en orange.
   :align: center
   :width: 80%

   Trajectoires colorées par durée, en vert sur les troncs et en orange sur les feuilles

Version scriptée
----------------

:download:`Télécharger le script Python <../../_static/scripts/spt_example.py>`. Placez le script et le TIFF dans le même dossier.
Ouvrez un terminal dans ce dossier et lancez la commande ci-dessous. Le script applique une ROI prédéfinie et enregistre les deux
rendus et les CSV dans le dossier de résultats PALM Tracer.

.. code-block:: console

   python spt_example.py spt_stack.tif

.. dropdown:: Voir le code Python
   :icon: code

   .. literalinclude:: ../../_static/scripts/spt_example.py
      :language: python
      :linenos:
      :tab-width: 4
