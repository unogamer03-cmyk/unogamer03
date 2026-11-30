import sys, os, random; sys.path.insert(0, os.path.dirname(__file__))
from lib import *
S = int(os.environ.get('SAMPLES', 128)); W=int(os.environ.get('W',1920)); H=int(os.environ.get('H',1080))
reset(W, H, S); world_color('#120A26', 0.6)
bpy.context.scene.view_settings.view_transform='Standard'; bpy.context.scene.view_settings.look='None'
random.seed(7)
# wet asphalt
plane('ground', 200, 200, (0, 0, 0), mat=mat_floor('asphalt', '#0D0B12', 0.18, 40, 0.3, 0.15))
metal = mat_solid('metal', '#17141F', .35, .8)
# billboard 12 x 6 m, bottom at 7 m
bb = plane('face', 12, 6, (0, 0, 10), (90, 0, 0), mat_print('bbm', 'billboard', .4, .3, emission=1.0), .05, metal)
bevel_box('frame', (12.5, .45, 6.5), (0, .3, 10), metal, .05)
cylinder('pole', .45, 7.2, (0, .6, 3.6), metal, 48)
bevel_box('walk', (12.5, 1.2, .12), (0, -.4, 6.85), metal, .02)
for x in (-4, 0, 4):
    bevel_box(f'lamp{x}', (.9, .25, .18), (x, -.9, 13.3), metal, .02)
# city blocks with lit windows
win = mat_solid('win', '#FFD9A8', .5, emission=6, ecol='#FFD2A0')
winv = mat_solid('winv', '#B48DEB', .5, emission=8, ecol='#B48DEB')
bldg = mat_solid('bldg', '#0E0B15', .7)
for i in range(34):
    x = random.uniform(-110, 110); y = random.uniform(70, 170)
    if abs(x) < 8 and y < 40: continue
    w = random.uniform(6, 14); h = random.uniform(18, 85)
    bevel_box(f'b{i}', (w, w, h), (x, y, h / 2), bldg, 0)
    for k in range(random.randint(10, 40)):
        plane(f'w{i}_{k}', .7, 1.0, (x + random.uniform(-w/2.4, w/2.4), y - w/2 - .02, random.uniform(2, h - 2)), (90, 0, 0), win if random.random() > .2 else winv)
# street lights bokeh
for k in range(16):
    point(f'sl{k}', (random.uniform(-40, 40), random.uniform(-25, 12), random.uniform(4, 6)), 400, random.choice(['#FFC98A', '#B48DEB', '#FFFFFF']), .3)
area('moon', (-30, -40, 40), (0, 0, 8), size=20, power=8000, col='#7B6BD6')
area('glow', (0, -3, 0.3), (0, 0, 5), sx=14, sy=3, power=900, col='#6E43B5')
camera((-8.5, -27, 1.6), (0.8, 0, 8.4), lens=30, dof=28, fstop=1.6)
render(os.path.join(ROOT, 'renders', 'billboard.png'))
