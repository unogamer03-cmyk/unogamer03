# Portrait (9:16) cameras for the brand kit scenes in brand/src/3d (branch claude/stoic-mendel-fmf7qc).
# Copy next to lib.py and s_*.py, then: SCENE=interior W=1260 H=2240 SAMPLES=112 OUT=out.png blender -b -P portrait.py
# Usage: SCENE=interior W=.. H=.. SAMPLES=.. OUT=path blender -b -P portrait.py
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, lib
CAMS = {
 'interior':  dict(loc=(-1.1,-5.2,1.35), look=(0,3,1.95), lens=26, dof=6.4, fstop=4),
 'facade':    dict(loc=(-2.2,-14.5,1.0), look=(0.7,0,5.6), lens=24, dof=14.5, fstop=4),
 'packaging': dict(loc=(-.05,-1.25,.44), look=(-.06,0,.12), lens=40, dof=1.4, fstop=3.2),
 'devices':   dict(loc=(.33,-.36,.19), look=(.232,-.03,.085), lens=50, dof=.36, fstop=2.8),
 'billboard': dict(loc=(-6.5,-24,1.4), look=(0.8,0,8.6), lens=26, dof=25, fstop=1.8),
 'stationery':dict(loc=(.13,-.40,.62), look=(.12,.03,0), lens=36, dof=.75, fstop=3.2),
 'merch':     dict(loc=(-.03,-.64,.38), look=(-.03,0,.045), lens=46, dof=.70, fstop=3.2),
}
scene = os.environ['SCENE']; c = CAMS[scene]
_cam = lib.camera
def camera(*a, **k):
    o = _cam(c['loc'], c['look'], lens=c['lens'], dof=c['dof'], fstop=c['fstop'])
    s = bpy.context.scene
    s.cycles.use_denoising = False
    s.render.threads_mode = 'AUTO'
    return o
def render(path):
    bpy.context.scene.render.filepath = os.environ['OUT']
    bpy.ops.render.render(write_still=True)
lib.camera = camera; lib.render = render
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f's_{scene}.py')).read()
g = {'__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), f's_{scene}.py'), '__name__': '__main__'}
exec(compile(src, g['__file__'], 'exec'), g)
