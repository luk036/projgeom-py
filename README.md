# projgeom-py

> Exact projective geometry in Python.

[![Documentation Status](https://readthedocs.org/projects/projgeom-py/badge/?version=latest)](https://projgeom-py.readthedocs.io/en/latest/?badge=latest)
[![codecov](https://codecov.io/gh/luk036/projgeom-py/branch/main/graph/badge.svg?token=6lpjUzPavX)](https://codecov.io/gh/luk036/projgeom-py)
[![PyPI](https://img.shields.io/pypi/v/projgeom-py.svg)](https://pypi.org/project/projgeom-py/)
[![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue)](https://pypi.org/project/projgeom-py/)

<p align="center">
  <img src="https://raw.githubusercontent.com/luk036/projgeom-py/main/docs/projective-geometry.svg" alt="Projective geometry"/>
</p>

`projgeom-py` is a dependency-free library for projective geometry. Points and
lines are homogeneous integer triples, and results are kept exact: rational
computations use `fractions.Fraction` internally and are converted back to
integer coordinates without truncation.

## Highlights

- **Core objects** — `PgPoint` and `PgLine` with duality (`aux`), incidence
  (`dot`, `incident`), joins and meets (`meet`), and homogeneous
  parametrization.
- **Geometry models** — Euclidean, elliptic, hyperbolic, custom Cayley–Klein,
  and perspective planes, each with its own polar/pole rules.
- **Plane operations** — Desargues and Pappus checks, harmonic conjugates,
  involutions, cross-ratio (`R`, `R0`, `R1`).
- **Conics and transforms** — exact polar/pole/tangent/intersection operations,
  and projective transformations built from exact rational matrices.
- **Typed and documented** — ships `py.typed`; every public example is a
  doctest.

## Install

```bash
pip install projgeom-py
```

Python 3.11 or newer is required. There are no runtime dependencies.

## Quick start

```python
from projgeom import Conic, PgPoint

p = PgPoint([1, 2, 3])
q = PgPoint([4, 5, 6])

line = p.meet(q)                      # the line through p and q
assert p.incident(line) and q.incident(line)

circle = Conic.unit_circle()          # x^2 + y^2 - z^2 = 0
assert circle.contains(PgPoint([1, 0, 1]))

tangent = circle.tangent(PgPoint([1, 0, 1]))
assert tangent.incident(PgPoint([1, 0, 1]))
```

## Documentation

- [Project site and API reference](https://luk036.github.io/projgeom-py/)
- [Read the Docs](https://projgeom-py.readthedocs.io/)
- [Changelog](https://github.com/luk036/projgeom-py/blob/main/CHANGELOG.rst)

## See also

- [projgeom-cpp](https://github.com/luk036/projgeom-cpp) — C++ port
- [projgeom-rs](https://github.com/luk036/projgeom-rs) — Rust port
- [Slides](https://luk036.github.io/projgeom/index.html)

## License

MIT — see [LICENSE.txt](https://github.com/luk036/projgeom-py/blob/main/LICENSE.txt).
