import sys, os, random; sys.path.insert(0, os.path.dirname(__file__))
from lib import *
S = int(os.environ.get('SAMPLES', 128)); W=int(os.environ.get('W',1920)); H=int(os.environ.get('H',1080))
reset(W, H, S); world_color('#1B1035', 0.9); standard_view()
random.seed(3)
plane('ground', 120, 120, (0, 0, 0), mat=mat_floor('paving', '#2A2433', 0.35, 30, 0.25, 0.1))
plane('sidewalk', 30, 4, (0, -2, .12), mat=mat_floor('pav2', '#3B3446', 0.5, 60, 0.2, 0.1), thick=.12)
acp = mat_solid('acp', '#0E0C13', .32, .6, coat=.4)
# building mass
bevel_box('upper', (16, 8, 4.2), (0, 4, 6.9), acp, .03)
for sx in (-7.8, 7.8):
    bevel_box(f'side{sx}', (.4, 8, 4.8), (sx, 4, 2.4), acp, .02)
plane('ceil', 15.2, 5.2, (0, 2.6, 4.78), (180, 0, 0), mat_solid('ceilm', '#1d1828', .8))
# sign band
plane('sign', 12, 2.1, (0, -.06, 6.6), (90, 0, 0), mat_emit_mask('signm', 'sign', 'sign_mask', 5.0), .05, acp)
bevel_box('canopy', (16.4, 1.4, .25), (0, -.6, 5.3), acp, .02)
# LED line under canopy
bevel_box('led', (16, .05, .05), (0, -1.28, 5.17), mat_solid('ledm', '#B48DEB', .5, emission=25), 0)
# glazing with warm interior
glass = mat_solid('glass', '#1a1426', .04, spec=.8, trans=.85)
interior = mat_solid('intwall', '#2a2140', .6, emission=.0)
for i, x in enumerate([-6, -3, 0, 3, 6]):
    plane(f'g{i}', 2.85, 4.6, (x, -.02, 2.42), (90, 0, 0), glass)
    bevel_box(f'mul{i}', (.12, .12, 4.8), (x - 1.47, -.05, 2.42), acp, .01)
bevel_box('mul_end', (.12, .12, 4.8), (7.47, -.05, 2.42), acp, .01)
# interior scene: back wall with glowing logo + warm ceiling lights
plane('iw', 15, 4.6, (0, 5, 2.4), (90, 0, 0), mat_emit_mask('iwm', 'wall', 'wall_mask', 4.0))
plane('ifloor', 15, 5, (0, 2.5, .01), mat=mat_solid('if', '#d8d0e4', .2))
for x in range(-6, 7, 2):
    area(f'dl{x}', (x, 2.5, 4.6), (x, 2.5, 0), size=.4, power=90, col='#FFE4C8', shape='DISK')
bevel_box('desk', (3.2, .9, 1.05), (0, 3.2, .53), mat_solid('dk', '#F3EFF9', .3), .05)
# planters
for x in (-7.6, 7.6):
    cylinder(f'pl{x}', .45, .9, (x, -1.6, .57), acp, 48)
    bpy.ops.mesh.primitive_ico_sphere_add(radius=.6, subdivisions=3, location=(x, -1.6, 1.5))
    o = bpy.context.active_object; o.scale = (1, 1, 1.3); o.data.materials.append(mat_solid('leaf', '#1e3a28', .7))
# dusk sky light
area('sky', (-10, -25, 25), (0, 0, 4), size=30, power=9000, col='#8E7BD9')
w_=area('warm', (12, -12, 3), (0, 0, 4), size=6, power=1500, col='#FFB884'); w_.visible_glossy=False
camera((-9.5, -17, 1.7), (0.5, 0, 4.2), lens=30, dof=17, fstop=4)
render(os.path.join(ROOT, 'renders', 'facade.png'))
