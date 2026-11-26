.. _readme:

Overview
========

**projgeom-py** is a dependency-free Python library for exact projective
geometry. Points and lines are homogeneous integer triples; rational
computations use :class:`fractions.Fraction` internally and are converted back
to integer coordinates without truncation.

Features
--------

- Core objects :class:`~projgeom.pg_object.PgPoint` and
  :class:`~projgeom.pg_object.PgLine` with duality, incidence, joins and meets.
- Euclidean, elliptic, hyperbolic, custom Cayley-Klein, and perspective planes.
- Desargues/Pappus checks, harmonic conjugates, involutions, and cross-ratios.
- Exact conics (polar, pole, tangent, intersection) and projective transforms.
- Fully type-annotated (``py.typed``) with executable doctests.

Installation
------------

.. code-block:: console

   pip install projgeom-py

Python 3.11 or newer is required. There are no runtime dependencies.

Example
-------

.. code-block:: python

   from projgeom import Conic, PgPoint

   p = PgPoint([1, 2, 3])
   q = PgPoint([4, 5, 6])
   line = p.meet(q)
   assert p.incident(line) and q.incident(line)

   circle = Conic.unit_circle()
   assert circle.contains(PgPoint([1, 0, 1]))

See :doc:`api/modules` for the complete module reference.
