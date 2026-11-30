import sys, os, random; sys.path.insert(0, os.path.dirname(__file__))
from lib import *
S = int(os.environ.get('SAMPLES', 128)); W=int(os.environ.get('W',1920)); H=int(os.environ.get('H',1080))
reset(W, H, S); world_color('#0B0812', 0.05); standard_view()
floor = plane('floor', 20, 20, (0, 0, 0), mat=mat_floor('terrazzo', '#2A2432', 0.12, 25, 0.2, 0.02))
wallm = mat_solid('wall', '#17131F', .55)
# back feature wall with backlit logo
plane('feature', 6, 3.3, (0, 3, 1.75), (90, 0, 0), mat_emit_mask('fw', 'wall', 'wall_mask', 2.2), .04, wallm)
plane('backwall', 14, 4, (0, 3.05, 2), (90, 0, 0), wallm)
# vertical fluted panels left/right
flute = mat_solid('flute', '#221B2E', .5)
for i in range(26):
    cylinder(f'fl{i}', .045, 3.6, (-5.6 + i * .09, 2.95, 1.8), flute, 24)
    cylinder(f'fr{i}', .045, 3.6, (3.35 + i * .09, 2.95, 1.8), flute, 24)
# LED blades at 72 deg
led = mat_solid('led', '#C9AEF2', .5, emission=30)
for x in (-3.6, -3.35, 3.4):
    bevel_box(f'blade{x}', (.03, .03, 3.6), (x, 2.9, 1.8), led, 0, rot=(0, 18, 0))
# reception desk: white solid surface with violet LED kick
desk = bevel_box('desk', (3.4, .85, 1.05), (0, 1.2, .55), mat_solid('desk', '#F2EEF7', .25, coat=.5), .06, segs=6)
bevel_box('desktop', (3.6, 1.0, .05), (0, 1.15, 1.1), mat_solid('dtop', '#0E0B14', .2, coat=1), .02)
bevel_box('kick', (3.3, .02, .03), (0, .76, .08), led, 0)
plane('deskbrand', 1.4, .32, (0, .772, .62), (90, 0, 0), mat_print('wm', os.path.join(ASSETS, 'wordmark.png'), .4, .3))
# pendant lights
for x in (-1.0, 0, 1.0):
    cylinder(f'cord{x}', .004, .9, (x * 1.3, .3, 3.55), mat_solid('cord', '#111111', .5), 8)
    bpy.ops.mesh.primitive_torus_add(major_radius=.28, minor_radius=.018, location=(x * 1.3, .3, 3.1))
    o = bpy.context.active_object; o.data.materials.append(mat_solid(f'ring{x}', '#FFF1E4', .3, emission=18, ecol='#FFF1E4'))
# lounge chairs (simple soft forms)
vel = mat_solid('velvet', '#4B2391', .85)
for x, r in ((3.3, -25), (4.5, -10)):
    bevel_box(f'seat{x}', (.85, .85, .42), (x, -.2, .21), vel, .12, rot=(0, 0, r), segs=8)
    bevel_box(f'back{x}', (.85, .22, .55), (x + .12, .2, .62), vel, .1, rot=(0, 0, r), segs=8)
cylinder('table', .4, .45, (3.8, -1.2, .225), mat_solid('tbl', '#0E0B14', .15, coat=1), 64)
area('ceil', (0, 0, 3.9), (0, 0, 0), sx=6, sy=4, power=180, col='#FFF3EA')
area('rim', (5, -3, 2.5), (0, 2, 1.5), size=2, power=150, col='#B48DEB')
camera((-2.4, -5.6, 1.45), (.2, 2, 1.45), lens=28, dof=6.3, fstop=4)
render(os.path.join(ROOT, 'renders', 'interior.png'))
