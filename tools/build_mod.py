"""Pack Toggle Compass (dist/togglecompass/ and the release zip) and install it into the game's Mods folder.

Usage: python -I tools/build_mod.py [--game <KCD2 folder>] [--no-install] [--uninstall]
  The game folder comes from --game or the environment variable KCD2_GAME. The game has to be closed to install.
The pipeline itself is tools/_moodykit/luamod.py (generated from the MoodySuite toolkit).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _moodykit import luamod  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if __name__ == '__main__':
    luamod.main(REPO, {'compass': ('mod', 'togglecompass')}, release={'compass': 'ToggleCompass'}, doc=__doc__, argv=['compass'] + sys.argv[1:])
