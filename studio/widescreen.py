"""Import this first in a long video (`import widescreen`), before engine, assets or anything else. The whole kit then works in 1920x1080."""
import os, sys
assert 'engine' not in sys.modules, 'import widescreen before the rest of the kit'
os.environ['MITM_FORMAT'] = 'wide'

# A pop that starts at exactly size 0 made cairo stop with "invalid matrix" (three shots in L3, more in L4): the smallest size is now a ten-thousandth.
import cairocffi as _cairo
_scale = _cairo.Context.scale
def _never_zero(self, sx, sy=None):
    sy = sx if sy is None else sy; _scale(self, sx if abs(sx) > 1e-4 else 1e-4, sy if abs(sy) > 1e-4 else 1e-4)
if _cairo.Context.scale.__name__ != '_never_zero': _cairo.Context.scale = _never_zero
