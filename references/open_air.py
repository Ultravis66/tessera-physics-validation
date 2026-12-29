"""An open side to still air, for a flow with gravity where the pressure is kept without the weight of the air (p_rgh).

The GUI's "Total pressure" is the same pressure at every height: the air outside then falls through the domain. Here p_rgh is 0 at the opening (OpenFOAM's
entrainmentPressure, from "More models and settings"), which is still air of the density that comes in. Where warm or light gas leaves at the top this holds only if
heights are counted from the top opening, so constant/hRef is added (page "Case files")."""

NOTE = '''The pressure at the open sides falls with height as in still air. This took two additions in the GUI: OpenFOAM's entrainmentPressure for p_rgh ("More models and settings") and the file constant/hRef with the
height of the top opening ("Case files"). With the GUI's total pressure alone, which is the same at every height, the air outside falls through the domain.'''

HREF = '''FoamFile
{
    format      ascii;
    class       uniformDimensionedScalarField;
    location    "constant";
    object      hRef;
}

dimensions      [0 1 0 0 0 0 0];
value           %.6g;
'''


def still(patches, top):
    """Requests: the patches open to still air; top: height of the top opening (against gravity)."""
    out = [('solve/extra', {'action': 'add', 'item': {'table': 'fvPatchField', 'name': 'entrainmentPressure', 'field': 'p_rgh', 'patch': n, 'values': {'p0': 'uniform 0'}}}) for n in patches]
    return out + [('solve/savefile', {'name': 'constant/hRef', 'text': HREF % top, 'new': True})]
