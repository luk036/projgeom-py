"""Fold-a-table trick art: thin wrapper over :mod:`fold_trick`.

Backwards-compatible entry point: ``python examples/table_flat.py`` writes
``assets/table_flat.svg``, and :mod:`fold_anim` keeps importing the same module-level
names.  The geometry and the exact-rational pipeline live in :mod:`fold_trick`,
the Python mirror of ``examples/fold_trick.cpp``.
"""

from pathlib import Path
from typing import List, Sequence, Tuple

import fold_trick as _ft
from fold_trick import Edge, Face, Pt2, Vec3

SCENE = _ft.make_table()
VX, VY, VZ = SCENE.vx, SCENE.vy, SCENE.vz


def faces() -> List[Face]:
    """Return the table faces (colour, corner polygon)."""
    return SCENE.faces


def edges() -> List[Edge]:
    """Return the table edges (segment endpoint pairs)."""
    return SCENE.edges


def project(point: Vec3) -> Pt2:
    """Project a table point onto the nearer plane, unfolded."""
    return _ft.project(SCENE, point)


def face_pieces(corners: Sequence[Vec3]) -> List[Tuple[List[Vec3], List[Pt2]]]:
    """Split a table face at the crease and project each piece."""
    return _ft.face_pieces(SCENE, corners)


def edge_segments(a: Vec3, b: Vec3) -> List[Edge]:
    """Split a table edge at the crease."""
    return _ft.edge_segments(SCENE, a, b)


def verify() -> None:
    """Check that the drawn sheet points share a ray with the table points."""
    _ft.verify(SCENE)


def render(out: Path) -> None:
    """Write the table sheet SVG to ``out``."""
    out.write_text(_ft.render(SCENE), encoding="utf-8")


def main() -> None:
    """Render ``table_flat.svg`` into the repository's ``assets/`` directory."""
    verify()
    root = Path(__file__).resolve().parent.parent
    out = root / "assets" / "table_flat.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    render(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
