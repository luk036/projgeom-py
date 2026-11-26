from projgeom.ell_object import EllipticLine, EllipticPoint
from projgeom.euclid_object import EuclidLine, EuclidPoint
from projgeom.hyp_object import HyperbolicLine, HyperbolicPoint
from projgeom.myck_object import MyCKLine, MyCKPoint
from projgeom.persp_object import PerspLine, PerspPoint
from projgeom.pg_object import PgLine, PgPoint


def test_geometry_name() -> None:
    """Every concrete geometry model reports its geometry name."""
    cases = [
        (PgPoint([1, 2, 3]), "Projective"),
        (PgLine([1, 2, 3]), "Projective"),
        (EllipticPoint([1, 2, 3]), "Elliptic"),
        (EllipticLine([1, 2, 3]), "Elliptic"),
        (HyperbolicPoint([1, 2, 3]), "Hyperbolic"),
        (HyperbolicLine([1, 2, 3]), "Hyperbolic"),
        (EuclidPoint([1, 2, 3]), "Euclidean"),
        (EuclidLine([1, 2, 3]), "Euclidean"),
        (MyCKPoint([1, 2, 3]), "CustomCK"),
        (MyCKLine([1, 2, 3]), "CustomCK"),
        (PerspPoint([1, 2, 3]), "Perspective"),
        (PerspLine([1, 2, 3]), "Perspective"),
    ]
    for obj, expected in cases:
        assert obj.geometry_name() == expected
