"""Shapes of the validation cases that the plan's list (shapes.py) does not have, as steps of the pre-processor."""
import shapes as G


def pipe_with_run_in(R, before, L, t, degrees=0.05):
    """Half a pipe section (x along the axis, y the radius) from x = -before to L. The wall before x = 0 is a patch of its
    own, 'runin': the pre-processor cannot split a flat face along a line, so that part is cut off at a tiny angle."""
    return [G.box([-before, 0, 0], [L, R, t], ['inlet', 'outlet', 'axis', 'wall', 'back', 'front']), G.turn('z', -degrees, (0, R, 0)),
            ['cut_plane', dict(axis='y', position=R, keep='-', cap=True, name='runin', type='wall')], G.turn('z', degrees, (0, R, 0))]


SIDES = {'back': 'symmetryPlane', 'front': 'symmetryPlane'}


def layers(kind, patch, n, ratio, first):
    """Wall layers: offset layers with cut cells, the planner with snapped ones (never the other way round)."""
    if kind == 'cut' and not first:                       # the mesher would only write a line in its log and make none
        raise ValueError('offset layers need the height of the first layer')
    b = {'nLayers': n, 'thicknessRatio': ratio}
    if first:
        b['maxFirstLayerThickness'] = first
    return {'boundaryLayers': {'boundaryLayerArchitecture': 'offsetLayers' if kind == 'cut' else 'constraintPlanner', 'patchBoundaryLayers': {patch: b}}}

