"""Thermal comfort numbers: the function object comfort."""
import numpy as np
import shapes as G

TITLE = 'Thermal comfort numbers'
ABOUT = '''How warm people feel in a room is rated from -3 (cold) to +3 (hot) with the equations of ISO 7730 (predicted mean vote, PMV). Air of 22 C moves evenly through a small box at 0.1 m/s; the function
object "comfort" of OpenFOAM rates it for a person who sits (1.2 met) in summer clothes (0.5 clo) at 60 % humidity.'''
VARIANTS = ['main']
MESH_TEXT = '3D box of 1 m, cells 0.1 m: the state is the same everywhere, so the mesh does not matter'
BOUNDARIES = 'inlet: 0.1 m/s, 22 C; outlet: pressure; the four sides slip and let no heat through'
FIGURE = 'Predicted mean vote of the two runs against the equations of the standard.'
NOTES = '''The reference comes from an own program with the equations of the standard. Its table was not at hand, but the validation data of the open pythermalcomfort project, which cite ISO 7730:2005, give for the same
state PMV -0.8 and PPD 16.9 %, and for 1.6 met PMV 0.1 and PPD 5.0 % (rounded to one digit).'''


def spec(variant, kind):
    sit = {'clothing': '0.5', 'metabolicRate': '1.2', 'extWork': '0', 'Trad': '295.15', 'relHumidity': '60', 'writeControl': 'writeTime'}
    return {'form': '3D', 'ops': [G.box([0, 0, 0], [1, 1, 1], ['inlet', 'outlet', 'wall', 'wall', 'wall', 'wall'])], 'types': {'wall': 'wall', 'inlet': 'patch', 'outlet': 'patch'}, 'mesh': {'maxCellSize': 0.1},
            'cores': 1, 'threads': 1, 'limitMinutes': 5,
            'setup': [('physics.flow', 'compressible'), ('physics.turbulence', 'laminar'), ('physics.molWeight', 28.96), ('physics.Cp', 1005.0), ('boundaries.inlet.role', 'velocityInlet'), ('boundaries.inlet.speed', 0.1),
                      ('boundaries.inlet.T', 295.15), ('boundaries.outlet.role', 'pressureOutlet'), ('boundaries.wall.motion', 'slip'), ('initial.T', 295.15), ('initial.U', [0.1, 0, 0]),
                      ('add', {'table': 'functionObject', 'name': 'comfort', 'entry': 'comfort1', 'values': sit}), ('run.iterations', 20), ('run.writeEvery', 20)],
            'view': {'field': 'PMV', 'label': 'predicted mean vote', 'unit': '-', 'normal': [0, 0, 1], 'whole': [0, 1, 0, 1], 'detail': [0, 1, 0, 1], 'range': [-1, 0]}}


def post(ctx):
    v, d = ctx.field(ctx.time, 'PMV'), ctx.field(ctx.time, 'PPD')
    return {'values': {'PMV(22 C)': float(v.mean())}, 'more': {'share of dissatisfied people, PPD (%), exact 16.9': float(d.mean()), 'spread of PMV over the box': float(np.ptp(v))}, 'curves': {'pmv': {'x': [0], 'y': [v.mean()]}}}


def figure(ax, res):
    import report as RP
    ax.axhline(-0.753, color='k', lw=1.2, label='equations of the standard')
    for i, ((v, k), q) in enumerate(res.items()):
        ax.plot([i], q['curves']['pmv']['y'], ls='none', marker={'cut': 's', 'snapped': 'o'}[k], mfc='none', ms=9, color=RP.STYLE[k]['color'], label=RP.STYLE[k]['label'])
    ax.set_xticks([]), ax.set_xlim(-0.5, 1.5), ax.set_ylim(-1, 0), ax.set_ylabel('predicted mean vote (-)')
    ax.legend(frameon=False)
