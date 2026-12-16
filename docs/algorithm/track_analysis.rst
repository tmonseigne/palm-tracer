Analyse des trajectoires
========================

Le déplacement quadratique moyen (MSD) indique comment la distance entre deux positions évolue avec le temps qui les sépare.
PALM-Tracer ajuste des courbes au MSD pour résumer le mouvement sur une trajectoire et mesure la diffusion et la vitesse nette sur des fenêtres successives.

Positions, plans et unités
--------------------------

Les distances sont calculées en µm à partir des positions des particules. La taille du pixel convertit :math:`X` et :math:`Y` des pixels en µm.
En 3D, on utilise aussi :math:`Z`, déjà en µm. Dans les formules, :math:`\mathbf r_i` désigne la position de la détection :math:`i`.

Un *lag* :math:`k` est un écart de :math:`k` plans. Pour obtenir sa durée :math:`t_k` en secondes, on multiplie
:math:`k` par :math:`\Delta t`, le temps entre deux plans consécutifs (réglage :guilabel:`Time Step (s/plane)`).
Avec :math:`\Delta t=0{,}05` s, un lag de 4 plans correspond à 0,20 s, même si des détections manquent entre les deux plans.

Déplacement quadratique moyen (MSD)
-----------------------------------

Pour calculer :math:`\mathrm{MSD}_k`, le MSD au lag :math:`k`, on rassemble toutes les paires de détections séparées par
:math:`k` plans. On calcule la distance au carré pour chaque paire, puis on fait la moyenne.

.. math::

   \mathrm{MSD}_k =
   \frac{1}{N_k}\sum_{\text{paires }(i,j)\text{ au lag }k}
   \lVert\mathbf r_j-\mathbf r_i\rVert^2

:math:`N_k` est le nombre de paires disponibles à ce lag. Par exemple, avec des détections aux plans 10, 11 et 14, les paires
donnent des MSD aux lags 1, 3 et 4. Le lag 2 est sans valeur. Le plus grand lag :math:`K` est la différence entre le dernier
et le premier plan de la trajectoire.

Un même MSD permet de lire quatre grandeurs. Le sigle RMS désigne la racine d'une moyenne de carrés.

.. list-table::
   :header-rows: 1

   * - Grandeur au lag :math:`k`
     - Calcul
     - Unité
   * - MSD
     - :math:`\mathrm{MSD}_k`
     - µm²
   * - Déplacement RMS
     - :math:`\sqrt{\mathrm{MSD}_k}`
     - µm
   * - Vitesse quadratique moyenne
     - :math:`\mathrm{MSD}_k/t_k^2`
     - µm²/s²
   * - Vitesse RMS
     - :math:`\sqrt{\mathrm{MSD}_k}/t_k`
     - µm/s

.. figure:: ../_static/img/track_analysis/MSDViews.svg
   :alt: Quatre vues d'un même MSD de diffusion libre. Le MSD et le déplacement RMS augmentent, les deux mesures de vitesse diminuent.

   Quatre vues du même exemple de diffusion libre, en 2D, avec :math:`D=0{,}10` µm²/s et :math:`\Delta t=0{,}05` s.
   Entre 3 et 12 plans, le délai est multiplié par quatre (de 0,15 à 0,60 s), tandis que le déplacement RMS double
   (d'environ 0,24 à 0,49 µm). Comme la vitesse RMS est le déplacement RMS divisé par le délai, elle est divisée par deux
   (d'environ 1,6 à 0,82 µm/s).

La moyenne des distances se calcule directement sur les distances de chaque paire. Par exemple, avec des distances de 1 et 3 µm,
la moyenne vaut 2 µm et le déplacement RMS vaut :math:`\sqrt{(1^2+3^2)/2}\approx 2{,}24` µm.
On peut aussi calculer une diffusion apparente à partir d'un seul lag en divisant le MSD par :math:`2d\,t_k`,
où :math:`d` est le nombre de dimensions (2 ou 3). Instant D utilise la pente du MSD sur plusieurs lags.

Ajustement du MSD sur une trajectoire
-------------------------------------

Un ajustement cherche la courbe :math:`f(k)` qui se rapproche le plus des valeurs de MSD. Pour chaque lag utilisé, on calcule la différence
entre le MSD et la courbe. On choisit les paramètres qui minimisent la somme de ces différences au carré.

.. math::

   \sum_{k\in S}\bigl[\mathrm{MSD}_k-f(k)\bigr]^2

:math:`S` est la liste des lags effectivement utilisés. Le **linéaire initial** prend les premiers lags, de 1 à :guilabel:`Fit Length`,
et exige une valeur de MSD à chacun. Les **ajustements globaux** partent de tous les lags et retirent les plus grands selon
:guilabel:`Last to Exclude`. Par exemple, une trajectoire qui s'étend sur 20 plans a un lag maximal de 19.
Avec :guilabel:`Last to Exclude` à 4, les fits globaux utilisent les lags 1 à 15, en sautant ceux sans valeur.
Le fichier MSD conserve tous les lags.

Linéaire initial et linéaire global
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

En diffusion libre, la direction du mouvement change au hasard. En moyenne, doubler le délai entre deux observations double le MSD.
Une particule qui diffuse davantage donne un MSD qui augmente plus vite. Le modèle linéaire représente cette augmentation par une droite.

.. math::

   f_\ell(k)=ak+b,\qquad D=\frac{a}{2d\,\Delta t}

La pente :math:`a` indique de combien le MSD augmente quand on ajoute un plan au délai. On la convertit en coefficient de diffusion
:math:`D`, en µm²/s, en divisant par :math:`2d\,\Delta t`, soit :math:`4\Delta t` en 2D et :math:`6\Delta t` en 3D.
Le linéaire initial estime :math:`D` à partir des petits lags. Le linéaire global l'estime sur la plage choisie pour les fits globaux.

:math:`b` est la hauteur de la droite si on la prolonge jusqu'au lag zéro. C'est un décalage vertical en µm².
Une particule immobile peut sembler bouger : si ses positions sont mesurées avec une petite erreur aléatoire, deux images donnent
des positions légèrement différentes. Quand ces erreurs sont indépendantes d'une image à l'autre et de même amplitude sur chaque axe,
elles rehaussent le MSD de :math:`2d\sigma^2`, où :math:`\sigma` est l'écart-type de l'erreur de localisation par axe, en µm.
Par exemple, une incertitude de 50 nm par axe en 2D ajoute :math:`4(0{,}05)^2=0{,}010` µm² au MSD.
Ce modèle suppose que le flou pendant l'exposition est négligeable [Michalet2010]_.

.. figure:: ../_static/img/track_analysis/LinearMSD.svg
   :alt: Une pente plus forte indique un coefficient de diffusion plus grand. Une translation verticale représente l'effet d'une erreur de localisation.

   À gauche, deux coefficients de diffusion donnent des pentes différentes. À droite, la même diffusion est représentée avec
   et sans erreur de localisation. Dans cet exemple idéal, le décalage change et la pente reste la même.

Puissance
~~~~~~~~~

Le modèle puissance permet à la courbe d'être plus ou moins incurvée.

.. math::

   f_{\mathrm p}(k)=c\,k^\alpha+b

:math:`c` règle l'amplitude de la croissance, :math:`b` le décalage vertical et :math:`\alpha` la forme de la courbe.

* :math:`0<\alpha<1`. Le MSD augmente de moins en moins vite. Cette forme peut apparaître quand le mouvement est gêné ou contraint.
* :math:`\alpha=1`. Le MSD augmente en ligne droite, comme dans le modèle de diffusion libre.
* :math:`\alpha>1`. Le MSD augmente de plus en plus vite. Un déplacement rectiligne à vitesse constante donne :math:`\alpha=2`.

.. figure:: ../_static/img/track_analysis/PowerMSD.svg
   :alt: Trois courbes de MSD de type puissance avec l'exposant alpha égal à 0,5, 1 et 2.

   Trois valeurs de :math:`\alpha`, avec le même MSD à 4 plans. La courbure se lit avant et après ce point commun.
   L'exposant décrit la forme sur les lags ajustés. Plusieurs types de mouvement peuvent donner des courbes similaires sur cette plage.

Exponentiel de confinement
~~~~~~~~~~~~~~~~~~~~~~~~~~

Une particule confinée peut s'éloigner sur de courts délais. À plus long délai, la taille du domaine limite la séparation entre deux positions.
Le modèle exponentiel décrit un MSD qui se stabilise vers un plateau.

.. math::

   f_{\mathrm e}(k)=A+(B-A)\exp(-k/\tau_k),\qquad R=\sqrt{A-B}

:math:`A` est le plateau et :math:`B` la valeur extrapolée au lag zéro, en µm². Au lag :math:`\tau_k`,
la courbe a parcouru environ 63 % de la hauteur entre :math:`B` et :math:`A`.
Le fichier de résultats donne ce temps caractéristique en secondes sous :math:`\tau`.

Le rayon :math:`R`, en µm, est estimé en 2D pour un confinement dans un disque uniformément exploré.
Dans ce modèle, la hauteur du plateau au-dessus de :math:`B` vaut le carré du rayon.
Quand les points observés montrent surtout le début de la montée, le plateau et le rayon sont difficiles à estimer.

.. figure:: ../_static/img/track_analysis/TrackAnalysisFits.svg
   :alt: Quatre exemples de MSD ajustés. Les points pleins sont utilisés dans l'ajustement et les points creux sont hors de sa plage.

   Exemples synthétiques des quatre ajustements sur des trajectoires couvrant 20 plans, avec :guilabel:`Fit Length` à 4
   et :guilabel:`Last to Exclude` à 4.

Qualité de l'ajustement
~~~~~~~~~~~~~~~~~~~~~~~

Pour chaque lag :math:`k` utilisé, :math:`\mathrm{MSD}_k` est la valeur mesurée et :math:`F_k=f(k)` est la valeur de la courbe ajustée au même lag.
Par exemple, au lag 4, on compare :math:`\mathrm{MSD}_4` à :math:`F_4`. La colonne ``Quality`` donne le carré
de la corrélation de Pearson entre les mesures et la courbe.

.. math::

   Q=\frac{\bigl[\sum_{k\in S}(\mathrm{MSD}_k-\overline{\mathrm{MSD}})(F_k-\bar F)\bigr]^2}
           {\sum_{k\in S}(\mathrm{MSD}_k-\overline{\mathrm{MSD}})^2\ \sum_{k\in S}(F_k-\bar F)^2}

:math:`\overline{\mathrm{MSD}}` et :math:`\bar F` sont les moyennes des deux séries. Le score va de 0 à 1 et vaut 0 si l'une des séries est constante.
Plus il est proche de 1, plus les deux séries suivent une évolution similaire, à la hausse ou à la baisse.

.. note::

   Deux points distincts en abscisse et en hauteur peuvent donner un score de 1 pour une droite.
   Pour juger de la diffusion ou du confinement, regarder aussi la courbe et le nombre de lags disponibles.

.. _track-analysis-instant:

Diffusion et vitesse nette instantanées
---------------------------------------

Avec :math:`L` égal à :guilabel:`Fit Length`, chaque fenêtre va du plan de départ :math:`p` au plan :math:`p+L`, bornes incluses.
Elle dure :math:`T=L\Delta t`, puis la suivante commence un plan plus tard. Il faut une détection au plan de départ pour les deux mesures.

* **Diffusion instantanée (Instant D, en µm²/s)**. On calcule le MSD avec les détections de la fenêtre, on ajuste une droite
  et on prend le coefficient de diffusion :math:`D` donné par sa pente.
* **Vitesse nette instantanée (Instant V, en µm/s)**. On divise la distance entre les positions au début et à la fin de la fenêtre
  par sa durée. Un retour à la position de départ donne une vitesse nette nulle.

  .. math::

     V_p=\frac{\lVert\mathbf r(p+L)-\mathbf r(p)\rVert}{T}

Par exemple, en 2D avec :guilabel:`Fit Length` à 4 et un plan toutes les 0,05 s, la fenêtre dure 0,20 s.
Une distance nette de 0,12 µm donne :math:`V_p=0{,}60` µm/s. Dans la même fenêtre, une pente du MSD de 0,008 µm² par plan
donne :math:`D=0{,}008/(4\times0{,}05)=0{,}040` µm²/s.

Si une détection manque au départ ou à l'arrivée, la vitesse de cette fenêtre est indisponible. Par exemple, dans la fenêtre 10–14,
des détections aux plans 10, 11 et 13 suffisent pour ajuster le MSD local. La vitesse reste indisponible puisque la position au plan 14 manque.

Comparer des populations
~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: ../_static/img/track_analysis/TrackAnalysisInstant.svg
   :alt: Histogrammes d'Instant V et d'Instant D et nuage apparié sur des fenêtres de trajectoires simulées.

   Trois groupes simulés en 2D. Chaque point du nuage donne les deux mesures d'une même fenêtre. L'axe d'Instant D est logarithmique.

Les groupes bleu et orange ont le même coefficient de diffusion dans la simulation. Le groupe orange se déplace aussi dans une
direction fixe. Ce mouvement augmente à la fois Instant V et Instant D. Dans le nuage, le groupe orange recouvre en partie
le groupe vert, qui diffuse plus vite. Les deux mesures renseignent donc sur la mobilité plutôt que sur la cause du mouvement.

Pour comparer deux conditions, utiliser la même dimension, le même pas de temps et la même durée de fenêtre.
Prendre une médiane par trajectoire donne le même poids à chaque particule.

.. _track-analysis-python:

Lecture des fichiers de résultats
---------------------------------

Chaque tableau contient une ligne par trajectoire, identifiée par la colonne ``Track``. Dans le tableau MSD,
``Lag n (µm²)`` correspond au lag :math:`n`. Dans les tableaux instantanés, ``Window n (µm²/s)`` et ``Window n (µm/s)``
désignent la même fenêtre, dans les unités d'Instant D et d'Instant V.

Le tableau des ajustements commence par ``Track``, ``Length`` (nombre de plans du premier au dernier inclus, trous compris)
et ``Total Intensity`` (somme des intensités intégrées des détections).

.. list-table::
   :header-rows: 1

   * - Bloc
     - Colonnes
   * - Initial
     - ``Init D (µm²/s)``, ``Init B (µm²)``, ``Init Quality``
   * - Linéaire global
     - ``Lin D (µm²/s)``, ``Lin B (µm²)``, ``Lin Quality``
   * - Puissance
     - ``Pow α``, ``Pow K (µm²/plan^α)``, ``Pow V (µm/s)``, ``Pow Quality``
   * - Exponentiel
     - ``Exp A (µm²)``, ``Exp τ (s)``, ``Exp B (µm²)``, ``Exp Radius (µm)``, ``Exp Quality``

``Pow K`` contient le coefficient :math:`c` du modèle puissance.
``Pow V`` applique le même calcul qu'Instant V à la trajectoire entière. On divise la distance entre la première
et la dernière détection par le temps écoulé entre les deux.

Résultats indisponibles et plancher de diffusion
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **MSD.** Un lag sans paire vaut ``-1``.
* **Instant D.** Une fenêtre sans détection de départ ou avec moins de deux lags de MSD disponibles vaut ``-1``.
* **Instant V.** Une fenêtre sans détection à l'une de ses deux bornes vaut ``-1``.
* **Ajustements.** Chaque bloc en échec reçoit ``-1``, indépendamment des autres blocs. Il faut au moins deux valeurs de MSD pour
  les ajustements linéaires. Le modèle puissance exige des MSD strictement positifs aux lags 1 et 2.
  L'exponentiel demande au moins trois lags valides, une série qui varie et un temps caractéristique dans la plage ajustée.
  Un fit exponentiel peut être disponible avec un rayon à ``-1`` en 3D ou si :math:`A\leq B`.

Pour Instant D et les deux fits linéaires, les coefficients estimés en dessous de :math:`10^{-5}` µm²/s sont ramenés à cette valeur.
Un pic à ce plancher peut donc rassembler des pentes faibles, nulles ou négatives.
Pour les statistiques de diffusion, retirer les valeurs manquantes et compter séparément les valeurs au plancher.

.. [Michalet2010] X. Michalet, *Mean square displacement analysis of single-particle trajectories with localization error: Brownian motion
   in an isotropic medium*, Phys. Rev. E **82**, 041914 (2010). https://doi.org/10.1103/PhysRevE.82.041914
