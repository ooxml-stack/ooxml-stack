# Third-party notices

The retained public scripts in this repository use Python's standard library.
The public test suite uses `pytest`, and the formatting gate may invoke a pinned
Ruff release through `uvx`. Runtime and native-package component notices are
published with each release under `release/public/`.

| Package | License | Upstream |
| --- | --- | --- |
| `pytest` | MIT | https://pypi.org/project/pytest/ |
| `ruff` | MIT | https://github.com/astral-sh/ruff |

The private platform repository maintains the complete runtime, build, and native
release dependency inventory. This notice covers dependencies of the public
storefront checks, not the executable runtime.
