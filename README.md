# palm-tracer

![GitHub License](https://img.shields.io/github/license/tmonseigne/palm-tracer)
![GitHub top language](https://img.shields.io/github/languages/top/tmonseigne/palm-tracer)
[![Documentation Status](https://img.shields.io/badge/Documentation-Online-brightgreen)](https://tmonseigne.github.io/palm-tracer/)
[![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/tmonseigne/palm-tracer/test_and_deploy.yml)](https://github.com/tmonseigne/palm-tracer/actions)
[![codecov](https://codecov.io/gh/tmonseigne/palm-tracer/graph/badge.svg?token=5oDCSBI5sO)](https://codecov.io/gh/tmonseigne/palm-tracer)
![CLOC](https://img.shields.io/endpoint?url=https://tmonseigne.github.io/palm-tracer/cloc.json)

<!-- PyPi and Napari Badges
[![PyPI](https://img.shields.io/pypi/v/palm-tracer.svg?color=green)](https://pypi.org/project/palm-tracer)
[![Python Version](https://img.shields.io/pypi/pyversions/palm-tracer.svg?color=green)](https://python.org)
[![Napari Hub](https://img.shields.io/endpoint?url=https://api.napari-hub.org/shields/palm-tracer)](https://napari-hub.org/plugins/palm-tracer)
-->

PALM Tracer is an all-in-one software package for the analysis of single molecule localization microscopy (SMLM) data.

----------------------------------

This [Napari] plugin was generated with [copier] using the [napari-plugin-template].

<!--
Don't miss the full getting started guide to set up your new package:
https://github.com/napari/napari-plugin-template#getting-started

and review the Napari docs for plugin developers:
https://napari.org/stable/plugins/index.html
-->

## Installation


For full installation guide : [click here](https://tmonseigne.github.io/palm-tracer/user/install.html)

<!--
You can install `palm-tracer` via [pip]:

    pip install palm-tracer
-->

## Contributing

Contributions are very welcome. Tests can be run with [tox], please ensure the coverage at least stays the same before you submit a pull request.

To build the documentation locally, install the `documentation` extra and make sure Graphviz (`dot`) is on your `PATH`.
From the repository root, run:

```sh
python docs/tools/generate_doc.py
```

The script refreshes the local test and monitoring reports when available and regenerates the API reference and class diagrams.
It builds the French and English HTML in `docs/_build/html` and `docs/_build/html/en`, respectively, then updates the English translation catalogs.
GitHub Actions uses `--ci` to include the downloaded reports and keep the checked-in translation catalogs.

## License

Distributed under the terms of the [GNU AGPL v3.0] license,
"palm-tracer" is free and open source software

## Issues

If you encounter any problems, please [file an issue] along with a detailed description.

[Napari]: https://github.com/napari/napari

[copier]: https://copier.readthedocs.io/en/stable/

[GNU AGPL v3.0]: https://www.gnu.org/licenses/agpl-3.0.txt

[napari-plugin-template]: https://github.com/napari/napari-plugin-template

[tox]: https://tox.readthedocs.io/en/latest/

[pip]: https://pypi.org/project/pip/
