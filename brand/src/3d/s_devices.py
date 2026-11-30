import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lib import *
S = int(os.environ.get('SAMPLES', 128)); W=int(os.environ.get('W',1920)); H=int(os.environ.get('H',1080))
reset(W, H, S); world_color('#0B0812', 0.08); standard_view()
cyc('cyc', '#0F0B16', 0.35)
alu = mat_solid('alu', '#2A2534', .28, .9)
black = mat_solid('blk', '#050407', .3)
def screen(name, tex, strength=1.0):
    m = mat_print(name, tex, .15, .5, emission=strength); return m
# laptop
lw, ld = .31, .215
base = bevel_box('base', (lw, ld, .011), (0, 0, .0055), alu, .003, segs=4)
plane('kbd', lw * .86, ld * .42, (0, .03, .0112), mat=mat_solid('kb', '#0c0a10', .6))
lid = bpy.data.objects.new('lid', None); bpy.context.collection.objects.link(lid); lid.location = (0, ld / 2, .011)
l1 = bevel_box('lidb', (lw, .006, ld), (0, 0, ld / 2), alu, .003, segs=4); l1.parent = lid
l2 = plane('bez', lw - .004, ld - .004, (0, -.0032, ld / 2), (90, 0, 0), black); l2.parent = lid
l3 = plane('scr', lw - .018, (lw - .018) * .625, (0, -.0034, ld / 2 + .002), (90, 0, 0), screen('lap', 'laptop', 1.0)); l3.parent = lid
lid.rotation_euler = (math.radians(-12), 0, 0)
# phones
def phone(name, tex, loc, rot):
    pw, ph = .0716, .1476
    b = bevel_box(name, (pw, ph, .0082), (0, 0, 0), mat_solid(name + 'f', '#1a1622', .25, .9), .009, segs=10)
    sc = plane(name + 's', pw - .004, ph - .004, (0, 0, .0042), (0, 0, 0), screen(name + 'm', tex, 1.0))
    sc.parent = b
    b.location = loc; b.rotation_euler = Euler([math.radians(a) for a in rot])
    return b
phone('p1', 'phone1', (.235, -.03, .085), (72, 0, -14))
bevel_box('stand', (.05, .05, .006), (.235, .005, .003), alu, .002)
phone('p2', 'phone2', (-.215, -.13, .0042), (0, 0, 24))
area('key', (-.8, -.7, .9), (0, 0, .08), sx=1.2, sy=.8, power=40, col='#FFF3EA')
area('rim', (.8, .8, .5), (0, 0, .08), sx=.9, sy=.5, power=60, col='#8A5BCD')
area('back', (0, 1.2, .3), (0, 0, .1), sx=2, sy=.4, power=22, col='#6E43B5')
camera((.0, -.78, .30), (.0, 0, .085), lens=45, dof=.8, fstop=4)
render(os.path.join(ROOT, 'renders', 'devices.png'))
