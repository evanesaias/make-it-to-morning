"""Import this first in a long video (`import widescreen`), before engine, assets or anything else. The whole kit then works in 1920x1080."""
import os, sys
assert 'engine' not in sys.modules, 'import widescreen before the rest of the kit'
os.environ['MITM_FORMAT'] = 'wide'
