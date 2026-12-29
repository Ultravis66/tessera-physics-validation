"""Case files for the stand-alone solvers, which have no form in the GUI: a head, a field, a control file."""


def head(name, cls='dictionary', where='system'):
    return 'FoamFile\n{\n    format      ascii;\n    class       %s;\n    location    "%s";\n    object      %s;\n}\n\n' % (cls, where, name)


def file(path, body):
    where, name = path.rsplit('/', 1)
    return {path: head(name, where=where) + body.strip() + '\n'}


def field(name, dimensions, start, patches):
    """A start field. start: '0' or '(0 0 0)'; patches: {name or "a|b": 'type fixedValue; value uniform 0;'}"""
    rows = ''.join('    %s\n    {\n        %s\n    }\n' % ('"(%s)"' % k if '|' in k else k, v) for k, v in patches.items())
    return {'0/' + name: head(name, 'volVectorField' if '(' in start else 'volScalarField', '0') + 'dimensions      [%s];\n\ninternalField   uniform %s;\n\nboundaryField\n{\n%s}\n' % (dimensions, start, rows)}


def control(solver, end, step, every, more=''):
    """system/controlDict; every: time between two saved states."""
    return file('system/controlDict', 'application     %s;\nstartFrom       startTime;\nstartTime       0;\nstopAt          endTime;\nendTime         %g;\ndeltaT          %g;\nwriteControl    runTime;\n'
                'writeInterval   %g;\npurgeWrite      0;\nwriteFormat     binary;\nwritePrecision  10;\ntimeFormat      general;\ntimePrecision   8;\nrunTimeModifiable true;\n%s' % (solver, end, step, every, more))
