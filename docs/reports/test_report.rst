Test Report
===========

Environnement
-------------

.. list-table::

   * - Python
     - 3.14.11
   * - Platform
     - Windows-11-10.0.26300-SP0
   * - JAVA_HOME
     - C:\Program Files\OpenJDK\jdk-27.0.1.1
   * - System
     - Windows
   * - CPU
     - 13th Gen Intel(R) Core(TM) i9-13950HX (2.20 GHz - 24 Cores (32 Logical))
   * - RAM
     - 63.69 GB
   * - GPU
     - NVIDIA GeForce RTX 4090 Laptop GPU (Memory: 16376 MB)

Summary
-------

1588 tests collected, 1588 passed ✅, 0 failed ❌, 0 skipped ⏭️ in 0:01:30s on 16/12/2026 at 14:43:36

Monitoring
----------

.. raw:: html

   <div style="position: relative; width: 100%; height: 620px; max-width: 100%; margin: 0 0 1em 0; padding:0;">
     <iframe src="monitoring.html"
             style="position: absolute; margin: 0; padding:0; width: 100%; height: 100%; border: none;">
     </iframe>
   </div>

Test Cases
----------

.. raw:: html

   <div class="test-page">

Palmtracer
^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Reset Result</td><td>✅</td><td>45ms</td></tr>
   <tr><td>Clean Ui</td><td>✅</td><td>13ms</td></tr>
   <tr><td>Getter Path</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Getter Stack</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Getter Suffix</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Save Setting Group Missing File — 2 cas</button></td><td>✅ 2/2</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[hr]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[filters]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Getter Localization</td><td>✅</td><td>122ms</td></tr>
   <tr><td>Getter Beads</td><td>✅</td><td>19ms</td></tr>
   <tr><td>Getter Tracks</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Getter Track Analysis</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Missing Dll — 2 cas</button></td><td>✅ 2/2</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[load-results]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[run-pipeline]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Load Nothing</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Load</td><td>✅</td><td>207ms</td></tr>
   <tr><td>Load Stack Error</td><td>✅</td><td>54ms</td></tr>
   <tr><td>Process Publishes After Entire Batch</td><td>✅</td><td>11ms</td></tr>
   <tr><td>Process Failure Releases Notifications</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Process No Input</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Process Stops On Incompatible Stacks</td><td>✅</td><td>14ms</td></tr>
   <tr><td>Process Nothing</td><td>✅</td><td>517ms</td></tr>
   <tr><td>Process Multiple Stack</td><td>✅</td><td>71ms</td></tr>
   <tr><td>Process All</td><td>✅</td><td>180ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Process Step Recomputes After Reuse Error — 2 cas</button></td><td>✅ 2/2</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[unreadable-csv]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[rename-denied]</td><td>✅</td><td>30ms</td></tr>
   <tr><td>Process Localization</td><td>✅</td><td>36ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Process Localization Z — 2 cas</button></td><td>✅ 2/2</td><td>197ms</td></tr>
   <tr class="test-variant"><td>[specific-model]</td><td>✅</td><td>88ms</td></tr>
   <tr class="test-variant"><td>[default-model]</td><td>✅</td><td>108ms</td></tr>
   <tr><td>Process Localization Spline Bad</td><td>✅</td><td>21ms</td></tr>
   <tr><td>Process Localization Spline</td><td>✅</td><td>58ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Astigmatism Model — 5 cas</button></td><td>✅ 5/5</td><td>65ms</td></tr>
   <tr class="test-variant"><td>[explicit-path]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[output-folder]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[parent-folder]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[user-folder]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[missing-model]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Astigmatism Model Invalid User Backup — 2 cas</button></td><td>✅ 2/2</td><td>51ms</td></tr>
   <tr class="test-variant"><td>[invalid-shape]</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-variant"><td>[unreadable-csv]</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Astigmatism Model Default Only — 4 cas</button></td><td>✅ 4/4</td><td>56ms</td></tr>
   <tr class="test-variant"><td>[valid-default]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[missing-default]</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[invalid-default]</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[unreadable-default]</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Process Beads Extraction No Beads</td><td>✅</td><td>55ms</td></tr>
   <tr><td>Process Plane Discontinuous</td><td>✅</td><td>6ms</td></tr>
   <tr><td>Process Beads Extraction</td><td>✅</td><td>71ms</td></tr>
   <tr><td>Process Tracking</td><td>✅</td><td>68ms</td></tr>
   <tr><td>Process Tracking Blinking</td><td>✅</td><td>67ms</td></tr>
   <tr><td>Process Track Analysis</td><td>✅</td><td>146ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis Physical Units — 2 cas</button></td><td>✅ 2/2</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[lateral]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[with-axial-motion]</td><td>✅</td><td>9ms</td></tr>
   <tr><td>Disable Filters Clears Filtered Results</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Change Active Filters Keeps Filtered Results</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Reset Filtered</td><td>✅</td><td>6ms</td></tr>
   <tr><td>Reset Filtered Saves Only Filters</td><td>✅</td><td>41ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Filtered Publishes Once — 2 cas</button></td><td>✅ 2/2</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[latest-results]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[original-results]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Update Filtered</td><td>✅</td><td>66ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Button Does Not Accumulate Filters — 3 cas</button></td><td>✅ 3/3</td><td>141ms</td></tr>
   <tr class="test-variant"><td>[localizations-plane]</td><td>✅</td><td>89ms</td></tr>
   <tr class="test-variant"><td>[tracks-plane]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[tracks-id]</td><td>✅</td><td>29ms</td></tr>
   <tr><td>Update Filtered Saves Only Filters</td><td>✅</td><td>34ms</td></tr>
   <tr><td>Save Filtered</td><td>✅</td><td>16ms</td></tr>
   <tr><td>Connect Filters Button</td><td>✅</td><td>121ms</td></tr>
   <tr><td>Filter Localization</td><td>✅</td><td>133ms</td></tr>
   <tr><td>Filter Track Analysis</td><td>✅</td><td>291ms</td></tr>
   <tr><td>Filter Track Analysis Skips Csv Without Columns</td><td>✅</td><td>23ms</td></tr>
   <tr><td>Process Gallery</td><td>✅</td><td>66ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Graph — 86 cas</button></td><td>✅ 86/86</td><td>3.52s</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Integrated Intensity]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Sigma X]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Sigma Y]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Circularity]</td><td>✅</td><td>47ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Theta]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-X]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Y]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Z]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Surface]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-XY Quality]</td><td>✅</td><td>70ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Z Quality]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[histogram-localizations-Count per Plane]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Length]</td><td>✅</td><td>55ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Length On]</td><td>✅</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Length Off]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-MSD]</td><td>✅</td><td>58ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Instant D]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Instant V]</td><td>✅</td><td>37ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Total Intensity]</td><td>✅</td><td>63ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Init D (\xb5m\xb2/s)]</td><td>✅</td><td>41ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Init B (\xb5m\xb2)]</td><td>✅</td><td>41ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Init Quality]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Lin D (\xb5m\xb2/s)]</td><td>✅</td><td>46ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Lin B (\xb5m\xb2)]</td><td>✅</td><td>49ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Lin Quality]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Pow \u03b1]</td><td>✅</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Pow K (\xb5m\xb2/plan^\u03b1)]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Pow V (\xb5m/s)]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Pow Quality]</td><td>✅</td><td>57ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Exp A (\xb5m\xb2)]</td><td>✅</td><td>41ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Exp \u03c4 (s)]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Exp B (\xb5m\xb2)]</td><td>✅</td><td>45ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Exp Radius (\xb5m)]</td><td>✅</td><td>50ms</td></tr>
   <tr class="test-variant"><td>[histogram-tracks-Exp Quality]</td><td>✅</td><td>41ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Integrated Intensity]</td><td>✅</td><td>81ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Sigma X]</td><td>✅</td><td>47ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Sigma Y]</td><td>✅</td><td>47ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Circularity]</td><td>✅</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Theta]</td><td>✅</td><td>57ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-X]</td><td>✅</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Y]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Z]</td><td>✅</td><td>50ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Surface]</td><td>✅</td><td>44ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-XY Quality]</td><td>✅</td><td>52ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Z Quality]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[scatter-localizations-Count per Plane]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Integrated Intensity]</td><td>✅</td><td>58ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Integrated Intensity Mean]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-MSD]</td><td>✅</td><td>45ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-MSD Mean]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Instant D]</td><td>✅</td><td>50ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Instant D Mean]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Instant V]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Instant V Mean]</td><td>✅</td><td>51ms</td></tr>
   <tr class="test-variant"><td>[scatter-tracks-Track Count]</td><td>✅</td><td>43ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Integrated Intensity]</td><td>✅</td><td>55ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Sigma X]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Sigma Y]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Circularity]</td><td>✅</td><td>44ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Theta]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-X]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Y]</td><td>✅</td><td>60ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Z]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Surface]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-XY Quality]</td><td>✅</td><td>48ms</td></tr>
   <tr class="test-variant"><td>[dual-localizations-Z Quality]</td><td>✅</td><td>53ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Length]</td><td>✅</td><td>42ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Length On]</td><td>✅</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Length Off]</td><td>✅</td><td>74ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Instant D]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Total Intensity]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Init D (\xb5m\xb2/s)]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Init B (\xb5m\xb2)]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Init Quality]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Lin D (\xb5m\xb2/s)]</td><td>✅</td><td>45ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Lin B (\xb5m\xb2)]</td><td>✅</td><td>34ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Lin Quality]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Pow \u03b1]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Pow K (\xb5m\xb2/plan^\u03b1)]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Pow V (\xb5m/s)]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Pow Quality]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Exp A (\xb5m\xb2)]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Exp \u03c4 (s)]</td><td>✅</td><td>35ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Exp B (\xb5m\xb2)]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Exp Radius (\xb5m)]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[dual-tracks-Exp Quality]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Log Data — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[linear]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[logarithmic]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Graph Data Dual Localizations — 2 cas</button></td><td>✅ 2/2</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[paired-values]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[missing-source]</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Graph Data Dual Tracks — 3 cas</button></td><td>✅ 3/3</td><td>47ms</td></tr>
   <tr class="test-variant"><td>[total-duration]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[present-duration]</td><td>✅</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[absent-duration]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Graph Data Dual Tracks Empty — 2 cas</button></td><td>✅ 2/2</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[incompatible-dimensions]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[no-common-track]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Graph Data From Src — 5 cas</button></td><td>✅ 5/5</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[localizations-histogram]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[localizations-scatter]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[tracks-histogram]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[tracks-scatter]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[tracks-dual]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Localization Graph Data — 6 cas</button></td><td>✅ 6/6</td><td>31ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[linear-scatter]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[linear-dual]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-scatter]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Localization Graph Data Count — 2 cas</button></td><td>✅ 2/2</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[histogram]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[scatter]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Localization Graph Data Empty — 2 cas</button></td><td>✅ 2/2</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[histogram]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[scatter]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Get Localization Graph Data Missing Column</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Scatter Data — 8 cas</button></td><td>✅ 8/8</td><td>46ms</td></tr>
   <tr class="test-variant"><td>[linear-per-track-msd]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[linear-per-track-instant-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[linear-mean-msd]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[linear-mean-instant-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-per-track-msd]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-per-track-instant-diffusion]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-mean-msd]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-mean-instant-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Scatter Data Metadata — 6 cas</button></td><td>✅ 6/6</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[linear-intensity]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[linear-mean-intensity]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[linear-count]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-intensity]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-mean-intensity]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-count]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Scatter Data Empty — 4 cas</button></td><td>✅ 4/4</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[msd]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[mean-diffusion]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[intensity]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[count]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Scatter Data Missing Columns — 6 cas</button></td><td>✅ 6/6</td><td>44ms</td></tr>
   <tr class="test-variant"><td>[missing-lag]</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[old-msd-header]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[unitless-diffusion-header]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[missing-track-id]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[missing-intensity]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[missing-plane]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Scatter Data Unknown Source — 2 cas</button></td><td>✅ 2/2</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[unknown-source]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[unsupported-mean]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Graph Data — 3 cas</button></td><td>✅ 3/3</td><td>35ms</td></tr>
   <tr class="test-variant"><td>[msd-step-5]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[instant-diffusion]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[fit-error]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Graph Data Empty — 3 cas</button></td><td>✅ 3/3</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[msd]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[diffusion]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[fit]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Graph Data Missing Column — 2 cas</button></td><td>✅ 2/2</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[missing-msd-step]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[missing-fit-column]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Graph Data Options — 24 cas</button></td><td>✅ 24/24</td><td>134ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram-instant-diffusion]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram-diffusion-slope]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram-msd]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram-length]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[linear-histogram-fit-error]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[linear-dual-instant-diffusion]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[linear-dual-diffusion]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[linear-dual-diffusion-slope]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[linear-dual-msd]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[linear-dual-length]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[linear-dual-fit-error]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram-instant-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram-diffusion-slope]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram-msd]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram-length]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-histogram-fit-error]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual-instant-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual-diffusion]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual-diffusion-slope]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual-msd]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual-length]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-dual-fit-error]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Length Data — 4 cas</button></td><td>✅ 4/4</td><td>51ms</td></tr>
   <tr class="test-variant"><td>[total-duration-with-track-ids]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[total-duration]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[present-segments]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[absent-segments]</td><td>✅</td><td>13ms</td></tr>
   <tr><td>Get Track Length Data Empty</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Get Track Length Data Unknown Source</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Length Data Without Absence — 2 cas</button></td><td>✅ 2/2</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[durations]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[track-duration-pairs]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Intensity Data — 4 cas</button></td><td>✅ 4/4</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[linear-per-track]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[linear-mean]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-per-track]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[logarithmic-mean]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Track Count Data — 2 cas</button></td><td>✅ 2/2</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[linear]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[logarithmic]</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Process Visualization Graph</td><td>✅</td><td>107ms</td></tr>
   <tr><td>Hr</td><td>✅</td><td>53ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Filtered Plot Data — 8 cas</button></td><td>✅ 8/8</td><td>99ms</td></tr>
   <tr class="test-variant"><td>[excluded-points-raw-2d]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[excluded-points-raw-z-stack]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[excluded-points-corrected-2d]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[excluded-points-corrected-z-stack]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[all-kept-raw-2d]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[all-kept-raw-z-stack]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[all-kept-corrected-2d]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[all-kept-corrected-z-stack]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Filtered Points Exclude Planes — 24 cas</button></td><td>✅ 24/24</td><td>289ms</td></tr>
   <tr class="test-variant"><td>[plane-and-intensity-raw-2d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-and-intensity-raw-z-stack]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[plane-and-intensity-raw-rotation-3d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-and-intensity-corrected-2d]</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[plane-and-intensity-corrected-z-stack]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-and-intensity-corrected-rotation-3d]</td><td>✅</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[plane-only-raw-2d]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[plane-only-raw-z-stack]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-only-raw-rotation-3d]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[plane-only-corrected-2d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-only-corrected-z-stack]</td><td>✅</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[plane-only-corrected-rotation-3d]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled-raw-2d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled-raw-z-stack]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled-raw-rotation-3d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled-corrected-2d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled-corrected-z-stack]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled-corrected-rotation-3d]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[filters-inactive-raw-2d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[filters-inactive-raw-z-stack]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[filters-inactive-raw-rotation-3d]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[filters-inactive-corrected-2d]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[filters-inactive-corrected-z-stack]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[filters-inactive-corrected-rotation-3d]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Localization Z Source — 2 cas</button></td><td>✅ 2/2</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[unfiltered]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[filtered]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Filtered Points All Removed As Beads — 2 cas</button></td><td>✅ 2/2</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[raw]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[corrected]</td><td>✅</td><td>9ms</td></tr>
   <tr><td>Hr Filter</td><td>✅</td><td>27ms</td></tr>
   <tr><td>Hr Track Crossing Roi</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Beads Without Points In Roi — 2 cas</button></td><td>✅ 2/2</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[tracks-outside-roi]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[z-stack-outside-roi]</td><td>✅</td><td>11ms</td></tr>
   <tr><td>Hr Empty Roi 3D</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Hr Z Stack</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Hr Rotation</td><td>✅</td><td>14ms</td></tr>
   <tr><td>Hr Stress</td><td>✅</td><td>95ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Track Stack — 6 cas</button></td><td>✅ 6/6</td><td>130ms</td></tr>
   <tr class="test-variant"><td>[addition-no-background]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[addition-with-background]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[maximum-no-background]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[maximum-with-background]</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-variant"><td>[minimum-no-background]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[minimum-with-background]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Track Stack Empty Roi — 2 cas</button></td><td>✅ 2/2</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[full-field]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[auto-crop]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Track Stack Crop Background — 3 cas</button></td><td>✅ 3/3</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[uniform-background]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[raw-background]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[black-background]</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Hr Track Stack Dimension Switch</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Data Crop — 8 cas</button></td><td>✅ 8/8</td><td>259ms</td></tr>
   <tr class="test-variant"><td>[2d-spots]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[2d-fixed-size]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[2d-isotropic]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[2d-anisotropic]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[z-stack-spots]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[z-stack-fixed-size]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[z-stack-isotropic]</td><td>✅</td><td>50ms</td></tr>
   <tr class="test-variant"><td>[z-stack-anisotropic]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Tracks Data Crop — 12 cas</button></td><td>✅ 12/12</td><td>397ms</td></tr>
   <tr class="test-variant"><td>[full-field-tracks-2d]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[full-field-track-stack]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[full-field-raw-background]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-variant"><td>[full-field-large-heads]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[full-field-wide-tails]</td><td>✅</td><td>52ms</td></tr>
   <tr class="test-variant"><td>[full-field-wide-raw]</td><td>✅</td><td>42ms</td></tr>
   <tr class="test-variant"><td>[partial-roi-tracks-2d]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[partial-roi-track-stack]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[partial-roi-raw-background]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[partial-roi-large-heads]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[partial-roi-wide-tails]</td><td>✅</td><td>51ms</td></tr>
   <tr class="test-variant"><td>[partial-roi-wide-raw]</td><td>✅</td><td>32ms</td></tr>
   <tr><td>Crop</td><td>✅</td><td>17ms</td></tr>
   <tr><td>Crop Track Stack Rgb</td><td>✅</td><td>7ms</td></tr>
   <tr><td>Process Visualization Hr</td><td>✅</td><td>537ms</td></tr>
   <tr><td>Track Analysis Render</td><td>✅</td><td>4.08s</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Get Astigmatism Model Invalid User Backup [unreadable-csv]</summary>
      <pre><span style="color: #aa0000"></span><span style="font-weight: bold; color: #aa0000">Unable to read the model file: Error tokenizing data. C error: EOF inside string starting at row 0.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Get Astigmatism Model Default Only [unreadable-default]</summary>
      <pre><span style="color: #aa0000"></span><span style="font-weight: bold; color: #aa0000">Unable to read the model file: Error tokenizing data. C error: EOF inside string starting at row 0.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Process Track Analysis</summary>
      <pre>[16-12-2026 14:42:09] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_process_track_analysis0\stack_PALM_Tracer\log-20260102_000000.log<br>[16-12-2026 14:42:09] Start Processing.<br>[16-12-2026 14:42:09] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_process_track_analysis0\stack_PALM_Tracer<br>[16-12-2026 14:42:09] Meta file saved.<br>[16-12-2026 14:42:09] Settings saved.<br>[16-12-2026 14:42:09] Localization disabled.<br>[16-12-2026 14:42:09] Beads Extraction disabled.<br>[16-12-2026 14:42:09] Tracking load previous result (Timestamp : 20260101_000000).<br>[16-12-2026 14:42:09] 	File 'tracking-20260101_000000.csv' loaded successfully, 451 row(s) found.<br>[16-12-2026 14:42:09] Blinking Reconnection disabled.<br>[16-12-2026 14:42:09] Track Analysis enabled.<br>[16-12-2026 14:42:09] 	Saving the tracking_MSD file.<br>[16-12-2026 14:42:09] 	Saving the tracking_InstantD file.<br>[16-12-2026 14:42:09] 	Saving the tracking_InstantV file.<br>[16-12-2026 14:42:09] 	Saving the tracking_Fit file.<br>[16-12-2026 14:42:09] 		Filtering of files 3 row(s) instead of 327: 324 deletion(s)<br>[16-12-2026 14:42:09] Gallery generation disabled.<br>[16-12-2026 14:42:09] Graphical visualization disabled.<br>[16-12-2026 14:42:09] High-resolution visualization disabled.<br>[16-12-2026 14:42:09] Processing complete.<br>[16-12-2026 14:42:09] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_process_track_analysis0\stack_PALM_Tracer\log-20260102_000000.log<br>[16-12-2026 14:42:09] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_process_track_analysis0\stack_PALM_Tracer\log-20260102_000001.log<br>[16-12-2026 14:42:09] Start Processing.<br>[16-12-2026 14:42:09] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_process_track_analysis0\stack_PALM_Tracer<br>[16-12-2026 14:42:09] Meta file saved.<br>[16-12-2026 14:42:09] Settings saved.<br>[16-12-2026 14:42:09] Localization disabled.<br>[16-12-2026 14:42:09] Beads Extraction disabled.<br>[16-12-2026 14:42:09] Tracking load previous result (Timestamp : 20260102_000000).<br>[16-12-2026 14:42:09] 	File 'tracking-20260102_000000.csv' loaded successfully, 451 row(s) found.<br>[16-12-2026 14:42:09] Blinking Reconnection disabled.<br>[16-12-2026 14:42:09] Track Analysis enabled.<br>[16-12-2026 14:42:09] 	Saving the tracking_MSD file.<br>[16-12-2026 14:42:09] 	Saving the tracking_InstantD file.<br>[16-12-2026 14:42:09] 	Saving the tracking_InstantV file.<br>[16-12-2026 14:42:09] 	Saving the tracking_Fit file.<br>[16-12-2026 14:42:09] 		Filtering of files 3 row(s) instead of 327: 324 deletion(s)<br>[16-12-2026 14:42:09] Gallery generation disabled.<br>[16-12-2026 14:42:09] Graphical visualization disabled.<br>[16-12-2026 14:42:09] High-resolution visualization disabled.<br>[16-12-2026 14:42:09] Processing complete.<br>[16-12-2026 14:42:09] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_process_track_analysis0\stack_PALM_Tracer\log-20260102_000001.log</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Track Analysis Physical Units [lateral]</summary>
      <pre>[16-12-2026 14:42:09] 	Saving the tracking_MSD file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:09] 	Saving the tracking_InstantD file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:09] 	Saving the tracking_InstantV file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:09] 	Saving the tracking_Fit file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Track Analysis Physical Units [with-axial-motion]</summary>
      <pre>[16-12-2026 14:42:09] 	Saving the tracking_MSD file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:09] 	Saving the tracking_InstantD file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:09] 	Saving the tracking_InstantV file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:09] 	Saving the tracking_Fit file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:09] No log file open for writing.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Update Filtered</summary>
      <pre>[16-12-2026 14:42:09] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_update_filtered0\stack_PALM_Tracer\log-20261216_144209.log<br>[16-12-2026 14:42:09] Start Processing.<br>[16-12-2026 14:42:09] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_update_filtered0\stack_PALM_Tracer<br>[16-12-2026 14:42:09] Meta file saved.<br>[16-12-2026 14:42:09] Settings saved.<br>[16-12-2026 14:42:09] Localization load previous result (Timestamp : 20260101_000000).<br>[16-12-2026 14:42:09] 	File 'localizations-20260101_000000.csv' loaded successfully, 451 row(s) found.<br>[16-12-2026 14:42:09] Beads Extraction disabled.<br>[16-12-2026 14:42:09] Tracking disabled.<br>[16-12-2026 14:42:09] Blinking Reconnection disabled.<br>[16-12-2026 14:42:09] Track Analysis disabled.<br>[16-12-2026 14:42:09] Gallery generation disabled.<br>[16-12-2026 14:42:09] Graphical visualization disabled.<br>[16-12-2026 14:42:09] High-resolution visualization disabled.<br>[16-12-2026 14:42:09] Processing complete.<br>[16-12-2026 14:42:09] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_update_filtered0\stack_PALM_Tracer\log-20261216_144209.log</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Filter Track Analysis</summary>
      <pre>[16-12-2026 14:42:09] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer\log-20260102_000000.log<br>[16-12-2026 14:42:09] Start Processing.<br>[16-12-2026 14:42:09] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer<br>[16-12-2026 14:42:09] Meta file saved.<br>[16-12-2026 14:42:09] Settings saved.<br>[16-12-2026 14:42:09] Localization disabled.<br>[16-12-2026 14:42:09] Beads Extraction disabled.<br>[16-12-2026 14:42:09] Tracking load previous result (Timestamp : 20260101_000000).<br>[16-12-2026 14:42:09] 	File 'tracking-20260101_000000.csv' loaded successfully, 451 row(s) found.<br>[16-12-2026 14:42:09] 		Filtering of file 56 row(s) instead of 451: 395 deletion(s).<br>[16-12-2026 14:42:09] Blinking Reconnection disabled.<br>[16-12-2026 14:42:09] Track Analysis enabled.<br>[16-12-2026 14:42:09] 	Saving the tracking_MSD file.<br>[16-12-2026 14:42:09] 	Saving the tracking_InstantD file.<br>[16-12-2026 14:42:09] 	Saving the tracking_InstantV file.<br>[16-12-2026 14:42:09] 	Saving the tracking_Fit file.<br>[16-12-2026 14:42:09] 		Filtering of files 4 row(s) instead of 15: 11 deletion(s)<br>[16-12-2026 14:42:09] Gallery generation disabled.<br>[16-12-2026 14:42:09] Graphical visualization disabled.<br>[16-12-2026 14:42:09] High-resolution visualization disabled.<br>[16-12-2026 14:42:09] Processing complete.<br>[16-12-2026 14:42:09] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer\log-20260102_000000.log<br>[16-12-2026 14:42:09] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer\log-20260102_000001.log<br>[16-12-2026 14:42:09] Start Processing.<br>[16-12-2026 14:42:09] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer<br>[16-12-2026 14:42:09] Meta file saved.<br>[16-12-2026 14:42:09] Settings saved.<br>[16-12-2026 14:42:09] Localization disabled.<br>[16-12-2026 14:42:09] Beads Extraction disabled.<br>[16-12-2026 14:42:09] Tracking load previous result (Timestamp : 20260102_000000).<br>[16-12-2026 14:42:09] 	File 'tracking-20260102_000000.csv' loaded successfully, 451 row(s) found.<br>[16-12-2026 14:42:10] 		Filtering of file 56 row(s) instead of 451: 395 deletion(s).<br>[16-12-2026 14:42:10] 		Saving the filtered file.<br>[16-12-2026 14:42:10] Blinking Reconnection disabled.<br>[16-12-2026 14:42:10] Track Analysis load previous result (Timestamp : 20260102_000000).<br>[16-12-2026 14:42:10] 	File 'tracking_MSD-20260102_000000.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 	File 'tracking_InstantD-20260102_000000.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 	File 'tracking_InstantV-20260102_000000.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 	File 'tracking_Fit-20260102_000000.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 		Filtering of files 4 row(s) instead of 15: 11 deletion(s)<br>[16-12-2026 14:42:10] 		Saving the filtered tracking file.<br>[16-12-2026 14:42:10] 		Saving the filtered MSD file.<br>[16-12-2026 14:42:10] 		Saving the filtered Instant Diffusion file.<br>[16-12-2026 14:42:10] 		Saving the filtered Instant V file.<br>[16-12-2026 14:42:10] 		Saving the filtered Fit file.<br>[16-12-2026 14:42:10] Gallery generation disabled.<br>[16-12-2026 14:42:10] Graphical visualization disabled.<br>[16-12-2026 14:42:10] High-resolution visualization disabled.<br>[16-12-2026 14:42:10] Processing complete.<br>[16-12-2026 14:42:10] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer\log-20260102_000001.log<br>[16-12-2026 14:42:10] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer\log-20260102_000002.log<br>[16-12-2026 14:42:10] Start Processing.<br>[16-12-2026 14:42:10] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer<br>[16-12-2026 14:42:10] Meta file saved.<br>[16-12-2026 14:42:10] Settings saved.<br>[16-12-2026 14:42:10] Localization disabled.<br>[16-12-2026 14:42:10] Beads Extraction disabled.<br>[16-12-2026 14:42:10] Tracking load previous result (Timestamp : 20260102_000001).<br>[16-12-2026 14:42:10] 	File 'tracking-20260102_000001.csv' loaded successfully, 451 row(s) found.<br>[16-12-2026 14:42:10] 		Filtering of file 0 row(s) instead of 451: 451 deletion(s).<br>[16-12-2026 14:42:10] Blinking Reconnection disabled.<br>[16-12-2026 14:42:10] Track Analysis load previous result (Timestamp : 20260102_000001).<br>[16-12-2026 14:42:10] 	File 'tracking_MSD-20260102_000001.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 	File 'tracking_InstantD-20260102_000001.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 	File 'tracking_InstantV-20260102_000001.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 	File 'tracking_Fit-20260102_000001.csv' loaded successfully, 15 row(s) found.<br>[16-12-2026 14:42:10] 		Filtering of files 0 row(s) instead of 15: 15 deletion(s)<br>[16-12-2026 14:42:10] 		Saving the filtered tracking file.<br>[16-12-2026 14:42:10] 		Saving the filtered MSD file.<br>[16-12-2026 14:42:10] 		Saving the filtered Instant Diffusion file.<br>[16-12-2026 14:42:10] 		Saving the filtered Instant V file.<br>[16-12-2026 14:42:10] 		Saving the filtered Fit file.<br>[16-12-2026 14:42:10] Gallery generation disabled.<br>[16-12-2026 14:42:10] Graphical visualization disabled.<br>[16-12-2026 14:42:10] High-resolution visualization disabled.<br>[16-12-2026 14:42:10] Processing complete.<br>[16-12-2026 14:42:10] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filter_track_analysis0\stack_PALM_Tracer\log-20260102_000002.log</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Filter Track Analysis Skips Csv Without Columns</summary>
      <pre>[16-12-2026 14:42:10] Track Analysis enabled.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:10] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:10] 		Filtering of files 1 row(s) instead of 2: 1 deletion(s)<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:10] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:10] 		Saving the filtered tracking file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:10] No log file open for writing.</span><span style="font-weight: bold"></span><br>[16-12-2026 14:42:10] 		Saving the filtered Fit file.<br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">[16-12-2026 14:42:10] No log file open for writing.</span><span style="font-weight: bold"></span></pre>
   </details>

Processing Astigmatism3D
^^^^^^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Z From Planes — 5 cas</button></td><td>✅ 5/5</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[symmetric-range]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[negative-range]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[positive-range]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[equal-bounds]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[identical-planes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Z From Step — 3 cas</button></td><td>✅ 3/3</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[centered-odd-count]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[centered-even-count]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[no-centering]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Remove Multi Loc — 6 cas</button></td><td>✅ 6/6</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[missing-plane-column]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[single-point-per-plane]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[no-single-localization-plane]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[spatial-selection]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[bead-column]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Sigma Model</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Model Validity — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[correct-model]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reversed-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[different-model]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Model Projection Validity — 3 cas</button></td><td>✅ 3/3</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[correct-model]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[reversed-axes]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[different-model]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Model Projection Astigmatism — 10 cas</button></td><td>✅ 10/10</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[small-pixels-separated-minima]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[small-pixels-reversed-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[small-pixels-coincident-minima]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[small-pixels-minima-at-domain-edges]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[small-pixels-asymmetric-model]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[large-pixels-separated-minima]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[large-pixels-reversed-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[large-pixels-coincident-minima]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[large-pixels-minima-at-domain-edges]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[large-pixels-asymmetric-model]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Find Model Center</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Remove Multi Loc [missing-plane-column]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Not all valid columns in localizations. Unable to remove ambiguous localizations reliably.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Remove Multi Loc [no-single-localization-plane]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">All planes contain multiple localizations. Unable to remove ambiguous localizations reliably.</span><span style="font-weight: bold"></span></pre>
   </details>

Processing Drift
^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Empty Data — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[bead-extraction]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[drift-computation]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Assign Tracks No Pairs</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Assign Tracks Skip Used Track</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Extract Bead Bad Input — 4 cas</button></td><td>✅ 4/4</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[negative-distance]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-columns]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[non-consecutive-planes]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[single-plane]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Extract Beads No Match Returns Empty</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Extract Beads</td><td>✅</td><td>32ms</td></tr>
   <tr><td>Remove Beads</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Drift Bad Input — 3 cas</button></td><td>✅ 3/3</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[missing-columns]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[non-consecutive-planes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[single-plane]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Get Drift</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Apply Drift Bad Input — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[incomplete-localizations]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[incomplete-drift]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Remove Drift</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Remove Drift Empty</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Chain Drift</td><td>✅</td><td>18ms</td></tr>
   <tr><td>Drift Correction</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Median Filter Centered</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Median Filter Invalid — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[even-window]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[3d-array]</td><td>✅</td><td>2ms</td></tr>
   </tbody>
   </table>

Processing Filtering
^^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Filter Bad — 3 cas</button></td><td>✅ 3/3</td><td>91ms</td></tr>
   <tr class="test-variant"><td>[localizations]</td><td>✅</td><td>86ms</td></tr>
   <tr class="test-variant"><td>[tracks]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[track-analysis]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Localization</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tracking — 4 cas</button></td><td>✅ 4/4</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[track-ids]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[length]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[track-ids-and-length]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[filters-disabled]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tracking Plane — 3 cas</button></td><td>✅ 3/3</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[inclusive-planes]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[plane-disabled]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[filters-disabled]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Tracking Plane Before Length</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Tracking Plane Empty</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tracking Time Inside Roi — 7 cas</button></td><td>✅ 7/7</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[fully-outside]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[fully-inside]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[any-occupancy]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[positive-occupancy]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[partially-inside]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[not-fully-inside]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[roi-disabled]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tracking Ignores Roi Without Percentage — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[no-other-filter]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[length-active]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis — 8 cas</button></td><td>✅ 8/8</td><td>61ms</td></tr>
   <tr class="test-variant"><td>[intersection-without-criteria]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[active-criteria]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[missing-msd]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[missing-instant-diffusion]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[missing-fit]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[overly-restrictive-length]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[no-common-tracks]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[filters-disabled]</td><td>✅</td><td>13ms</td></tr>
   </tbody>
   </table>

Processing Gallery
^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Make Gallery</td><td>✅</td><td>6ms</td></tr>
   </tbody>
   </table>

Processing Gaussianmixture
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Fit Two Components</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Fit Is Generic</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Invalid Fit Parameters — 8 cas</button></td><td>✅ 8/8</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[zero-components]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[zero-iterations]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[zero-tolerance]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[zero-initializations]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[empty-data]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[more-components-than-samples]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[constant-data-two-components]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[constant-data-one-component]</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Em Iteration Limit</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Component Probability Densities</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Make Curve</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Invalid Curve Parameters — 4 cas</button></td><td>✅ 4/4</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[insufficient-points]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-bound]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[nan-bound]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[equal-bounds]</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Initialize Centers Fallback</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Kmeans Iteration Limit</td><td>✅</td><td>2ms</td></tr>
   </tbody>
   </table>

Processing Grapher
^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Blank</td><td>✅</td><td>21ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Histogram — 13 cas</button></td><td>✅ 13/13</td><td>399ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[fixed-bins]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[integer-values]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[density]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[cumulative-density]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[cumulative-counts]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[three-sigma-limit]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[sigma-guides]</td><td>✅</td><td>98ms</td></tr>
   <tr class="test-variant"><td>[no-admissible-values]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[two-rows]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[two-columns]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[flattened-matrix]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[flattened-volume]</td><td>✅</td><td>24ms</td></tr>
   <tr><td>Histogram Combines Distributions</td><td>✅</td><td>82ms</td></tr>
   <tr><td>Histogram Gaussian After Three Sigma Limit</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Histogram Fit Limit — 24 cas</button></td><td>✅ 24/24</td><td>463ms</td></tr>
   <tr class="test-variant"><td>[zero-density-kde]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[zero-density-gaussian]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[zero-density-exponential]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[zero-counts-kde]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[zero-counts-gaussian]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[zero-counts-exponential]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[zero-cumulative-density-kde]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[zero-cumulative-density-gaussian]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[zero-cumulative-density-exponential]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[zero-cumulative-counts-kde]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[zero-cumulative-counts-gaussian]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[zero-cumulative-counts-exponential]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-density-kde]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-density-gaussian]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-density-exponential]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-counts-kde]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-counts-gaussian]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-counts-exponential]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-cumulative-density-kde]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-cumulative-density-gaussian]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-cumulative-density-exponential]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-cumulative-counts-kde]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-cumulative-counts-gaussian]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[diffusion-floor-cumulative-counts-exponential]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Histogram Poisson Bin Masses — 12 cas</button></td><td>✅ 12/12</td><td>299ms</td></tr>
   <tr class="test-variant"><td>[density-wide-bins]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[density-fractional-bins]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[density-integer-bins]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[counts-wide-bins]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[counts-fractional-bins]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[counts-integer-bins]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[cumulative-density-wide-bins]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[cumulative-density-fractional-bins]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[cumulative-density-integer-bins]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[cumulative-counts-wide-bins]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[cumulative-counts-fractional-bins]</td><td>✅</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[cumulative-counts-integer-bins]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Histogram Fit Limit Without Distribution — 2 cas</button></td><td>✅ 2/2</td><td>52ms</td></tr>
   <tr class="test-variant"><td>[one-admissible-value]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[constant-admissible-values]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Histogram Gaussian Mixture Components — 4 cas</button></td><td>✅ 4/4</td><td>196ms</td></tr>
   <tr class="test-variant"><td>[all-values-density]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[all-values-cumulative]</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-variant"><td>[positive-values-density]</td><td>✅</td><td>63ms</td></tr>
   <tr class="test-variant"><td>[positive-values-cumulative]</td><td>✅</td><td>70ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Scatter — 6 cas</button></td><td>✅ 6/6</td><td>259ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>46ms</td></tr>
   <tr class="test-variant"><td>[no-valid-points]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[1d-data]</td><td>✅</td><td>38ms</td></tr>
   <tr class="test-variant"><td>[two-rows]</td><td>✅</td><td>37ms</td></tr>
   <tr class="test-variant"><td>[two-columns-with-limits]</td><td>✅</td><td>56ms</td></tr>
   <tr class="test-variant"><td>[mean-and-sigma]</td><td>✅</td><td>51ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Scatter Multiple Curves — 2 cas</button></td><td>✅ 2/2</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[default-names]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[explicit-names]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Scatter Invalid — 4 cas</button></td><td>✅ 4/4</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[invalid-matrix]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[3d-volume]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-curve-name]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[extra-curve-name]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Cloud — 6 cas</button></td><td>✅ 6/6</td><td>233ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[infinite-values]</td><td>✅</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[two-rows]</td><td>✅</td><td>25ms</td></tr>
   <tr class="test-variant"><td>[two-columns-with-limits]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[mean-and-sigma]</td><td>✅</td><td>103ms</td></tr>
   <tr class="test-variant"><td>[constant-data]</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Cloud Curves — 4 cas</button></td><td>✅ 4/4</td><td>212ms</td></tr>
   <tr class="test-variant"><td>[kde]</td><td>✅</td><td>125ms</td></tr>
   <tr class="test-variant"><td>[gaussian]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[poisson]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[exponential]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Cloud Fits Retained Pairs — 4 cas</button></td><td>✅ 4/4</td><td>124ms</td></tr>
   <tr class="test-variant"><td>[kde]</td><td>✅</td><td>34ms</td></tr>
   <tr class="test-variant"><td>[gaussian]</td><td>✅</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[poisson]</td><td>✅</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[exponential]</td><td>✅</td><td>34ms</td></tr>
   <tr><td>Cloud Fits All Pairs Within Limits</td><td>✅</td><td>32ms</td></tr>
   <tr><td>Cloud Without Fit On Constant Retained Axis</td><td>✅</td><td>14ms</td></tr>
   <tr><td>Cloud Skips Kde For Collinear Points</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Cloud Invalid — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[1d-data]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[invalid-matrix]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[3d-volume]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism3D — 6 cas</button></td><td>✅ 6/6</td><td>335ms</td></tr>
   <tr class="test-variant"><td>[curve]</td><td>✅</td><td>151ms</td></tr>
   <tr class="test-variant"><td>[cross-without-points]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[cross-with-points]</td><td>✅</td><td>46ms</td></tr>
   <tr class="test-variant"><td>[slope-without-points]</td><td>✅</td><td>36ms</td></tr>
   <tr class="test-variant"><td>[slope-with-points]</td><td>✅</td><td>41ms</td></tr>
   <tr class="test-variant"><td>[unknown-mode]</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism3D Invalid — 1 cas</button></td><td>✅ 1/1</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[invalid-model]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism3D Filters Z Limits — 4 cas</button></td><td>✅ 4/4</td><td>119ms</td></tr>
   <tr class="test-variant"><td>[small-range-cross]</td><td>✅</td><td>42ms</td></tr>
   <tr class="test-variant"><td>[small-range-slope]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[large-range-cross]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[large-range-slope]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism3D Without Valid Points — 4 cas</button></td><td>✅ 4/4</td><td>105ms</td></tr>
   <tr class="test-variant"><td>[empty-data-cross]</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-variant"><td>[empty-data-slope]</td><td>✅</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[all-excluded-cross]</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-variant"><td>[all-excluded-slope]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism3D Cross Guides — 4 cas</button></td><td>✅ 4/4</td><td>160ms</td></tr>
   <tr class="test-variant"><td>[separated-minima]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[reversed-axes]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[coincident-minima]</td><td>✅</td><td>49ms</td></tr>
   <tr class="test-variant"><td>[asymmetric-minima]</td><td>✅</td><td>46ms</td></tr>
   <tr><td>Histogram Poisson Distribution</td><td>✅</td><td>42ms</td></tr>
   <tr><td>Histogram Exponential Distribution</td><td>✅</td><td>39ms</td></tr>
   <tr><td>Histogram Gaussian Mixture Distribution</td><td>✅</td><td>76ms</td></tr>
   </tbody>
   </table>

Processing Palm
^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Palm Dll Valid</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Localization — 12 cas</button></td><td>✅ 12/12</td><td>1.55s</td></tr>
   <tr class="test-variant"><td>[no-fit-with-watershed]</td><td>✅</td><td>199ms</td></tr>
   <tr class="test-variant"><td>[no-fit-no-watershed]</td><td>✅</td><td>209ms</td></tr>
   <tr class="test-variant"><td>[gaussian-xy-with-watershed]</td><td>✅</td><td>143ms</td></tr>
   <tr class="test-variant"><td>[gaussian-xy-no-watershed]</td><td>✅</td><td>142ms</td></tr>
   <tr class="test-variant"><td>[gaussian-sigma-with-watershed]</td><td>✅</td><td>140ms</td></tr>
   <tr class="test-variant"><td>[gaussian-sigma-no-watershed]</td><td>✅</td><td>129ms</td></tr>
   <tr class="test-variant"><td>[gaussian-sigma-xy-with-watershed]</td><td>✅</td><td>131ms</td></tr>
   <tr class="test-variant"><td>[gaussian-sigma-xy-no-watershed]</td><td>✅</td><td>133ms</td></tr>
   <tr class="test-variant"><td>[gaussian-theta-with-watershed]</td><td>✅</td><td>145ms</td></tr>
   <tr class="test-variant"><td>[gaussian-theta-no-watershed]</td><td>✅</td><td>128ms</td></tr>
   <tr class="test-variant"><td>[spline-with-watershed]</td><td>✅</td><td>37ms</td></tr>
   <tr class="test-variant"><td>[spline-no-watershed]</td><td>✅</td><td>16ms</td></tr>
   <tr><td>Localization Stack Quadrant</td><td>✅</td><td>97ms</td></tr>
   <tr><td>Localization Image</td><td>✅</td><td>28ms</td></tr>
   <tr><td>Localization Plane Selection</td><td>✅</td><td>94ms</td></tr>
   <tr><td>Localization Empty Result</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Fitting Matches Localization — 2 cas</button></td><td>✅ 2/2</td><td>306ms</td></tr>
   <tr class="test-variant"><td>[gaussian-sigma]</td><td>✅</td><td>152ms</td></tr>
   <tr class="test-variant"><td>[gaussian-theta]</td><td>✅</td><td>154ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Auto Threshold — 10 cas</button></td><td>✅ 10/10</td><td>53ms</td></tr>
   <tr class="test-variant"><td>[plane-1]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[plane-2]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[plane-3]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[plane-4]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[plane-5]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[plane-6]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[plane-7]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[plane-8]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[plane-9]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[plane-10]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Tracking</td><td>✅</td><td>482ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tracking Empty — 2 cas</button></td><td>✅ 2/2</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[zero-localizations]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[empty-data]</td><td>✅</td><td>17ms</td></tr>
   <tr><td>Tracking Discontinuous</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Blinking Reconnection — 3 cas</button></td><td>✅ 3/3</td><td>91ms</td></tr>
   <tr class="test-variant"><td>[stationary]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[diffusion]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[linear]</td><td>✅</td><td>33ms</td></tr>
   <tr><td>Blinking Reconnection Empty</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis — 2 cas</button></td><td>✅ 2/2</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[planar]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[spatial]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis Csv — 2 cas</button></td><td>✅ 2/2</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[planar]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[spatial]</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis Recovers Synthetic Model — 3 cas</button></td><td>✅ 3/3</td><td>104ms</td></tr>
   <tr class="test-variant"><td>[linear]</td><td>✅</td><td>42ms</td></tr>
   <tr class="test-variant"><td>[power]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[exponential]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis Small Inputs — 2 cas</button></td><td>✅ 2/2</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[single-observation]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Track Analysis Long Gap</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis Buffer Sizes — 3 cas</button></td><td>✅ 3/3</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[long-blinking]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[separate-tracks]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[single-point]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Analysis Rejects Invalid Track Layout — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[unsorted-planes]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[duplicate-plane]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Align — 3 cas</button></td><td>✅ 3/3</td><td>53ms</td></tr>
   <tr class="test-variant"><td>[identity]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[upsampling]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[transposition]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Wavelet — 5 cas</button></td><td>✅ 5/5</td><td>48ms</td></tr>
   <tr class="test-variant"><td>[level-0]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[level-1]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[level-2]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[level-3]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[level-4]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism 3D Calibration — 2 cas</button></td><td>✅ 2/2</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[no-centering]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[centered-model]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Astigmatism 3D Estimation</td><td>✅</td><td>4ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Localization [no-fit-with-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_True_0_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [no-fit-no-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_False_0_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 425 Points comparés, 425 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-xy-with-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_True_1_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-xy-no-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_False_1_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 425 Points comparés, 425 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-sigma-with-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_True_2_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-sigma-no-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_False_2_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 425 Points comparés, 425 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-sigma-xy-with-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_True_3_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-sigma-xy-no-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_False_3_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 425 Points comparés, 425 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-theta-with-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_True_4_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization [gaussian-theta-no-watershed]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-103.6_False_4_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 425 Points comparés, 425 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization Stack Quadrant</summary>
      <pre><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 269 Points comparés, 269 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization Image</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-0_103.6_True_4_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 51 Points comparés, 51 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization Plane Selection</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-localizations-plane_select-103.6_True_4_1.0_0.0_7.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 227 Points comparés, 227 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Fitting Matches Localization [gaussian-sigma]</summary>
      <pre><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Fitting Matches Localization [gaussian-theta]</summary>
      <pre><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Tracking</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\stack-tracking-103.6_True_4_1.0_0.0_7-5.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 451 Points comparés, 451 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Blinking Reconnection [stationary]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\tracking-blinking-0.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 18 Points comparés, 18 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Blinking Reconnection [diffusion]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\tracking-blinking-1.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 18 Points comparés, 18 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Blinking Reconnection [linear]</summary>
      <pre>Comparaison avec : 'C:\Git\palm-tracer\tests\input\ref\tracking-blinking-2.csv'<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Comparaison terminée : 18 Points comparés, 18 Points identiques (100.00%)</span><span style="font-weight: bold"></span></pre>
   </details>

Processing Parsing
^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Rearrange Dataframe Columns — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[other-columns-preserved]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[selection-only]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Rearrange Dataframe Columns Missing</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Log10 Dataframe</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Degrees To Radians</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Radians To Degrees</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Wrap Angle</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Manage Theta</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Get Meta</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Get Meta Invalid</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Parse Irregular Array</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Parse Irregular Array Invalid — 3 cas</button></td><td>✅ 3/3</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[2d-array]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[non-numeric-data]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[truncated-row]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Parse Irregular Array Empty — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[empty-array]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[empty-row]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Parse Result — 8 cas</button></td><td>✅ 8/8</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[localizations]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[tracks]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[astigmatism-model]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[msd]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[instant-diffusion]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[linear-fit]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[power-fit]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[exponential-fit]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Parse Result Empty — 3 cas</button></td><td>✅ 3/3</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[localizations]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[tracks]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[fit]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Parse Result Invalid — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[invalid-fit]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[unknown-type]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Parse Track Analysis Empty Fits</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

Processing Renderer
^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Set Size</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Localizations</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Localizations Gaussian</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Tracks</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tracks Crossing — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[addition]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Z Stack</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Z Stack Gaussian</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Rotation</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Rotation Data Crop — 12 cas</button></td><td>✅ 12/12</td><td>347ms</td></tr>
   <tr class="test-variant"><td>[spots-x]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[spots-y]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[spots-z]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[fixed-x]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[fixed-y]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[fixed-z]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[isotropic-x]</td><td>✅</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[isotropic-y]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[isotropic-z]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[anisotropic-x]</td><td>✅</td><td>35ms</td></tr>
   <tr class="test-variant"><td>[anisotropic-y]</td><td>✅</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[anisotropic-z]</td><td>✅</td><td>30ms</td></tr>
   <tr><td>Rotation Gaussian</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Track Stack Timeline</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Track Stack Crossing Bounds</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Stack Empty And Scale — 4 cas</button></td><td>✅ 4/4</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[1d-array]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[missing-column]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[out-of-bounds]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Track Stack Scale</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Stack Priority And Modes — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Track Stack Head Priority</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Stack Raw — 4 cas</button></td><td>✅ 4/4</td><td>34ms</td></tr>
   <tr class="test-variant"><td>[maximum-nearest-neighbor]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[maximum-lanczos]</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[minimum-nearest-neighbor]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[minimum-lanczos]</td><td>✅</td><td>9ms</td></tr>
   <tr><td>Track Stack Raw Empty And 2D</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Track Stack Raw Fade And Overlap — 3 cas</button></td><td>✅ 3/3</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Init Rendering — 3 cas</button></td><td>✅ 3/3</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Init Rendering Volume</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Finalize Rendering</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Finalize Track Stack</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Finalize Track Stack Empty Background — 12 cas</button></td><td>✅ 12/12</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[black-zero-background]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[black-negative-infinite-background]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[black-positive-infinite-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[gray-zero-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[gray-negative-infinite-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[gray-positive-infinite-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[lower-clipping-zero-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[lower-clipping-negative-infinite-background]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[lower-clipping-positive-infinite-background]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[upper-clipping-zero-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[upper-clipping-negative-infinite-background]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[upper-clipping-positive-infinite-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Finalize Track Stack Empty Dimensions — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[no-planes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[no-rows]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[no-columns]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Finalize Track Stack Strided</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Finalize Track Stack Drawing — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Finalize Track Stack Remainder</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Finalize Track Stack Background Remainder — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[negative-background]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[one-wrap]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[two-wraps]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Finalize Track Stack Rgb — 2 cas</button></td><td>✅ 2/2</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[viridis]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[magma]</td><td>✅</td><td>6ms</td></tr>
   <tr><td>Finalize Track Stack Rgb Rejects Short Lut</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Finalize Track Stack Rgb Global Contrast — 2 cas</button></td><td>✅ 2/2</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[black]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[gray]</td><td>✅</td><td>7ms</td></tr>
   <tr><td>Upscale Raw</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Upscale Raw Lanczos</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Upscale Raw Edge Cases — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[nearest-neighbor]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[lanczos]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Upscale Raw 2D — 4 cas</button></td><td>✅ 4/4</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[nearest-neighbor-ratio-1]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[nearest-neighbor-ratio-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[lanczos-ratio-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[lanczos-ratio-2]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Get Localization Colors</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Localization Z Colors — 3 cas</button></td><td>✅ 3/3</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[mixed-sign]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[positive]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[negative]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Localization Constant Z Colors — 3 cas</button></td><td>✅ 3/3</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[negative]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[zero]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[positive]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Get Tracks Colors</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Prepare Localizations</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Prepare Tracks</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Prepare Tracks Empty</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Line Spans — 16 cas</button></td><td>✅ 16/16</td><td>26ms</td></tr>
   <tr class="test-variant"><td>[forward-horizontal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-vertical]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-descending-diagonal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-ascending-diagonal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-line-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-line-width-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-point-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[forward-point-width-4]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-horizontal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-vertical]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-descending-diagonal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-ascending-diagonal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-line-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-line-width-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-point-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[reverse-point-width-4]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Line Spans Empty — 5 cas</button></td><td>✅ 5/5</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[zero-height]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[zero-width]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[negative-coordinates]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[outside-right]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[outside-corner]</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Line Spans Clipping</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Line Spans Width Clamping — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[negative-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[zero-width]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[unit-width]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Line Spans Orientations — 32 cas</button></td><td>✅ 32/32</td><td>61ms</td></tr>
   <tr class="test-variant"><td>[width-1-right-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-1-right-down-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-1-right-up-original-axes]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[width-1-right-up-swapped-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-1-left-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-1-left-down-swapped-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-1-left-up-original-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-1-left-up-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-right-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-right-down-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-right-up-original-axes]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[width-2-right-up-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-left-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-left-down-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-left-up-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-left-up-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-right-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-right-down-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-right-up-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-right-up-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-left-down-original-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-3-left-down-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-left-up-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-left-up-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-right-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-right-down-swapped-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-4-right-up-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-right-up-swapped-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-left-down-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-left-down-swapped-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-4-left-up-original-axes]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-left-up-swapped-axes]</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Draw Line</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Crossing — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Width — 12 cas</button></td><td>✅ 12/12</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[sum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[sum-width-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[sum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[sum-width-4]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-width-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-width-4]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-width-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-width-4]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Point Width — 4 cas</button></td><td>✅ 4/4</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[width-1]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-2]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Line Width Border</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Width Orientations — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[even-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[odd-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Alpha — 10 cas</button></td><td>✅ 10/10</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[sum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[sum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-higher-value-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-higher-value-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-lower-value-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-lower-value-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-higher-value-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-higher-value-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-lower-value-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-lower-value-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Alpha Initial Background — 6 cas</button></td><td>✅ 6/6</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[sum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[sum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-width-3]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Clamped Parameters — 9 cas</button></td><td>✅ 9/9</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[negative-alpha-negative-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[negative-alpha-zero-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[negative-alpha-width-1]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[partial-alpha-negative-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[partial-alpha-zero-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[partial-alpha-width-1]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[alpha-above-one-negative-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[alpha-above-one-zero-width]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[alpha-above-one-width-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Line Width Finalize — 9 cas</button></td><td>✅ 9/9</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[width-2-sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-2-minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-3-maximum]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[width-3-minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[width-4-minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Line Thick Empty Rows</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Gaussian</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Gaussian 3D</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Gaussian Overlap — 6 cas</button></td><td>✅ 6/6</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[addition-2d]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[addition-3d]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-2d]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum-3d]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-2d]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-3d]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Blinks</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Empty Rows</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Short Fade Long Blink</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Hard Cutoff</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Overlap — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Thickness — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[sum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[maximum]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Stationary</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Without Drawing — 6 cas</button></td><td>✅ 6/6</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[empty-track]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[single-point]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[after-volume]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[before-volume]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[outside-image]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[disabled-tail]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Alpha Independent Of Geometry — 6 cas</button></td><td>✅ 6/6</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[stationary-departure-0]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[stationary-departure-9]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[horizontal-departure-0]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[horizontal-departure-9]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[diagonal-departure-0]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[diagonal-departure-9]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Heads Planes — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[negative-diameter]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[zero-diameter]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[diameter-1]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Heads Circles — 3 cas</button></td><td>✅ 3/3</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[diameter-2]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[diameter-4]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[diameter-5]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Draw Track Heads Clipping — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[empty-track]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[outside-volume]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Heads Priority</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Draw Track Heads Preserve Interior</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Renderer Track Crossing Roi Diamond</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Renderer Atom</td><td>✅</td><td>3.08s</td></tr>
   <tr><td>Renderer Track Stack Spiral</td><td>✅</td><td>365ms</td></tr>
   <tr><td>Renderer Track Stack Spiral Raw</td><td>✅</td><td>3.90s</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Upscale Raw Edge Cases [nearest-neighbor]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Raw shape doesn't have expected dimensions for output background will be 0.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Upscale Raw Edge Cases [lanczos]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Raw shape doesn't have expected dimensions for output background will be 0.</span><span style="font-weight: bold"></span></pre>
   </details>

Processing Step
^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Filter Aliases — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[single-dataframe]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[track-analysis]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Object Creation</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Prepare Action — 9 cas</button></td><td>✅ 9/9</td><td>132ms</td></tr>
   <tr class="test-variant"><td>[inactive-without-previous]</td><td>✅</td><td>93ms</td></tr>
   <tr class="test-variant"><td>[active-without-previous]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[dirty-pipeline]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[inactive-with-dirty-pipeline]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[reactivation-through-reuse]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[both-groups-inactive]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[activation-without-previous-result]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[identical-parameters]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[different-parameters]</td><td>✅</td><td>14ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Object Creation</summary>
      <pre>Step : Step(group_name='name', keys=['key'], process_func=&lt;function test_object_creation.&lt;locals&gt;.f at 0x0000028D7D7B03B0&gt;, filter_func=&lt;function test_object_creation.&lt;locals&gt;.f at 0x0000028D7D7B03B0&gt;, allow_dirty=False, apply_filter=True)<br>Actions : StepAction.Compute,StepAction.Reuse,StepAction.Skip</pre>
   </details>

Results
^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Accessors</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Load</td><td>✅</td><td>30ms</td></tr>
   <tr><td>Reset</td><td>✅</td><td>9ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Stack Name Normalization — 3 cas</button></td><td>✅ 3/3</td><td>86ms</td></tr>
   <tr class="test-variant"><td>[tiff-file]</td><td>✅</td><td>62ms</td></tr>
   <tr class="test-variant"><td>[multiple-suffixes]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[no-extension]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Stack Name Results Folder — 2 cas</button></td><td>✅ 2/2</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[same-stack-path]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[same-name-different-folder]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Active Results</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Status</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Status Counts Unique Beads</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Dataframe Status — 5 cas</button></td><td>✅ 5/5</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[no-tracks]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[original-tracks-only]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[all-tracks-preserved]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[partially-filtered-tracks]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[reconnected-filtered-tracks]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Dataframe Status Counts Unique Tracks</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Save</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Open Results Folder Unavailable — 2 cas</button></td><td>✅ 2/2</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[unset-folder]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[missing-folder]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Open Results Folder Button — 3 cas</button></td><td>✅ 3/3</td><td>47ms</td></tr>
   <tr class="test-variant"><td>[existing-folder]</td><td>✅</td><td>32ms</td></tr>
   <tr class="test-variant"><td>[missing-folder]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[unset-folder]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Clear Button — 8 cas</button></td><td>✅ 8/8</td><td>105ms</td></tr>
   <tr class="test-variant"><td>[localizations]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[beads]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[tracks]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[reconnected-tracks]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[msd]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[instant-diffusion]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[instant-speed]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[msd-fit]</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Interfaces</td><td>✅</td><td>11ms</td></tr>
   <tr><td>Worker Groups View Updates In Owner Thread</td><td>✅</td><td>31ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Data Changes Notify Without Interface — 4 cas</button></td><td>✅ 4/4</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[replace]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[reset]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[reset-filtered]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[clear-category]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Disconnect Results Observer</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Blocked Results Notifications — 2 cas</button></td><td>✅ 2/2</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[emit-final]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[discard]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Metadata Changes Do Not Notify Data</td><td>✅</td><td>4ms</td></tr>
   </tbody>
   </table>

Settings Groups
^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Group Contract — 13 cas</button></td><td>✅ 13/13</td><td>144ms</td></tr>
   <tr class="test-variant"><td>[calibration]</td><td>✅</td><td>76ms</td></tr>
   <tr class="test-variant"><td>[gaussian-fit]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[spline-fit]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[beads]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[tracking]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[blinking]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[track-analysis]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[gallery]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[graph-display]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[hr-gaussian]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[hr-3d]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[hr-track-stack]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[visualization-3d]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Base Group</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Group Update Notifies After All Values</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Base Group Tostring Range — 4 cas</button></td><td>✅ 4/4</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[inactive-float-range]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[inactive-integer-range]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[active-float-range]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[active-integer-range]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Batch</td><td>✅</td><td>107ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Batch Clear Resets Mode — 6 cas</button></td><td>✅ 6/6</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[empty-list-only-one]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[empty-list-separate-files]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[empty-list-all-in-one]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[populated-list-only-one]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[populated-list-separate-files]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[populated-list-all-in-one]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Batch Filters New Acquisition Files — 12 cas</button></td><td>✅ 12/12</td><td>237ms</td></tr>
   <tr class="test-variant"><td>[file-dialog-tif]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[file-dialog-tiff]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[file-dialog-uppercase-stk]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[file-dialog-csv-rejected]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[file-dialog-text-rejected]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[file-dialog-disguised-extension]</td><td>✅</td><td>107ms</td></tr>
   <tr class="test-variant"><td>[explicit-paths-tif]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[explicit-paths-tiff]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[explicit-paths-uppercase-stk]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[explicit-paths-csv-rejected]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[explicit-paths-text-rejected]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[explicit-paths-disguised-extension]</td><td>✅</td><td>103ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Batch Get Path — 5 cas</button></td><td>✅ 5/5</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[no-files]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[first-file]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[second-file]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[all-files]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[merged-files]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Batch Get Stacks — 4 cas</button></td><td>✅ 4/4</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[no-stacks]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[selected-stack]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[separate-stacks]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[compatible-merge]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Batch Get Stacks Incompatible Dimensions</td><td>✅</td><td>6ms</td></tr>
   <tr><td>Localization</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Localization Fit — 4 cas</button></td><td>✅ 4/4</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[no-fit-without-ui]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[no-fit-with-ui]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[gaussian-fit-without-ui]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[gaussian-fit-with-ui]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Localization Spline Missing File — 2 cas</button></td><td>✅ 2/2</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[without-ui]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[with-ui]</td><td>✅</td><td>13ms</td></tr>
   <tr><td>Gaussian Mode Notifies After Z Adaptation</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Gaussian Fit Z</td><td>✅</td><td>114ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Gaussian Fit Default Model — 2 cas</button></td><td>✅ 2/2</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[specific-model]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[default-model]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Filters</td><td>✅</td><td>43ms</td></tr>
   <tr><td>Filters L</td><td>✅</td><td>11ms</td></tr>
   <tr><td>Filters T</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Graph</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Graph Cascade Notifies Once</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Graph Source Adaptation Is Silent</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Hr</td><td>✅</td><td>131ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Dimension Notifies After Adaptation — 3 cas</button></td><td>✅ 3/3</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[z-stack]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[rotation]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[track-stack]</td><td>✅</td><td>2ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [calibration]</summary>
      <pre>- Activate : True<br>- Pixel Size : 320<br>- Exposure : 0.05<br>- Intensity : 0.012<br><br>{'Pixel Size': 320, 'Exposure': 0.05, 'Intensity': 0.012}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [gaussian-fit]</summary>
      <pre>- Activate : True<br>- Mode : 2<br>- Sigma : 1.0<br>- Theta : 0.0<br>- Z : False<br>- Z max : 500<br>- Model : <br>- Default Model : False<br><br>{'Mode': 2, 'Sigma': 1.0, 'Theta': 0.0, 'Z': False, 'Z max': 500, 'Model': '', 'Default Model': False}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [spline-fit]</summary>
      <pre>- Activate : True<br>- Sensor : 1<br>- Variance Map : <br>- File : <br><br>{'Sensor': 1, 'Variance Map': '', 'File': ''}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [beads]</summary>
      <pre>- Activate : True<br>- Max Distance : 2<br><br>{'Max Distance': 2}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [tracking]</summary>
      <pre>- Activate : True<br>- Max Distance : 2<br><br>{'Max Distance': 2}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [blinking]</summary>
      <pre>- Activate : True<br>- Mode : 1<br>- Max Duration : 1<br>- Max Distance : 1.0<br><br>{'Mode': 1, 'Max Duration': 1, 'Max Distance': 1.0}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [track-analysis]</summary>
      <pre>- Activate : True<br>- Fit Length : 3<br>- Last to Exclude : 0<br>- 3D : False<br><br>{'Fit Length': 3, 'Last to Exclude': 0, '3D': False}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [gallery]</summary>
      <pre>- Activate : True<br>- ROI Size : 11<br>- ROIs Per Line : 30<br><br>{'ROI Size': 11, 'ROIs Per Line': 30}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [graph-display]</summary>
      <pre>- Activate : True<br>- Limits : False<br>- Sigma : False<br>- Gauss : False<br>- Gauss Mix : False<br>- KDE : False<br>- Poiss : False<br>- Exp : False<br>- Cumul : False<br>- Log Scale : False<br>- Count : False<br>- Bins : 0<br><br>{'Limits': False, 'Sigma': False, 'Gauss': False, 'Gauss Mix': False, 'KDE': False, 'Poiss': False, 'Exp': False, 'Cumul': False, 'Log Scale': False, 'Count': False, 'Bins': 0}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [hr-gaussian]</summary>
      <pre>- Activate : True<br>- Intensity : 10<br>- Fixed Intensity : False<br>- Shape : 0<br>- Size : 1<br><br>{'Intensity': 10, 'Fixed Intensity': False, 'Shape': 0, 'Size': 1}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [hr-3d]</summary>
      <pre>- Activate : True<br>- Z Step : 10<br>- Axis : 1<br>- Frames : 36<br><br>{'Z Step': 10, 'Axis': 1, 'Frames': 36}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [hr-track-stack]</summary>
      <pre>- Activate : True<br>- Head : 5<br>- Width : 1<br>- Length : -1<br>- Fade : 0<br>- Map : 0<br>- Background : True<br>- Upscale : 0<br><br>{'Head': 5, 'Width': 1, 'Length': -1, 'Fade': 0, 'Map': 0, 'Background': True, 'Upscale': 0}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Group Contract [visualization-3d]</summary>
      <pre>- Activate : True<br>- Point Size : 2<br>- Pixel Size : 160<br>- XY Scale : 1.0<br>- Z Scale : 1.0<br>- Remove Outliers : False<br><br>{'Point Size': 2, 'Pixel Size': 160, 'XY Scale': 1.0, 'Z Scale': 1.0, 'Remove Outliers': False}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Batch</summary>
      <pre>- Activate : True<br>- Files : -1<br>- Mode : 0<br><br>{'Files': -1, 'Mode': 0}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Localization</summary>
      <pre>- Activate : True<br>- Preview : True<br>- Threshold : 90.0<br>- Auto Threshold : True<br>- ROI Shape : 0<br>- ROI Radius : 3<br>- Watershed : True<br>- Fit : 0<br>- Gaussian Fit :<br>  - Activate : True<br>  - Mode : 0<br>  - Sigma : 1.0<br>  - Theta : 0.0<br>  - Z : False<br>  - Z max : 500<br>  - Model : <br>  - Default Model : False<br>- Spline Fit :<br>  - Activate : True<br>  - Sensor : 0<br>  - Variance Map : <br>  - File : <br><br>{'Preview': True, 'Threshold': 90.0, 'Auto Threshold': True, 'ROI Shape': 0, 'ROI Radius': 3, 'Watershed': True, 'Fit': 0, 'Gaussian Fit Mode': 0, 'Gaussian Fit Sigma': 1.0, 'Gaussian Fit Theta': 0.0, 'Gaussian Fit Z': False, 'Gaussian Fit Z max': 500, 'Gaussian Fit Model': '', 'Gaussian Fit Default Model': False, 'Spline Fit Sensor': 0, 'Spline Fit Variance Map': '', 'Spline Fit File': ''}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Filters</summary>
      <pre>- Activate : True<br>- Save : True<br>- Plane : Deactivate [1, 100000]<br>- ROI : 1<br>- Localization :<br>  - Activate : True<br>  - Z : Deactivate [-2000, 2000]<br>  - Intensity : Deactivate [0, 10000000]<br>  - Sigma X : Deactivate [0, 10]<br>  - Sigma Y : Deactivate [0, 10]<br>  - Circularity : Deactivate [0, 1.0]<br>  - Theta : Deactivate [-90, 90]<br>  - XY Quality : Deactivate [0, 1.0]<br>  - Z Quality : Deactivate [0, 1.0]<br>- Tracks :<br>  - Activate : True<br>  - Track : <br>  - Length : Deactivate [1, 100000]<br>  - ROI Time : Deactivate [0, 100]<br>  - Instant D : Deactivate [-5, 5]<br>  - D Coeff : Deactivate [-5, 5]<br>  - Alpha : Deactivate [-10, 10]<br>  - Speed : Deactivate [0, 1.0]<br>  - Confinement : Deactivate [-10, 10]<br><br>{'Save': True, 'Plane': [1, 100000], 'ROI': 1, 'Localization Z': [-2000, 2000], 'Localization Intensity': [0, 10000000], 'Localization Sigma X': [0, 10], 'Localization Sigma Y': [0, 10], 'Localization Circularity': [0, 1.0], 'Localization Theta': [-90, 90], 'Localization XY Quality': [0, 1.0], 'Localization Z Quality': [0, 1.0], 'Tracks Track': '', 'Tracks Length': [1, 100000], 'Tracks ROI Time': [0, 100], 'Tracks Instant D': [-5, 5], 'Tracks D Coeff': [-5, 5], 'Tracks Alpha': [-10, 10], 'Tracks Speed': [0, 1.0], 'Tracks Confinement': [-10, 10]}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Filters L</summary>
      <pre>- Activate : True<br>- Z : Deactivate [2, 9]<br>- Intensity : Deactivate [0, 10000000]<br>- Sigma X : Deactivate [0, 10]<br>- Sigma Y : Deactivate [0, 10]<br>- Circularity : Deactivate [0, 1.0]<br>- Theta : Deactivate [-90, 90]<br>- XY Quality : Deactivate [0, 1.0]<br>- Z Quality : Deactivate [0, 1.0]<br><br>{'Z': [2, 9], 'Intensity': [0, 10000000], 'Sigma X': [0, 10], 'Sigma Y': [0, 10], 'Circularity': [0, 1.0], 'Theta': [-90, 90], 'XY Quality': [0, 1.0], 'Z Quality': [0, 1.0]}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Filters T</summary>
      <pre>- Activate : True<br>- Track : 1;3-4<br>- Length : Deactivate [1, 100000]<br>- ROI Time : Deactivate [0, 100]<br>- Instant D : Deactivate [-5, 5]<br>- D Coeff : Deactivate [-5, 5]<br>- Alpha : Deactivate [-10, 10]<br>- Speed : Deactivate [0, 1.0]<br>- Confinement : Deactivate [-10, 10]<br><br>{'Track': '1;3-4', 'Length': [1, 100000], 'ROI Time': [0, 100], 'Instant D': [-5, 5], 'D Coeff': [-5, 5], 'Alpha': [-10, 10], 'Speed': [0, 1.0], 'Confinement': [-10, 10]}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Graph</summary>
      <pre>- Activate : True<br>- Mode : 1<br>- Type : 0<br>- Source : 0<br>- Source B : 0<br>- MSD Lag : 1<br>- Display :<br>  - Activate : True<br>  - Limits : False<br>  - Sigma : False<br>  - Gauss : False<br>  - Gauss Mix : False<br>  - KDE : False<br>  - Poiss : False<br>  - Exp : False<br>  - Cumul : False<br>  - Log Scale : False<br>  - Count : False<br>  - Bins : 0<br><br>{'Mode': 1, 'Type': 0, 'Source': 0, 'Source B': 0, 'MSD Lag': 1, 'Display Limits': False, 'Display Sigma': False, 'Display Gauss': False, 'Display Gauss Mix': False, 'Display KDE': False, 'Display Poiss': False, 'Display Exp': False, 'Display Cumul': False, 'Display Log Scale': False, 'Display Count': False, 'Display Bins': 0}</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Hr</summary>
      <pre>- Activate : True<br>- Dimension : 1<br>- Type : 0<br>- Source : 0<br>- Scaling : 1<br>- Color mode : 0<br>- Background : 0<br>- Ratio : 4<br>- Crop : True<br>- Remove Beads : True<br>- Drift Correction : True<br>- Gaussian :<br>  - Activate : False<br>  - Intensity : 100<br>  - Fixed Intensity : False<br>  - Shape : 0<br>  - Size : 1<br>- 3D :<br>  - Activate : True<br>  - Z Step : 20<br>  - Axis : 1<br>  - Frames : 36<br>- T-Stack :<br>  - Activate : True<br>  - Head : 1<br>  - Width : 1<br>  - Length : -1<br>  - Fade : 0<br>  - Map : 0<br>  - Background : True<br>  - Upscale : 0<br><br>{'Dimension': 1, 'Type': 0, 'Source': 0, 'Scaling': 1, 'Color mode': 0, 'Background': 0, 'Ratio': 4, 'Crop': True, 'Remove Beads': True, 'Drift Correction': True, 'Gaussian Intensity': 100, 'Gaussian Fixed Intensity': False, 'Gaussian Shape': 0, 'Gaussian Size': 1, '3D Z Step': 20, '3D Axis': 1, '3D Frames': 36, 'T-Stack Head': 1, 'T-Stack Width': 1, 'T-Stack Length': -1, 'T-Stack Fade': 0, 'T-Stack Map': 0, 'T-Stack Background': True, 'T-Stack Upscale': 0}</pre>
   </details>

Settings Roimanager
^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Layer</td><td>✅</td><td>3.46s</td></tr>
   <tr><td>Rois</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Set Xy Roi</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update From Layer Mismatched Lengths — 4 cas</button></td><td>✅ 4/4</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[missing-data-main-layer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-data-hr-layer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-type-main-layer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-type-hr-layer]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Update Main</td><td>✅</td><td>1.00s</td></tr>
   <tr><td>Update Hr</td><td>✅</td><td>23ms</td></tr>
   <tr><td>Update Roi Selection</td><td>✅</td><td>14ms</td></tr>
   <tr><td>Dict</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Roi Limits</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Limits — 4 cas</button></td><td>✅ 4/4</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[outside]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[crossing]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[not-fully-inside]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[fully-inside]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Hr Data Intersection — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[image-edge]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[disjoint]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Hr Box</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Data Box — 4 cas</button></td><td>✅ 4/4</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[spots]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[fixed-size]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[isotropic]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[anisotropic]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Data Box Reset — 4 cas</button></td><td>✅ 4/4</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[disabled]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[empty-data]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[nonfinite-data]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing-column]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Data Box Invalid Gaussian — 10 cas</button></td><td>✅ 10/10</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[missing-sigma-x]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[missing-sigma-y]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[nan-sigma]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[infinite-sigma]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[nan-size]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[infinite-size]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[zero-size]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[negative-size]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[zero-mean-sigma]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[negative-max-sigma]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Data Box Intersection And Reset</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Filtering Dataframe</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Filtering Dataframe Concave Cross</td><td>✅</td><td>4ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Filtering Dataframe</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">ROI type 'line' does not define an area compatible with strict filtering.</span><span style="font-weight: bold"></span></pre>
   </details>

Settings Settings
^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Settings</td><td>✅</td><td>40ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Settings Batch Filter Limits — 4 cas</button></td><td>✅ 4/4</td><td>69ms</td></tr>
   <tr class="test-variant"><td>[first-stack]</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-variant"><td>[selected-stack]</td><td>✅</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[separate-files-max]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[all-in-one]</td><td>✅</td><td>6ms</td></tr>
   <tr><td>Settings Batch Filter Limits After List Change</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Settings Batch Reuses Tif Metadata</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Global Reset Notifies Once</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Settings Group Getter — 11 cas</button></td><td>✅ 11/11</td><td>159ms</td></tr>
   <tr class="test-variant"><td>[batch]</td><td>✅</td><td>108ms</td></tr>
   <tr class="test-variant"><td>[calibration]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[localization]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[beads]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[tracking]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[blinking]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[track-analysis]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[gallery]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[graph]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[high-resolution]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[filters]</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Settings Signal</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Cross Group Cascade Notifies Once</td><td>✅</td><td>5ms</td></tr>
   </tbody>
   </table>

Settings Types
^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Base Setting</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Base Check Setting — 4 cas</button></td><td>✅ 4/4</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[integer]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[integer-selection]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[float-range]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[integer-range]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Base Ui — 2 cas</button></td><td>✅ 2/2</td><td>106ms</td></tr>
   <tr class="test-variant"><td>[with-label]</td><td>✅</td><td>103ms</td></tr>
   <tr class="test-variant"><td>[no-label]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Spin Int</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Spin Float</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Check Box</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Combo</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Color Map</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Color Map Picker Replaces Temporary Entry</td><td>✅</td><td>21ms</td></tr>
   <tr><td>Color Map Rejects Invalid Custom Color</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Color Map Picker Cancel</td><td>✅</td><td>125ms</td></tr>
   <tr><td>Color Map Updates Picker Without Button</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Color Map Get Lut — 3 cas</button></td><td>✅ 3/3</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[default-uint16]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[zero]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[custom-uint8]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Color Map Get Lut Rejects Negative Maximum</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Browse File</td><td>✅</td><td>118ms</td></tr>
   <tr><td>File List</td><td>✅</td><td>14ms</td></tr>
   <tr><td>File List Adds Sorted Batch Without Reordering Existing Items</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">File List Emits Final Selection Once — 2 cas</button></td><td>✅ 2/2</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[dialog]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[paths]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>File List Add Files Syncs Views</td><td>✅</td><td>102ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">File List Add Files Ignores Invalid Paths — 3 cas</button></td><td>✅ 3/3</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[empty]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[directory]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[missing]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Check Int</td><td>✅</td><td>112ms</td></tr>
   <tr><td>Check Range Int</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Check Range Float</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Int Selection Validator — 4 cas</button></td><td>✅ 4/4</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[empty-selection]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[whitespace]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[integer-ranges]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[invalid-character]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Int Selection Validator Parse Error</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Check Int Selection</td><td>✅</td><td>105ms</td></tr>
   <tr><td>Button</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Button Group</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Sync</td><td>✅</td><td>10ms</td></tr>
   </tbody>
   </table>

Settings Types Signal
^^^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Connect And Emit Direct</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Group Notification Follows Regular Callbacks</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Disconnect</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Disconnect Unavailable Signal — 4 cas</button></td><td>✅ 4/4</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[already-disconnected-single-slot]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[already-disconnected-all-slots]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[destroyed-object-single-slot]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[destroyed-object-all-slots]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Worker Emits In Owner Thread In Order</td><td>✅</td><td>95ms</td></tr>
   <tr><td>Queued Emissions Respect New Block</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Blocked Returns Context Manager Instance</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Block Simple Coalescence Last Value — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[successive-values]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[repeated-overwrites]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Block Without Emits No Output</td><td>✅</td><td>1ms</td></tr>
   <tr><td>Nested Blocks Emit Once At Outer Exit</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Emit Default None Coalesced</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Block Flags Reset After Flush</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Block Without Emit</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Emit Direct After Previous Block</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Block End Without Active Context Keeps Signal Usable</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Worker Block Coalesces In Owner Thread — 2 cas</button></td><td>✅ 2/2</td><td>114ms</td></tr>
   <tr class="test-variant"><td>[emit-final]</td><td>✅</td><td>104ms</td></tr>
   <tr class="test-variant"><td>[discard]</td><td>✅</td><td>10ms</td></tr>
   </tbody>
   </table>

Tools Filedialog
^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Dialog Remembers Directory And Preserves It On Cancel — 4 cas</button></td><td>✅ 4/4</td><td>76ms</td></tr>
   <tr class="test-variant"><td>[single-file]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[multiple-files]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[directory]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[export]</td><td>✅</td><td>19ms</td></tr>
   <tr><td>Open And Export Directories Are Independent</td><td>✅</td><td>39ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Dialog Falls Back To Home — 3 cas</button></td><td>✅ 3/3</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[invalid-json]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[wrong-root]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[missing-directory]</td><td>✅</td><td>16ms</td></tr>
   <tr><td>Dialog Returns Selection When Preferences Cannot Be Saved</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Dialog Returns Selection When Preferences Cannot Be Saved</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to save file dialog preferences: [WinError 183] Impossible de créer un fichier déjà existant: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_dialog_returns_selection_0\\blocked'</span><span style="font-weight: bold"></span></pre>
   </details>

Tools Fileio
^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Add Extension — 6 cas</button></td><td>✅ 6/6</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[existing-extension]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[no-extension]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[multiple-dots]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[with-directories]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[extension-already-present]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[extension-with-dot]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Add Suffix — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[with-extension]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[no-extension]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Timestamp For Files — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[with-time]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[date-only]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Last File — 2 cas</button></td><td>✅ 2/2</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[alphabetical-order]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[modification-time]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Last File Not Found — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[missing-directory]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[no-match]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Get Last File Io Error — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[directory-unreadable]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[file-disappeared]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Extract Suffix — 5 cas</button></td><td>✅ 5/5</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[empty-name]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[no-extension]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[no-suffix]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[single-suffix]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[last-suffix]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Cleanup Process — 4 cas</button></td><td>✅ 4/4</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[empty-directory]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[administrative-files-only]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[result-still-present]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[other-timestamp-preserved]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Cleanup Process Missing Folder</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Cleanup Process Delete Error</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Load Dll</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Load Dll Missing</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Json Roundtrip</td><td>✅</td><td>23ms</td></tr>
   <tr><td>Open Json Bad File</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tif Roundtrip — 2 cas</button></td><td>✅ 2/2</td><td>59ms</td></tr>
   <tr class="test-variant"><td>[stack]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[2d-image]</td><td>✅</td><td>26ms</td></tr>
   <tr><td>Save Tif Rgb</td><td>✅</td><td>53ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Save Tif Bad Stack — 4 cas</button></td><td>✅ 4/4</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[1d-array]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[5d-array]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[two-channels]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[four-channels]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Read Tif Shape — 2 cas</button></td><td>✅ 2/2</td><td>45ms</td></tr>
   <tr class="test-variant"><td>[single-image]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[stack]</td><td>✅</td><td>27ms</td></tr>
   <tr><td>Read Tif Shape Single Image</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Open Tif Supports Stack Extensions — 4 cas</button></td><td>✅ 4/4</td><td>30ms</td></tr>
   <tr class="test-variant"><td>[tif]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[tiff]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[stk]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[uppercase-stk]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Open Tif</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Tif Read Errors — 4 cas</button></td><td>✅ 4/4</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[shape-missing-file]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[shape-invalid-dimensions]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[pixels-missing-file]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[pixels-invalid-dimensions]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Save Png — 3 cas</button></td><td>✅ 3/3</td><td>35ms</td></tr>
   <tr class="test-variant"><td>[normalization]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[no-normalization]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[black-image]</td><td>✅</td><td>12ms</td></tr>
   <tr><td>Save Png Color</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Save Png Bad Sample</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Open Calibration Mat</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Open Calibration Mat Bad File</td><td>✅</td><td>2ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Load Dll Missing</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to load the DLL 'PALMTracer_File.dll':<br>	Could not find module 'C:\Git\palm-tracer\palm_tracer\DLL\PALMTracer_File.dll' (or one of its dependencies). Try using the full path with constructor syntax.</span><span style="font-weight: bold"></span></pre>
   </details>

Tools Filemigrator
^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Open</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Open Invalid — 3 cas</button></td><td>✅ 3/3</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[directory-without-results]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[file-instead-of-directory]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[missing-directory]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Analyze</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Migrate</td><td>✅</td><td>93ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Operation Without Directory — 2 cas</button></td><td>✅ 2/2</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[analyze]</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-variant"><td>[migrate]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Update Meta</td><td>✅</td><td>4ms</td></tr>
   <tr><td>Open Old File</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Open Old File Invalid — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[directory-instead-of-file]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[invalid-content]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Open Old Irregular File</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Open Old Irregular File Invalid — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[directory-instead-of-file]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[invalid-content]</td><td>✅</td><td>3ms</td></tr>
   <tr><td>Column Migrator</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Migrate Axial Coordinates — 2 cas</button></td><td>✅ 2/2</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[legacy-micrometers]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[nanometers]</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Analyze</summary>
      <pre>.</pre>
   </details>

Tools Logger
^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Logger</td><td>✅</td><td>7ms</td></tr>
   <tr><td>Logger Reopen</td><td>✅</td><td>20ms</td></tr>
   <tr><td>Logger Open Error</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Logger Close Error — 3 cas</button></td><td>✅ 3/3</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[write-failed]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[flush-failed]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[close-failed]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Logger Bad Use</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Logger Add Error — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[write-failed]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[flush-failed]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Logger With Use</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

Tools Ui
^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Add Setting Row</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Init Layout</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Make Container — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[tab]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[group]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Make Info Grid — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[no-units]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[with-units-and-tooltips]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Make File Info Group</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Make Path Label</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Path Label — 2 cas</button></td><td>✅ 2/2</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[string]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[path-object]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Make Vertical Scroll</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Make Separator — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[vertical]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[horizontal]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Make Spin — 4 cas</button></td><td>✅ 4/4</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[integer-with-buttons]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[integer-without-buttons]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[decimal-with-buttons]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[decimal-without-buttons]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Set Spin Buttons — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[integer]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[decimal]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Sync Button Group</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Sync Spin</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Spin Limits — 4 cas</button></td><td>✅ 4/4</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[no-change]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minimum-only]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[maximum-only]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[both-bounds]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Print Message — 3 cas</button></td><td>✅ 3/3</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[error]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[warning]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[success]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Format Number — 13 cas</button></td><td>✅ 13/13</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[zero]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[small-integer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[large-integer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[negative-integer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[numpy-integer]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[numpy-uint64]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[decimal-point]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[negative-decimal]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[numpy-float]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[float-count]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[rounding-across-thousand]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[nan]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[infinity]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Format Time — 4 cas</button></td><td>✅ 4/4</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[zero-duration]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[seconds]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[minute-boundary]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[hours-minutes-seconds]</td><td>✅</td><td>2ms</td></tr>
   </tbody>
   </table>

Ui Alignment
^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Widget Creation</td><td>✅</td><td>84ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Alignment Drop Loads Inputs — 5 cas</button></td><td>✅ 5/5</td><td>145ms</td></tr>
   <tr class="test-variant"><td>[single-stack]</td><td>✅</td><td>42ms</td></tr>
   <tr class="test-variant"><td>[single-csv]</td><td>✅</td><td>33ms</td></tr>
   <tr class="test-variant"><td>[stack-and-csv]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[csv-and-stack]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[legacy-text]</td><td>✅</td><td>36ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Alignment Drop Rejects Ambiguous Batch — 4 cas</button></td><td>✅ 4/4</td><td>47ms</td></tr>
   <tr class="test-variant"><td>[two-stacks]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-variant"><td>[two-coefficient-files]</td><td>✅</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[three-files]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[unsupported-file]</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Bad Load Tif</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Bad Compute</td><td>✅</td><td>8ms</td></tr>
   <tr><td>Compute</td><td>✅</td><td>11ms</td></tr>
   <tr><td>Bad Load Coef</td><td>✅</td><td>59ms</td></tr>
   <tr><td>Bad Align</td><td>✅</td><td>11ms</td></tr>
   <tr><td>Align</td><td>✅</td><td>36ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Loads Inputs [single-stack]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu0/stack.STK.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">TIFF loaded successfully. Shape=(2, 4, 5), dtype=uint16</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Loads Inputs [single-csv]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu1/coefficients.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Coefficients loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Loads Inputs [stack-and-csv]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu2/stack.STK.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">TIFF loaded successfully. Shape=(2, 4, 5), dtype=uint16</span><span style="font-weight: bold"></span><br>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu2/coefficients.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Coefficients loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Loads Inputs [csv-and-stack]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu3/stack.STK.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">TIFF loaded successfully. Shape=(2, 4, 5), dtype=uint16</span><span style="font-weight: bold"></span><br>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu3/coefficients.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Coefficients loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Loads Inputs [legacy-text]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_alignment_drop_loads_inpu4/coefficients.txt.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Coefficients loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Rejects Ambiguous Batch [two-stacks]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Drop one stack, one coefficient file, or one of each.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Rejects Ambiguous Batch [two-coefficient-files]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Drop one stack, one coefficient file, or one of each.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Alignment Drop Rejects Ambiguous Batch [three-files]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Drop one stack, one coefficient file, or one of each.</span><span style="font-weight: bold"></span></pre>
   </details>

Ui Astigmatism3D
^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Widget Creation</td><td>✅</td><td>282ms</td></tr>
   <tr><td>Sync Spin</td><td>✅</td><td>72ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Sanity Check Filters Z Limits — 2 cas</button></td><td>✅ 2/2</td><td>117ms</td></tr>
   <tr class="test-variant"><td>[small-range]</td><td>✅</td><td>60ms</td></tr>
   <tr class="test-variant"><td>[large-range]</td><td>✅</td><td>57ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Sanity Check Without Valid Points — 2 cas</button></td><td>✅ 2/2</td><td>130ms</td></tr>
   <tr class="test-variant"><td>[empty-data]</td><td>✅</td><td>73ms</td></tr>
   <tr class="test-variant"><td>[all-excluded]</td><td>✅</td><td>57ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Plot Modes — 3 cas</button></td><td>✅ 3/3</td><td>215ms</td></tr>
   <tr class="test-variant"><td>[cross-section]</td><td>✅</td><td>67ms</td></tr>
   <tr class="test-variant"><td>[slope]</td><td>✅</td><td>68ms</td></tr>
   <tr class="test-variant"><td>[sigma-curves]</td><td>✅</td><td>80ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism Drop Reports Csv Read Error — 2 cas</button></td><td>✅ 2/2</td><td>91ms</td></tr>
   <tr class="test-variant"><td>[read-error]</td><td>✅</td><td>54ms</td></tr>
   <tr class="test-variant"><td>[parse-error]</td><td>✅</td><td>37ms</td></tr>
   <tr><td>Astigmatism Drop Rejects Unrecognized Csv</td><td>✅</td><td>43ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism Drop Recognizes Csv Content — 4 cas</button></td><td>✅ 4/4</td><td>255ms</td></tr>
   <tr class="test-variant"><td>[localizations-calibration-tab]</td><td>✅</td><td>61ms</td></tr>
   <tr class="test-variant"><td>[localizations-estimation-tab]</td><td>✅</td><td>49ms</td></tr>
   <tr class="test-variant"><td>[model-calibration-tab]</td><td>✅</td><td>81ms</td></tr>
   <tr class="test-variant"><td>[model-estimation-tab]</td><td>✅</td><td>65ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Astigmatism Estimation Reload Preserves Model — 2 cas</button></td><td>✅ 2/2</td><td>114ms</td></tr>
   <tr class="test-variant"><td>[reload-from-button]</td><td>✅</td><td>61ms</td></tr>
   <tr class="test-variant"><td>[reload-from-drop]</td><td>✅</td><td>52ms</td></tr>
   <tr><td>Check Loc</td><td>✅</td><td>103ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Bad Load Loc — 2 cas</button></td><td>✅ 2/2</td><td>132ms</td></tr>
   <tr class="test-variant"><td>[calibration-tab]</td><td>✅</td><td>73ms</td></tr>
   <tr class="test-variant"><td>[estimation-tab]</td><td>✅</td><td>59ms</td></tr>
   <tr><td>Estimation Load Does Not Calibrate</td><td>✅</td><td>142ms</td></tr>
   <tr><td>Bad Load Model</td><td>✅</td><td>58ms</td></tr>
   <tr><td>Compute Without Calibration Data</td><td>✅</td><td>75ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Compute On Localization Load — 5 cas</button></td><td>✅ 5/5</td><td>768ms</td></tr>
   <tr class="test-variant"><td>[original-z]</td><td>✅</td><td>214ms</td></tr>
   <tr class="test-variant"><td>[mean-beads]</td><td>✅</td><td>157ms</td></tr>
   <tr class="test-variant"><td>[single-bead]</td><td>✅</td><td>152ms</td></tr>
   <tr class="test-variant"><td>[plane-z-flipped]</td><td>✅</td><td>120ms</td></tr>
   <tr class="test-variant"><td>[uncentered]</td><td>✅</td><td>125ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Compute On Parameter Change — 9 cas</button></td><td>✅ 9/9</td><td>2.08s</td></tr>
   <tr class="test-variant"><td>[pixel-size]</td><td>✅</td><td>154ms</td></tr>
   <tr class="test-variant"><td>[z-limit]</td><td>✅</td><td>219ms</td></tr>
   <tr class="test-variant"><td>[plane-interval]</td><td>✅</td><td>207ms</td></tr>
   <tr class="test-variant"><td>[z-from-plane]</td><td>✅</td><td>205ms</td></tr>
   <tr class="test-variant"><td>[center-z]</td><td>✅</td><td>417ms</td></tr>
   <tr class="test-variant"><td>[flip-z]</td><td>✅</td><td>221ms</td></tr>
   <tr class="test-variant"><td>[one-bead]</td><td>✅</td><td>233ms</td></tr>
   <tr class="test-variant"><td>[synced-pixel-size]</td><td>✅</td><td>204ms</td></tr>
   <tr class="test-variant"><td>[synced-z-limit]</td><td>✅</td><td>220ms</td></tr>
   <tr><td>Compute Reuses Original Z</td><td>✅</td><td>333ms</td></tr>
   <tr><td>Compute User Backup Unavailable</td><td>✅</td><td>99ms</td></tr>
   <tr><td>Compute Remove Multi</td><td>✅</td><td>140ms</td></tr>
   <tr><td>Compute Missing Plane</td><td>✅</td><td>108ms</td></tr>
   <tr><td>Compute Missing Plane With Option Enabled</td><td>✅</td><td>87ms</td></tr>
   <tr><td>Compute Bad Model</td><td>✅</td><td>131ms</td></tr>
   <tr><td>Set Default Model Without Model</td><td>✅</td><td>50ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Set Default Model — 2 cas</button></td><td>✅ 2/2</td><td>352ms</td></tr>
   <tr class="test-variant"><td>[enable-after-model]</td><td>✅</td><td>200ms</td></tr>
   <tr class="test-variant"><td>[enable-before-model]</td><td>✅</td><td>153ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Estimate Default Model — 4 cas</button></td><td>✅ 4/4</td><td>268ms</td></tr>
   <tr class="test-variant"><td>[valid-default]</td><td>✅</td><td>96ms</td></tr>
   <tr class="test-variant"><td>[missing-default]</td><td>✅</td><td>56ms</td></tr>
   <tr class="test-variant"><td>[invalid-default]</td><td>✅</td><td>56ms</td></tr>
   <tr class="test-variant"><td>[unreadable-default]</td><td>✅</td><td>60ms</td></tr>
   <tr><td>Bad Estimate</td><td>✅</td><td>64ms</td></tr>
   <tr><td>Estimate</td><td>✅</td><td>101ms</td></tr>
   <tr><td>Estimate Backup</td><td>✅</td><td>111ms</td></tr>
   <tr><td>Download</td><td>✅</td><td>75ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Astigmatism Drop Recognizes Csv Content [localizations-calibration-tab]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_astigmatism_drop_recogniz0/arbitrary-name.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 2 points and 3 columns.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No 'Plane' Column in file. 'Get Z from plane' and 'Only one bead' options can't be used.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Astigmatism Drop Recognizes Csv Content [localizations-estimation-tab]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_astigmatism_drop_recogniz1/arbitrary-name.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 2 points and 3 columns.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Astigmatism Drop Recognizes Csv Content [model-calibration-tab]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_astigmatism_drop_recogniz2/arbitrary-name.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Astigmatism Drop Recognizes Csv Content [model-estimation-tab]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_astigmatism_drop_recogniz3/arbitrary-name.CSV.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Astigmatism Estimation Reload Preserves Model [reload-from-button]</summary>
      <pre>Selected file: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_astigmatism_estimation_re0\localizations.csv.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 1 points and 3 columns.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Astigmatism Estimation Reload Preserves Model [reload-from-drop]</summary>
      <pre>Selected file: C:/Users/tmonseigne/AppData/Local/Temp/pytest-of-tmonseigne/pytest-293/test_astigmatism_estimation_re1/localizations.csv.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 1 points and 3 columns.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Compute Reuses Original Z</summary>
      <pre>Selected file: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_compute_reuses_original_z0\astigmatism_3d_calibration.csv.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 94 points and 11 columns.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">There are 47 planes and 2 beads in file.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X  260.69965  463.676684 -1.387960  0.036697  695.394752<br>Y -217.99652  352.659450  0.704618 -0.283028  708.933429<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X  260.69965  463.676684 -1.387960  0.036697  695.394752<br>Y -217.99652  352.659450  0.704618 -0.283028  708.933429<br>Average model:<br>          Z0           W        C3        C4           A<br>X  260.69965  463.676684 -1.387960  0.036697  695.394752<br>Y -217.99652  352.659450  0.704618 -0.283028  708.933429<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  695.394752<br>Y  217.99652  352.659450 -0.704618 -0.283028  708.933429<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  695.394752<br>Y  217.99652  352.659450 -0.704618 -0.283028  708.933429<br>Average model:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  695.394752<br>Y  217.99652  352.659450 -0.704618 -0.283028  708.933429<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  730.164489<br>Y  217.99652  352.659450 -0.704618 -0.283028  744.380101<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  730.164489<br>Y  217.99652  352.659450 -0.704618 -0.283028  744.380101<br>Average model:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  730.164489<br>Y  217.99652  352.659450 -0.704618 -0.283028  744.380101<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  695.394752<br>Y  217.99652  352.659450 -0.704618 -0.283028  708.933429<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  695.394752<br>Y  217.99652  352.659450 -0.704618 -0.283028  708.933429<br>Average model:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  695.394752<br>Y  217.99652  352.659450 -0.704618 -0.283028  708.933429<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X  260.69965  463.676684 -1.387960  0.036697  695.394752<br>Y -217.99652  352.659450  0.704618 -0.283028  708.933429<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X  260.69965  463.676684 -1.387960  0.036697  695.394752<br>Y -217.99652  352.659450  0.704618 -0.283028  708.933429<br>Average model:<br>          Z0           W        C3        C4           A<br>X  260.69965  463.676684 -1.387960  0.036697  695.394752<br>Y -217.99652  352.659450  0.704618 -0.283028  708.933429<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Set Default Model [enable-after-model]</summary>
      <pre>Selected file: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_set_default_model_enable_0\astigmatism_3d_calibration.csv.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 94 points and 11 columns.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">There are 47 planes and 2 beads in file.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  556.315801<br>Y  217.99652  352.659450 -0.704618 -0.283028  567.146743<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  556.315801<br>Y  217.99652  352.659450 -0.704618 -0.283028  567.146743<br>Average model:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  556.315801<br>Y  217.99652  352.659450 -0.704618 -0.283028  567.146743<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Default model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>           Z0           W        C3        C4           A<br>X -391.049475  695.515027  1.387960  0.036697  556.315801<br>Y  326.994780  528.989175 -0.704618 -0.283028  567.146743<br>Model for bead 2:<br>           Z0           W        C3        C4           A<br>X -391.049475  695.515027  1.387960  0.036697  556.315801<br>Y  326.994780  528.989175 -0.704618 -0.283028  567.146743<br>Average model:<br>           Z0           W        C3        C4           A<br>X -391.049475  695.515027  1.387960  0.036697  556.315801<br>Y  326.994780  528.989175 -0.704618 -0.283028  567.146743<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Default model saved successfully.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>           Z0           W        C3        C4           A<br>X -521.399300  927.353369  1.387960  0.036697  556.315801<br>Y  435.993039  705.318900 -0.704618 -0.283028  567.146743<br>Model for bead 2:<br>           Z0           W        C3        C4           A<br>X -521.399300  927.353369  1.387960  0.036697  556.315801<br>Y  435.993039  705.318900 -0.704618 -0.283028  567.146743<br>Average model:<br>           Z0           W        C3        C4           A<br>X -521.399300  927.353369  1.387960  0.036697  556.315801<br>Y  435.993039  705.318900 -0.704618 -0.283028  567.146743<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Set Default Model [enable-before-model]</summary>
      <pre>Selected file: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_set_default_model_enable_1\astigmatism_3d_calibration.csv.<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">CSV loaded successfully with 94 points and 11 columns.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">There are 47 planes and 2 beads in file.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  556.315801<br>Y  217.99652  352.659450 -0.704618 -0.283028  567.146743<br>Model for bead 2:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  556.315801<br>Y  217.99652  352.659450 -0.704618 -0.283028  567.146743<br>Average model:<br>          Z0           W        C3        C4           A<br>X -260.69965  463.676684  1.387960  0.036697  556.315801<br>Y  217.99652  352.659450 -0.704618 -0.283028  567.146743<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Default model saved successfully.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>           Z0           W        C3        C4           A<br>X -391.049475  695.515027  1.387960  0.036697  556.315801<br>Y  326.994780  528.989175 -0.704618 -0.283028  567.146743<br>Model for bead 2:<br>           Z0           W        C3        C4           A<br>X -391.049475  695.515027  1.387960  0.036697  556.315801<br>Y  326.994780  528.989175 -0.704618 -0.283028  567.146743<br>Average model:<br>           Z0           W        C3        C4           A<br>X -391.049475  695.515027  1.387960  0.036697  556.315801<br>Y  326.994780  528.989175 -0.704618 -0.283028  567.146743<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Default model saved successfully.</span><span style="font-weight: bold"></span><br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span><br>Model for bead 1:<br>           Z0           W        C3        C4           A<br>X -521.399300  927.353369  1.387960  0.036697  556.315801<br>Y  435.993039  705.318900 -0.704618 -0.283028  567.146743<br>Model for bead 2:<br>           Z0           W        C3        C4           A<br>X -521.399300  927.353369  1.387960  0.036697  556.315801<br>Y  435.993039  705.318900 -0.704618 -0.283028  567.146743<br>Average model:<br>           Z0           W        C3        C4           A<br>X -521.399300  927.353369  1.387960  0.036697  556.315801<br>Y  435.993039  705.318900 -0.704618 -0.283028  567.146743<br><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Model saved successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Estimate Default Model [valid-default]</summary>
      <pre><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Localization file with estimation saved successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Estimate Default Model [missing-default]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Can't estimate without correct model file loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Estimate Default Model [invalid-default]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Can't estimate without correct model file loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Estimate Default Model [unreadable-default]</summary>
      <pre><span style="color: #aa0000"></span><span style="font-weight: bold; color: #aa0000">Unable to read the model file: Error tokenizing data. C error: EOF inside string starting at row 0.</span><span style="font-weight: bold"></span><br><span style="color: #aa0000"></span><span style="font-weight: bold; color: #aa0000">Unable to read the model file: Error tokenizing data. C error: EOF inside string starting at row 0.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Can't estimate without correct model file loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Download</summary>
      <pre>C:\Git\palm-tracer\tests\input\ref</pre>
   </details>

Ui Basenapari
^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Initialization Preserves References — 2 cas</button></td><td>✅ 2/2</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[new-instance]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[shared-instance]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Target Preserves Root Window — 2 cas</button></td><td>✅ 2/2</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[docked]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[floating]</td><td>✅</td><td>10ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Layer — 4 cas</button></td><td>✅ 4/4</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[preserve-hidden]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[preserve-visible]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-variant"><td>[force-visible]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[force-hidden]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Update Layer Restores Visibility On Error</td><td>✅</td><td>2ms</td></tr>
   </tbody>
   </table>

Ui Baseplotlywidget
^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Creation</td><td>✅</td><td>18ms</td></tr>
   <tr><td>Webengine Import Fallback</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Web Widget Without Engine — 6 cas</button></td><td>✅ 6/6</td><td>92ms</td></tr>
   <tr class="test-variant"><td>[load-page-webengine-disabled]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[load-page-text-view]</td><td>✅</td><td>15ms</td></tr>
   <tr class="test-variant"><td>[update-figure-webengine-disabled]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[update-figure-text-view]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[connect-signals-webengine-disabled]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[connect-signals-text-view]</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Load Plotly Page Missing Script</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Plotly — 2 cas</button></td><td>✅ 2/2</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[local-script]</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[missing-script]</td><td>✅</td><td>20ms</td></tr>
   <tr><td>Download Plotly</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Export Without Engine — 4 cas</button></td><td>✅ 4/4</td><td>58ms</td></tr>
   <tr class="test-variant"><td>[download-image-webengine-disabled]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[download-image-text-view]</td><td>✅</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[export-button-webengine-disabled]</td><td>✅</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[export-button-text-view]</td><td>✅</td><td>13ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Export Plotly — 6 cas</button></td><td>✅ 6/6</td><td>141ms</td></tr>
   <tr class="test-variant"><td>[png]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[svg]</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-variant"><td>[webp]</td><td>✅</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[html]</td><td>✅</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[pdf]</td><td>✅</td><td>22ms</td></tr>
   <tr class="test-variant"><td>[fallback-png]</td><td>✅</td><td>23ms</td></tr>
   <tr><td>Export Write Error</td><td>✅</td><td>24ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Close Web Widget — 2 cas</button></td><td>✅ 2/2</td><td>40ms</td></tr>
   <tr class="test-variant"><td>[missing-page]</td><td>✅</td><td>23ms</td></tr>
   <tr class="test-variant"><td>[existing-page]</td><td>✅</td><td>17ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Download Plotly</summary>
      <pre>C:\Git\palm-tracer\tests\output<br>C:\Git\palm-tracer\tests\output</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Export Plotly [png]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No figures to export.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Export Plotly [svg]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No figures to export.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Export Plotly [webp]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No figures to export.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Export Plotly [html]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No figures to export.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Export Plotly [pdf]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No figures to export.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Export Plotly [fallback-png]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No figures to export.</span><span style="font-weight: bold"></span></pre>
   </details>

Ui Basewidget
^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Standalone Window Lifetime — 2 cas</button></td><td>✅ 2/2</td><td>61ms</td></tr>
   <tr class="test-variant"><td>[default-size]</td><td>✅</td><td>44ms</td></tr>
   <tr class="test-variant"><td>[custom-size]</td><td>✅</td><td>16ms</td></tr>
   <tr><td>Processing Disables Widget And Ignores Relaunch</td><td>✅</td><td>27ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Processing Error Restores Widget — 3 cas</button></td><td>✅ 3/3</td><td>36ms</td></tr>
   <tr class="test-variant"><td>[start-failure]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[compute-failure]</td><td>✅</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[finalization-failure]</td><td>✅</td><td>15ms</td></tr>
   <tr><td>Processing Preserves Initial Disabled State</td><td>✅</td><td>17ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Notification Prints Once And Displays Level — 4 cas</button></td><td>✅ 4/4</td><td>28ms</td></tr>
   <tr class="test-variant"><td>[information]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[success]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[warning]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[error]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Notification Rejects Invalid Options — 2 cas</button></td><td>✅ 2/2</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[unknown-level]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[negative-duration]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Notification Is Delivered From Worker</td><td>✅</td><td>16ms</td></tr>
   <tr><td>Hidden Panel Only Prints Message</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Hiding Panel Cancels Notification</td><td>✅</td><td>7ms</td></tr>
   <tr><td>Show Notification Reuses Existing Widget</td><td>✅</td><td>18ms</td></tr>
   <tr><td>Resize Repositions Notification</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Always On Top Targets Only Independent Window — 4 cas</button></td><td>✅ 4/4</td><td>20ms</td></tr>
   <tr class="test-variant"><td>[standalone]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[embedded-widget]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[docked-panel]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[floating-panel]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Always On Top Preserves Window State — 2 cas</button></td><td>✅ 2/2</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[hidden-window]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[visible-window]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Context Menu Configures Always On Top — 2 cas</button></td><td>✅ 2/2</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[unchecked]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[checked]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Context Menu Is Disabled In Docked Panel</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Context Menu Preserves Excluded View</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Always On Top Ignores Unnecessary Change — 2 cas</button></td><td>✅ 2/2</td><td>9ms</td></tr>
   <tr class="test-variant"><td>[no-independent-window]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[already-pinned]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Reaches Handler From Whole Window — 8 cas</button></td><td>✅ 8/8</td><td>57ms</td></tr>
   <tr class="test-variant"><td>[whole-window-standalone]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[whole-window-embedded-window]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[whole-window-docked-panel]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[whole-window-floating-panel]</td><td>✅</td><td>12ms</td></tr>
   <tr class="test-variant"><td>[outside-panel-standalone]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[outside-panel-embedded-window]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[outside-panel-docked-panel]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[outside-panel-floating-panel]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Filter Restores Window After Hiding — 2 cas</button></td><td>✅ 2/2</td><td>10ms</td></tr>
   <tr class="test-variant"><td>[drops-disabled]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[drops-enabled]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Drop Requires Specialized Handler</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Filters Paths Before Dispatch — 6 cas</button></td><td>✅ 6/6</td><td>35ms</td></tr>
   <tr class="test-variant"><td>[tiff-stack]</td><td>✅</td><td>7ms</td></tr>
   <tr class="test-variant"><td>[uppercase-stk]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[unsupported-extension]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[directory-disabled]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[directory-enabled]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[mixed-invalid-batch]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Delivers Local Files Once — 8 cas</button></td><td>✅ 8/8</td><td>49ms</td></tr>
   <tr class="test-variant"><td>[single-file-root-window]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[single-file-child-widget]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[single-file-only-root-window]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[single-file-only-child-widget]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[multiple-files-root-window]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[multiple-files-child-widget]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[local-and-remote-root-window]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[local-and-remote-child-widget]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Rejects Invalid Files — 4 cas</button></td><td>✅ 4/4</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[multiple-files]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[local-and-remote]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[directory]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[missing-file]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Preserves Unrelated Events — 3 cas</button></td><td>✅ 3/3</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[other-window]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[remote-url]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[internal-text]</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Drop Preserves Reparented Receiver Before Filter Refresh</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Ignores Inactive Target — 3 cas</button></td><td>✅ 3/3</td><td>18ms</td></tr>
   <tr class="test-variant"><td>[hidden-window]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[deleted-window]</td><td>✅</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[non-widget-receiver]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Filter Handles Deleted Window — 2 cas</button></td><td>✅ 2/2</td><td>11ms</td></tr>
   <tr class="test-variant"><td>[hide-after-destruction]</td><td>✅</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[show-after-destruction]</td><td>✅</td><td>5ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Notification Is Delivered From Worker</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Message du worker</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Hiding Panel Cancels Notification</summary>
      <pre>Ancien message</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Show Notification Reuses Existing Widget</summary>
      <pre>Premier message<br><span style="color: #aa0000"></span><span style="font-weight: bold; color: #aa0000">Message suivant</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Resize Repositions Notification</summary>
      <pre>Message</pre>
   </details>

Ui Filemigrator
^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Widget Creation</td><td>✅</td><td>7ms</td></tr>
   <tr><td>Migrator Drop Rejects File</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Migrator Drop Analyzes Folder Without Migrating</td><td>✅</td><td>20ms</td></tr>
   <tr><td>Bad Load</td><td>✅</td><td>10ms</td></tr>
   <tr><td>Migrate</td><td>✅</td><td>30ms</td></tr>
   <tr><td>Migrate Error</td><td>✅</td><td>6ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Migrator Drop Analyzes Folder Without Migrating</summary>
      <pre><span style="color: #00aa00"></span><span style="font-weight: bold; color: #00aa00">Folder loaded successfully.</span><span style="font-weight: bold"></span></pre>
   </details>

Ui Graphviewer
^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Widget Creation</td><td>✅</td><td>89ms</td></tr>
   <tr><td>Results Status Automatic Update</td><td>✅</td><td>107ms</td></tr>
   <tr><td>Widget Double Creation</td><td>✅</td><td>176ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Stack Drop Loads Latest Results And Redraws — 4 cas</button></td><td>✅ 4/4</td><td>262ms</td></tr>
   <tr class="test-variant"><td>[window]</td><td>✅</td><td>74ms</td></tr>
   <tr class="test-variant"><td>[action-button]</td><td>✅</td><td>63ms</td></tr>
   <tr class="test-variant"><td>[scroll-viewport]</td><td>✅</td><td>64ms</td></tr>
   <tr class="test-variant"><td>[graph-area]</td><td>✅</td><td>62ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Stack Drop Rejects Invalid Batch — 4 cas</button></td><td>✅ 4/4</td><td>506ms</td></tr>
   <tr class="test-variant"><td>[multiple-files]</td><td>✅</td><td>61ms</td></tr>
   <tr class="test-variant"><td>[local-and-remote]</td><td>✅</td><td>59ms</td></tr>
   <tr class="test-variant"><td>[directory]</td><td>✅</td><td>327ms</td></tr>
   <tr class="test-variant"><td>[missing-file]</td><td>✅</td><td>59ms</td></tr>
   <tr><td>Change Type</td><td>✅</td><td>121ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Add Stack Uses Dropped Results Folder — 3 cas</button></td><td>✅ 3/3</td><td>211ms</td></tr>
   <tr class="test-variant"><td>[only-one]</td><td>✅</td><td>80ms</td></tr>
   <tr class="test-variant"><td>[each-file]</td><td>✅</td><td>67ms</td></tr>
   <tr class="test-variant"><td>[all-in-one]</td><td>✅</td><td>64ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Refresh Coalesces Notifications — 4 cas</button></td><td>✅ 4/4</td><td>243ms</td></tr>
   <tr class="test-variant"><td>[results]</td><td>✅</td><td>63ms</td></tr>
   <tr class="test-variant"><td>[filter-reset]</td><td>✅</td><td>60ms</td></tr>
   <tr class="test-variant"><td>[graph-settings]</td><td>✅</td><td>59ms</td></tr>
   <tr class="test-variant"><td>[combined-signals]</td><td>✅</td><td>61ms</td></tr>
   <tr><td>Update Plot Localization</td><td>✅</td><td>176ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Add Stack Uses Dropped Results Folder [only-one]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re0\\first.tif'</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Add Stack Uses Dropped Results Folder [each-file]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re1\\first.tif'</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re1\\first.tif'</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re1\\first.tif'</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Add Stack Uses Dropped Results Folder [all-in-one]</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re2\\first.tif'</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re2\\first.tif'</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Unable to read batch stack depth: [WinError 2] Le fichier spécifié est introuvable: 'C:\\Users\\tmonseigne\\AppData\\Local\\Temp\\pytest-of-tmonseigne\\pytest-293\\test_add_stack_uses_dropped_re2\\first.tif'</span><span style="font-weight: bold"></span></pre>
   </details>

Ui Napari
^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Plugin Menu Sections Accepts Viewer Without Window</td><td>✅</td><td>20ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Plugin Menu Sections Preserve Actions — 2 cas</button></td><td>✅ 2/2</td><td>6ms</td></tr>
   <tr class="test-variant"><td>[reopened-menu]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[rebuilt-menu]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Current Palmtracer Without Main Widget — 2 cas</button></td><td>✅ 2/2</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[no-viewer]</td><td>✅</td><td>1ms</td></tr>
   <tr class="test-variant"><td>[no-main-widget]</td><td>✅</td><td>2ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Current Palmtracer Uses Selected Viewer — 4 cas</button></td><td>✅ 4/4</td><td>16ms</td></tr>
   <tr class="test-variant"><td>[plugin-main-active-viewer]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[plugin-main-explicit-viewer]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[script-main-active-viewer]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[script-main-explicit-viewer]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Plugin Entry Point Shares Main Instance — 6 cas</button></td><td>✅ 6/6</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[alignment]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[astigmatism]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[migration]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[graph-viewer]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[hr-viewer]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[3d-viewer]</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

Ui Notificationwidget
^^^^^^^^^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Show Message Rejects Invalid Options — 2 cas</button></td><td>✅ 2/2</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[unknown-level]</td><td>✅</td><td>3ms</td></tr>
   <tr class="test-variant"><td>[negative-duration]</td><td>✅</td><td>2ms</td></tr>
   <tr><td>Notification Replaces Message During Fade</td><td>✅</td><td>370ms</td></tr>
   <tr><td>Notification Fades And Disappears</td><td>✅</td><td>327ms</td></tr>
   <tr><td>Notification Close Button Cancels Pending Fade</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Notification Stays Inside Panel After Resize — 2 cas</button></td><td>✅ 2/2</td><td>8ms</td></tr>
   <tr class="test-variant"><td>[wide-panel]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[narrow-panel]</td><td>✅</td><td>3ms</td></tr>
   </tbody>
   </table>

Ui Palmtracer
^^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Creation</td><td>✅</td><td>122ms</td></tr>
   <tr><td>Filters Button</td><td>✅</td><td>397ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Drop Adds Files From Window — 2 cas</button></td><td>✅ 2/2</td><td>451ms</td></tr>
   <tr class="test-variant"><td>[single-file]</td><td>✅</td><td>213ms</td></tr>
   <tr class="test-variant"><td>[multiple-files]</td><td>✅</td><td>238ms</td></tr>
   <tr><td>Drop Rejects Files During Processing</td><td>✅</td><td>233ms</td></tr>
   <tr><td>Thread Process</td><td>✅</td><td>345ms</td></tr>
   <tr><td>Load Setting Restores Values</td><td>✅</td><td>203ms</td></tr>
   <tr><td>Load Setting Invalid Json</td><td>✅</td><td>171ms</td></tr>
   <tr><td>On Load Setting</td><td>✅</td><td>514ms</td></tr>
   <tr><td>Reset Setting</td><td>✅</td><td>240ms</td></tr>
   <tr><td>Clean Layer</td><td>✅</td><td>199ms</td></tr>
   <tr><td>Reset Layer</td><td>✅</td><td>360ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Reset Layer Error — 2 cas</button></td><td>✅ 2/2</td><td>411ms</td></tr>
   <tr class="test-variant"><td>[unreadable-stack]</td><td>✅</td><td>195ms</td></tr>
   <tr class="test-variant"><td>[selection-failed]</td><td>✅</td><td>216ms</td></tr>
   <tr><td>Add Detection Layers</td><td>✅</td><td>1.35s</td></tr>
   <tr><td>Get Actual Image</td><td>✅</td><td>224ms</td></tr>
   <tr><td>Preview</td><td>✅</td><td>479ms</td></tr>
   <tr><td>Preview Fit Error</td><td>✅</td><td>118ms</td></tr>
   <tr><td>Preview Plane Filter Uses Stack Plane</td><td>✅</td><td>491ms</td></tr>
   <tr><td>Auto Threshold Groups Preview And Save</td><td>✅</td><td>180ms</td></tr>
   <tr><td>Auto Threshold</td><td>✅</td><td>549ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Filters Button</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No valid settings file to load.</span><span style="font-weight: bold"></span><br>Loaded C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack.tif (10, 128, 256) into Napari viewer.<br>[16-12-2026 14:42:56] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack_PALM_Tracer\log-20261216_144256.log<br>[16-12-2026 14:42:56] Start Processing.<br>[16-12-2026 14:42:56] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack_PALM_Tracer<br>[16-12-2026 14:42:56] Meta file saved.<br>[16-12-2026 14:42:56] Settings saved.<br>[16-12-2026 14:42:56] Localization enabled.<br>[16-12-2026 14:42:56] 	Saving the localization file (455 localization(s) found).<br>[16-12-2026 14:42:56] Beads Extraction disabled.<br>[16-12-2026 14:42:56] Tracking disabled.<br>[16-12-2026 14:42:56] Blinking Reconnection disabled.<br>[16-12-2026 14:42:56] Track Analysis disabled.<br>[16-12-2026 14:42:56] Gallery generation disabled.<br>[16-12-2026 14:42:56] Graphical visualization disabled.<br>[16-12-2026 14:42:56] High-resolution visualization disabled.<br>[16-12-2026 14:42:56] Processing complete.<br>[16-12-2026 14:42:56] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack_PALM_Tracer\log-20261216_144256.log<br>{'reset': &lt;PySide6.QtWidgets.QPushButton(0x28d842140c0) at 0x0000028D93DD6DC0&gt;, 'update': &lt;PySide6.QtWidgets.QPushButton(0x28d84210150) at 0x0000028D93E1A240&gt;, 'save': &lt;PySide6.QtWidgets.QPushButton(0x28d84214290) at 0x0000028D93E1B080&gt;}<br>[16-12-2026 14:42:56] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack_PALM_Tracer\log-20261216_144256.log<br>[16-12-2026 14:42:56] Start Processing.<br>[16-12-2026 14:42:56] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack_PALM_Tracer<br>[16-12-2026 14:42:56] Meta file saved.<br>- Activate : True<br>- Save : False<br>- Plane : Activate [1, 5]<br>- ROI : 1<br>- Localization :<br>  - Activate : True<br>  - Z : Deactivate [-2000, 2000]<br>  - Intensity : Deactivate [0, 10000000]<br>  - Sigma X : Deactivate [0, 10]<br>  - Sigma Y : Deactivate [0, 10]<br>  - Circularity : Deactivate [0, 1.0]<br>  - Theta : Deactivate [-90, 90]<br>  - XY Quality : Deactivate [0, 1.0]<br>  - Z Quality : Deactivate [0, 1.0]<br>- Tracks :<br>  - Activate : True<br>  - Track : <br>  - Length : Deactivate [1, 10]<br>  - ROI Time : Deactivate [0, 100]<br>  - Instant D : Deactivate [-5, 5]<br>  - D Coeff : Deactivate [-5, 5]<br>  - Alpha : Deactivate [-10, 10]<br>  - Speed : Deactivate [0, 1.0]<br>  - Confinement : Deactivate [-10, 10]<br><br>[16-12-2026 14:42:56] Settings saved.<br>[16-12-2026 14:42:56] Localization load previous result (Timestamp : 20261216_144256).<br>[16-12-2026 14:42:56] 	File 'localizations-20261216_144256.csv' loaded successfully, 455 row(s) found.<br>[16-12-2026 14:42:56] 		Filtering of file 242 row(s) instead of 455: 213 deletion(s).<br>[16-12-2026 14:42:56] Beads Extraction disabled.<br>[16-12-2026 14:42:56] Tracking disabled.<br>[16-12-2026 14:42:56] Blinking Reconnection disabled.<br>[16-12-2026 14:42:56] Track Analysis disabled.<br>[16-12-2026 14:42:56] Gallery generation disabled.<br>[16-12-2026 14:42:56] Graphical visualization disabled.<br>[16-12-2026 14:42:56] High-resolution visualization disabled.<br>[16-12-2026 14:42:56] Processing complete.<br>[16-12-2026 14:42:56] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_filters_button0\stack_PALM_Tracer\log-20261216_144256.log</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Thread Process</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No valid settings file to load.</span><span style="font-weight: bold"></span><br>Loaded C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_thread_process0\stack.tif (10, 128, 256) into Napari viewer.<br>[16-12-2026 14:42:57] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_thread_process0\stack_PALM_Tracer\log-20261216_144257.log<br>[16-12-2026 14:42:57] Start Processing.<br>[16-12-2026 14:42:57] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_thread_process0\stack_PALM_Tracer<br>[16-12-2026 14:42:57] Meta file saved.<br>[16-12-2026 14:42:57] Settings saved.<br>[16-12-2026 14:42:57] Localization disabled.<br>[16-12-2026 14:42:57] Beads Extraction disabled.<br>[16-12-2026 14:42:57] Tracking disabled.<br>[16-12-2026 14:42:57] Blinking Reconnection disabled.<br>[16-12-2026 14:42:57] Track Analysis disabled.<br>[16-12-2026 14:42:57] Gallery generation disabled.<br>[16-12-2026 14:42:57] Graphical visualization disabled.<br>[16-12-2026 14:42:57] High-resolution visualization disabled.<br>[16-12-2026 14:42:57] Processing complete.<br>[16-12-2026 14:42:57] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_thread_process0\stack_PALM_Tracer\log-20261216_144257.log<br>Auto Threshold: 63.95</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : On Load Setting</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">Error loading file '.': Le fichier '.' est introuvable.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Get Actual Image</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No valid settings file to load.</span><span style="font-weight: bold"></span><br>Loaded C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_get_actual_image0\stack.tif (10, 128, 256) into Napari viewer.</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Preview Plane Filter Uses Stack Plane</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No valid settings file to load.</span><span style="font-weight: bold"></span><br>Loaded C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_preview_plane_filter_uses0\stack.tif (10, 128, 256) into Napari viewer.<br>Preview of plane 4 : 46 detected points (46 on the current frame, 0 on the previous frame, 0 on the next frame).<br>Preview of plane 4 : 142 detected points (46 on the current frame, 48 on the previous frame, 48 on the next frame).<br>Preview of plane 4 : 142 detected points (46 on the current frame, 48 on the previous frame, 48 on the next frame).<br>Preview of plane 4 : 142 detected points (46 on the current frame, 48 on the previous frame, 48 on the next frame).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Auto Threshold Groups Preview And Save</summary>
      <pre>Auto Threshold: 123.00</pre>
   </details>

Ui Resultsui
^^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Creation</td><td>✅</td><td>5ms</td></tr>
   <tr><td>Update Status</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Status Counts And Tooltip — 5 cas</button></td><td>✅ 5/5</td><td>21ms</td></tr>
   <tr class="test-variant"><td>[localizations]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[beads]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[filtered-tracks]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[filtered-reconnected-tracks]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[reconnected-tracks]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">File Display — 3 cas</button></td><td>✅ 3/3</td><td>14ms</td></tr>
   <tr class="test-variant"><td>[tiff-file]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[multiple-suffixes]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-variant"><td>[no-extension]</td><td>✅</td><td>4ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Update Results Folder — 4 cas</button></td><td>✅ 4/4</td><td>19ms</td></tr>
   <tr class="test-variant"><td>[existing-folder]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[missing-folder]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[file-instead-of-folder]</td><td>✅</td><td>5ms</td></tr>
   <tr class="test-variant"><td>[unset-folder]</td><td>✅</td><td>5ms</td></tr>
   </tbody>
   </table>

Ui Viewer3D
^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Widget Creation</td><td>✅</td><td>33ms</td></tr>
   <tr><td>Viewer3D Drop Loads Localizations</td><td>✅</td><td>64ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Load Csv Clears Data After Read Error — 2 cas</button></td><td>✅ 2/2</td><td>73ms</td></tr>
   <tr class="test-variant"><td>[read-error]</td><td>✅</td><td>29ms</td></tr>
   <tr class="test-variant"><td>[parse-error]</td><td>✅</td><td>44ms</td></tr>
   <tr><td>Viewer3D</td><td>✅</td><td>62ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Viewer3D</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">The file must contain the columns X, Y, Z, and Integrated Intensity.</span><span style="font-weight: bold"></span></pre>
   </details>

Ui Viewerhr
^^^^^^^^^^^

.. raw:: html

   <table class="docutils align-default test-results">
   <thead><tr><th>Test Name / Parameters</th><th>Status</th><th>Duration</th></tr></thead>
   <tbody>
   <tr><td>Widget Creation</td><td>✅</td><td>158ms</td></tr>
   <tr><td>Layer Styles Follow Shared Configuration</td><td>✅</td><td>183ms</td></tr>
   <tr><td>Results Status Automatic Update</td><td>✅</td><td>176ms</td></tr>
   <tr><td>Widget Double Creation</td><td>✅</td><td>613ms</td></tr>
   <tr><td>Stack Drop Loads Latest Results And Actualizes</td><td>✅</td><td>179ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Stack Drop Rejects Multiple Urls — 2 cas</button></td><td>✅ 2/2</td><td>401ms</td></tr>
   <tr class="test-variant"><td>[multiple-files]</td><td>✅</td><td>183ms</td></tr>
   <tr class="test-variant"><td>[local-and-remote]</td><td>✅</td><td>218ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Stack Drop Loads Latest Results From Dropped Stack — 6 cas</button></td><td>✅ 6/6</td><td>1.87s</td></tr>
   <tr class="test-variant"><td>[standalone-hr-only-one]</td><td>✅</td><td>229ms</td></tr>
   <tr class="test-variant"><td>[standalone-hr-each-file]</td><td>✅</td><td>188ms</td></tr>
   <tr class="test-variant"><td>[standalone-hr-all-in-one]</td><td>✅</td><td>175ms</td></tr>
   <tr class="test-variant"><td>[shared-main-widget-only-one]</td><td>✅</td><td>268ms</td></tr>
   <tr class="test-variant"><td>[shared-main-widget-each-file]</td><td>✅</td><td>748ms</td></tr>
   <tr class="test-variant"><td>[shared-main-widget-all-in-one]</td><td>✅</td><td>262ms</td></tr>
   <tr><td>Stack Drop Preserves Active Load Context</td><td>✅</td><td>148ms</td></tr>
   <tr><td>Stack Drop Releases Load Guard After Error</td><td>✅</td><td>141ms</td></tr>
   <tr><td>Check Beads</td><td>✅</td><td>103ms</td></tr>
   <tr><td>Add Stack</td><td>✅</td><td>115ms</td></tr>
   <tr><td>Results Refresh Bead Options</td><td>✅</td><td>95ms</td></tr>
   <tr><td>Save</td><td>✅</td><td>132ms</td></tr>
   <tr><td>Screenshot</td><td>✅</td><td>6.09s</td></tr>
   <tr><td>Change Type</td><td>✅</td><td>110ms</td></tr>
   <tr><td>Generate Bad</td><td>✅</td><td>143ms</td></tr>
   <tr><td>Generate</td><td>✅</td><td>365ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Generate Filtered Points — 8 cas</button></td><td>✅ 8/8</td><td>3.29s</td></tr>
   <tr class="test-variant"><td>[keep-beads-raw-2d]</td><td>✅</td><td>555ms</td></tr>
   <tr class="test-variant"><td>[keep-beads-raw-z-stack]</td><td>✅</td><td>309ms</td></tr>
   <tr class="test-variant"><td>[keep-beads-corrected-2d]</td><td>✅</td><td>316ms</td></tr>
   <tr class="test-variant"><td>[keep-beads-corrected-z-stack]</td><td>✅</td><td>390ms</td></tr>
   <tr class="test-variant"><td>[remove-beads-raw-2d]</td><td>✅</td><td>380ms</td></tr>
   <tr class="test-variant"><td>[remove-beads-raw-z-stack]</td><td>✅</td><td>442ms</td></tr>
   <tr class="test-variant"><td>[remove-beads-corrected-2d]</td><td>✅</td><td>432ms</td></tr>
   <tr class="test-variant"><td>[remove-beads-corrected-z-stack]</td><td>✅</td><td>464ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Generate Beads Layer — 8 cas</button></td><td>✅ 8/8</td><td>3.48s</td></tr>
   <tr class="test-variant"><td>[raw-keep-beads-2d]</td><td>✅</td><td>525ms</td></tr>
   <tr class="test-variant"><td>[raw-keep-beads-z-stack]</td><td>✅</td><td>514ms</td></tr>
   <tr class="test-variant"><td>[raw-remove-beads-2d]</td><td>✅</td><td>499ms</td></tr>
   <tr class="test-variant"><td>[raw-remove-beads-z-stack]</td><td>✅</td><td>367ms</td></tr>
   <tr class="test-variant"><td>[drift-corrected-keep-beads-2d]</td><td>✅</td><td>383ms</td></tr>
   <tr class="test-variant"><td>[drift-corrected-keep-beads-z-stack]</td><td>✅</td><td>392ms</td></tr>
   <tr class="test-variant"><td>[drift-corrected-remove-beads-2d]</td><td>✅</td><td>384ms</td></tr>
   <tr class="test-variant"><td>[drift-corrected-remove-beads-z-stack]</td><td>✅</td><td>412ms</td></tr>
   <tr class="test-group"><td><button type="button" aria-expanded="true">Generate Clears Filtered Points In Other Modes — 2 cas</button></td><td>✅ 2/2</td><td>1.04s</td></tr>
   <tr class="test-variant"><td>[tracking]</td><td>✅</td><td>336ms</td></tr>
   <tr class="test-variant"><td>[rotation]</td><td>✅</td><td>699ms</td></tr>
   <tr><td>Generate Preserves Render Limits</td><td>✅</td><td>523ms</td></tr>
   <tr><td>Generate Restores Box Without Image</td><td>✅</td><td>376ms</td></tr>
   <tr><td>Generate Render And Roi Transitions</td><td>✅</td><td>11.14s</td></tr>
   <tr><td>Rotation Preserves Hidden Roi</td><td>✅</td><td>357ms</td></tr>
   <tr><td>Visualization Layer Rgb Transitions</td><td>✅</td><td>82ms</td></tr>
   </tbody>
   </table>

.. raw:: html

   <details>
      <summary>Log Test : Widget Creation</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Results Status Automatic Update</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Widget Double Creation</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Stack Drop Loads Latest Results From Dropped Stack [standalone-hr-only-one]</summary>
      <pre>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r5\dropped_PALM_Tracer\settings-20260102_000000.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r5\dropped_PALM_Tracer' folder with the timestamp 20260102_000000.<br>	File 'localizations' loaded successfully.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Stack Drop Loads Latest Results From Dropped Stack [standalone-hr-each-file]</summary>
      <pre>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r6\dropped_PALM_Tracer\settings-20260102_000000.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r6\dropped_PALM_Tracer' folder with the timestamp 20260102_000000.<br>	File 'localizations' loaded successfully.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Stack Drop Loads Latest Results From Dropped Stack [standalone-hr-all-in-one]</summary>
      <pre>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r7\dropped_PALM_Tracer\settings-20260102_000000.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r7\dropped_PALM_Tracer' folder with the timestamp 20260102_000000.<br>	File 'localizations' loaded successfully.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Stack Drop Loads Latest Results From Dropped Stack [shared-main-widget-only-one]</summary>
      <pre>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r8\dropped_PALM_Tracer\settings-20260102_000000.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r8\dropped_PALM_Tracer' folder with the timestamp 20260102_000000.<br>	File 'localizations' loaded successfully.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Stack Drop Loads Latest Results From Dropped Stack [shared-main-widget-each-file]</summary>
      <pre>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r9\dropped_PALM_Tracer\settings-20260102_000000.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r9\dropped_PALM_Tracer' folder with the timestamp 20260102_000000.<br>	File 'localizations' loaded successfully.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Stack Drop Loads Latest Results From Dropped Stack [shared-main-widget-all-in-one]</summary>
      <pre>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r10\dropped_PALM_Tracer\settings-20260102_000000.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_stack_drop_loads_latest_r10\dropped_PALM_Tracer' folder with the timestamp 20260102_000000.<br>	File 'localizations' loaded successfully.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Check Beads</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Add Stack</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No valid settings file to load.</span><span style="font-weight: bold"></span><br><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Save</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br>Image file saved successfully.<br>Image file saved successfully.</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Screenshot</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span><br>Screenshot saved successfully.</pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Change Type</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No stack processed loaded.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Generate Restores Box Without Image</summary>
      <pre><span style="color: #aa5500"></span><span style="font-weight: bold; color: #aa5500">No visualization available.</span><span style="font-weight: bold"></span></pre>
   </details>

.. raw:: html

   <details>
      <summary>Log Test : Generate Render And Roi Transitions</summary>
      <pre>[16-12-2026 14:43:23] Log opened : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_generate_render_and_roi_t0\stack_PALM_Tracer\log-20261216_144323.log<br>[16-12-2026 14:43:23] Start Processing.<br>[16-12-2026 14:43:23] Output folder: C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_generate_render_and_roi_t0\stack_PALM_Tracer<br>[16-12-2026 14:43:23] Meta file saved.<br>[16-12-2026 14:43:23] Settings saved.<br>[16-12-2026 14:43:23] Localization disabled.<br>[16-12-2026 14:43:23] Beads Extraction disabled.<br>[16-12-2026 14:43:23] Tracking disabled.<br>[16-12-2026 14:43:23] Blinking Reconnection disabled.<br>[16-12-2026 14:43:23] Track Analysis disabled.<br>[16-12-2026 14:43:23] Gallery generation disabled.<br>[16-12-2026 14:43:23] Graphical visualization disabled.<br>[16-12-2026 14:43:23] High-resolution visualization disabled.<br>[16-12-2026 14:43:23] Processing complete.<br>[16-12-2026 14:43:23] Log closed : C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_generate_render_and_roi_t0\stack_PALM_Tracer\log-20261216_144323.log<br>Loading setting file 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_generate_render_and_roi_t0\stack_PALM_Tracer\settings-20261216_144323.json'.<br>	Loading files from the 'C:\Users\tmonseigne\AppData\Local\Temp\pytest-of-tmonseigne\pytest-293\test_generate_render_and_roi_t0\stack_PALM_Tracer' folder with the timestamp 20261216_144323.<br>	File 'localizations' not found.<br>	File 'localizations_filtered' not found.<br>	File 'localizations_corrected' not found.<br>	File 'localizations_corrected_filtered' not found.<br>	File 'beads' not found.<br>	File 'tracking' not found.<br>	File 'tracking_filtered' not found.<br>	File 'tracking_reconnected' not found.<br>	File 'tracking_reconnected_filtered' not found.<br>	File 'tracking_MSD' not found.<br>	File 'tracking_MSD_filtered' not found.<br>	File 'tracking_InstantD' not found.<br>	File 'tracking_InstantD_filtered' not found.<br>	File 'tracking_InstantV' not found.<br>	File 'tracking_InstantV_filtered' not found.<br>	File 'tracking_Fit' not found.<br>	File 'tracking_Fit_filtered' not found.<br>	Stack loaded successfully (size: (10, 128, 256)).</pre>
   </details>

.. raw:: html

   <style>
   .test-results .test-group button {
       font: inherit; font-weight: bold; color: inherit; background: transparent;
       border: 0; padding: 0; cursor: pointer; text-align: left;
   }
   .test-results .test-group button::before { content: "▶ "; }
   .test-results .test-group button[aria-expanded="true"]::before { content: "▼ "; }
   .test-results .test-variant td:first-child { padding-left: 2em; }
   .test-results tr[hidden] { display: none; }
   .test-page table.docutils.test-results tbody > tr > td { background-color: white; }
   .test-page table.docutils.test-results tbody > tr.test-row-odd > td { background-color: #f3f6f6; }
   </style>
   <script>
   (() => {
       const page = document.currentScript.closest('.test-page');
       // Recalculer l'alternance uniquement sur les lignes visibles.
       const stripeTable = table => {
           let index = 0;
           table.querySelectorAll('tbody > tr').forEach(row => {
               row.classList.toggle('test-row-odd', !row.hidden && index % 2 === 0);
               if (!row.hidden) { index += 1; }
           });
       };
       page.querySelectorAll('.test-group button').forEach(button => {
           const rows = [];
           let next = button.closest('tr').nextElementSibling;
           while (next && next.classList.contains('test-variant')) {
               rows.push(next);
               next = next.nextElementSibling;
           }
           const setExpanded = expanded => {
               button.setAttribute('aria-expanded', String(expanded));
               rows.forEach(row => { row.hidden = !expanded; });
           };
           setExpanded(false);
           button.addEventListener('click', () => {
               setExpanded(button.getAttribute('aria-expanded') !== 'true');
               stripeTable(button.closest('table'));
           });
       });
       page.querySelectorAll('.test-results').forEach(stripeTable);
   })();
   </script>
   </div>
