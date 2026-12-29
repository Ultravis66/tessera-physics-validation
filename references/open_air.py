"""An open side to still air, for a flow with gravity: needs Tessera 1ce57e65 or later, where "Total pressure" and "Pressure outlet" have the choice "Outside: still fluid"."""
import os
from pathlib import Path

NOTE = '''The pressure at the open sides falls with height as in still air ("Outside: still fluid", new in Tessera 1ce57e65). Before that the GUI gave the same pressure at every height, and the air outside fell through the domain.'''


def needed():
    """Stops a run with an older Tessera, which would give the same pressure at every height."""
    if 'OPENINGS' not in (Path(os.environ['TESSERA']) / 'tools/solver/physics/buoyant.py').read_text():
        raise RuntimeError('this case needs Tessera 1ce57e65 or later (pressure of still air outside an opening)')
