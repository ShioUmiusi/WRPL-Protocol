"""D043 camera math for already decoded fields. Basis vectors are columns."""
from math import atan, cos, degrees, isfinite, sin


def basis(q):
    """Return right, up and forward in storage order. Input is (x,y,z,w)."""
    x, y, z, w = q
    if not any((x, y, z, w)):
        return ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    return ((2*(x*x+w*w)-1, 2*(x*y+z*w), 2*(x*z-y*w)),
            (2*(x*y-z*w), 2*(y*y+w*w)-1, 2*(y*z+x*w)),
            (2*(x*z+y*w), 2*(y*z-x*w), 2*(z*z+w*w)-1))


def eye(offset, unit_position, reference=None):
    """Unsmooth endpoint. A selected reference needs its own resolved position."""
    origin = unit_position if reference is None else reference
    return tuple(a + b for a, b in zip(origin, offset, strict=True))


def view(point, position, q):
    """Rigid inverse for a unit quaternion."""
    delta = tuple(a-b for a, b in zip(point, position, strict=True))
    return tuple(sum(a*b for a, b in zip(delta, axis, strict=True))
                 for axis in basis(q))


def fov_degrees(scale):
    if not isfinite(scale) or scale <= 0:
        raise ValueError("expected a finite positive projection scale")
    return degrees(2*atan(1/scale))


def project_axis(component, depth, scale):
    """One normalized pinhole axis only. The viewport needs additional data."""
    if depth <= 0:
        raise ValueError("point outside the positive-depth half-space")
    return scale * component / depth


def local_offset(unit_axes, relative, correction, unit_position, mode):
    """Fallback for a rigid unit basis, before any camera-specific override."""
    v = tuple(a+b-(c if mode in (18, 19) else 0)
              for a, b, c in zip(relative, correction, unit_position, strict=True))
    return tuple(sum(a*b for a, b in zip(axis, v, strict=True)) for axis in unit_axes)


def aim_direction(a, b, active=True):
    """Use the two stored aim angles in radians, before display sign changes."""
    if not active:
        return (1.0, 0.0, 0.0)
    return (cos(a)*cos(b), sin(b), -sin(a)*cos(b))
