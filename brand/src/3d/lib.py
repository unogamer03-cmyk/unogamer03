import bpy, math, os
from mathutils import Vector, Euler

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
TEX = os.path.join(ROOT, 'assets', 'tex')
ASSETS = os.path.join(ROOT, 'assets')

def hexrgb(h, a=1.0):
    h = h.lstrip('#')
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*lin, a)

def reset(w=1920, h=1080, samples=128):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.cycles.samples = samples
    s.cycles.use_denoising = False
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = 0.02
    s.cycles.sample_clamp_indirect = 3.0
    s.cycles.blur_glossy = 1.0
    s.cycles.max_bounces = 8
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.resolution_percentage = 100
    s.render.film_transparent = False
    try:
        s.view_settings.view_transform = 'AgX'
        s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        s.view_settings.view_transform = 'Filmic'
        s.view_settings.look = 'Medium High Contrast'
    s.render.image_settings.file_format = 'PNG'
    world = bpy.data.worlds.new('W'); s.world = world; world.use_nodes = True
    return s

def world_color(col='#0B0812', strength=0.3):
    nt = bpy.context.scene.world.node_tree
    bg = nt.nodes['Background']
    bg.inputs[0].default_value = hexrgb(col)
    bg.inputs[1].default_value = strength

def img_node(nt, name, non_color=False, extension='CLIP'):
    n = nt.nodes.new('ShaderNodeTexImage')
    n.image = bpy.data.images.load(os.path.join(TEX, name + '.png') if not os.path.isabs(name) else name, check_existing=True)
    if non_color:
        n.image.colorspace_settings.name = 'Non-Color'
    n.extension = extension
    n.interpolation = 'Cubic'
    return n

def mat_print(name, tex, rough=0.55, spec=0.3, foil_mask=None, foil_col='#C9AEF2', foil_rough=0.18,
              coat=0.0, bump_noise=0.0, emission=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    t = img_node(nt, tex)
    p.inputs['Roughness'].default_value = rough
    try:
        p.inputs['Specular IOR Level'].default_value = spec
    except KeyError:
        pass
    if coat:
        p.inputs['Coat Weight'].default_value = coat
        p.inputs['Coat Roughness'].default_value = 0.08
    if foil_mask:
        # spot-UV gloss: mask drives roughness + slight emboss only; printed colours stay untouched
        mk = img_node(nt, foil_mask, non_color=True)
        nt.links.new(t.outputs['Color'], p.inputs['Base Color'])
        rmap = nt.nodes.new('ShaderNodeMapRange')
        rmap.inputs['To Min'].default_value = rough; rmap.inputs['To Max'].default_value = foil_rough
        nt.links.new(mk.outputs['Color'], rmap.inputs['Value'])
        nt.links.new(rmap.outputs['Result'], p.inputs['Roughness'])
        cw = nt.nodes.new('ShaderNodeMath'); cw.operation = 'MULTIPLY'; cw.inputs[1].default_value = 1.0
        nt.links.new(mk.outputs['Color'], cw.inputs[0]); nt.links.new(cw.outputs[0], p.inputs['Coat Weight'])
        p.inputs['Coat Roughness'].default_value = 0.06
        bmp = nt.nodes.new('ShaderNodeBump'); bmp.inputs['Strength'].default_value = 0.12; bmp.inputs['Distance'].default_value = 0.0001
        nt.links.new(mk.outputs['Color'], bmp.inputs['Height'])
        nt.links.new(bmp.outputs['Normal'], p.inputs['Normal'])
        nt.links.new(bmp.outputs['Normal'], p.inputs['Coat Normal'])
    else:
        nt.links.new(t.outputs['Color'], p.inputs['Base Color'])
    if bump_noise:
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 900; nz.inputs['Detail'].default_value = 8
        b2 = nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = bump_noise; b2.inputs['Distance'].default_value = 0.0005
        nt.links.new(nz.outputs['Fac'], b2.inputs['Height'])
        if not foil_mask:
            nt.links.new(b2.outputs['Normal'], p.inputs['Normal'])
    if emission:
        nt.links.new(t.outputs['Color'], p.inputs['Emission Color'])
        p.inputs['Emission Strength'].default_value = emission
    nt.links.new(t.outputs['Alpha'], p.inputs['Alpha'])
    return m

def mat_solid(name, col, rough=0.5, metal=0.0, spec=0.5, coat=0.0, trans=0.0, emission=0.0, ecol=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = hexrgb(col)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    try:
        p.inputs['Specular IOR Level'].default_value = spec
    except KeyError:
        pass
    if coat:
        p.inputs['Coat Weight'].default_value = coat
    if trans:
        p.inputs['Transmission Weight'].default_value = trans
    if emission:
        p.inputs['Emission Color'].default_value = hexrgb(ecol or col)
        p.inputs['Emission Strength'].default_value = emission
    return m

def mat_floor(name, col='#120E19', rough=0.6, noise_scale=6.0, var=0.15, bump=0.08):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = noise_scale; nz.inputs['Detail'].default_value = 10
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    c = hexrgb(col)
    ramp.color_ramp.elements[0].color = tuple([x * (1 - var) for x in c[:3]] + [1])
    ramp.color_ramp.elements[1].color = tuple([min(1, x * (1 + var)) for x in c[:3]] + [1])
    nt.links.new(nz.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], p.inputs['Base Color'])
    rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = rough - 0.15; rr.inputs['To Max'].default_value = rough + 0.15
    nt.links.new(nz.outputs['Fac'], rr.inputs['Value']); nt.links.new(rr.outputs['Result'], p.inputs['Roughness'])
    nz2 = nt.nodes.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 400
    b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = 0.002
    nt.links.new(nz2.outputs['Fac'], b.inputs['Height']); nt.links.new(b.outputs['Normal'], p.inputs['Normal'])
    return m

def plane(name, w, h, loc=(0, 0, 0), rot=(0, 0, 0), mat=None, thick=0.0, mat_edge=None):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name
    o.scale = (w, h, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = Euler([math.radians(a) for a in rot])
    o.location = loc
    if mat:
        o.data.materials.append(mat)
    if thick:
        if mat_edge:
            o.data.materials.append(mat_edge)
        sm = o.modifiers.new('solid', 'SOLIDIFY'); sm.thickness = thick; sm.offset = -1
        if mat_edge:
            sm.material_offset_rim = 1
            sm.material_offset = 1
    return o

def card_back_face(o, back_mat):
    """solidify: back side uses material slot offset; here back face gets same slot - acceptable"""
    pass

def area(name, loc, look=(0, 0, 0), size=1.0, power=200, col='#FFFFFF', shape='RECTANGLE', sx=None, sy=None):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = power; l.color = hexrgb(col)[:3]
    l.shape = shape
    if shape == 'RECTANGLE':
        l.size = sx or size; l.size_y = sy or size
    else:
        l.size = size
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o)
    o.location = loc; aim(o, look)
    return o

def point(name, loc, power=50, col='#FFFFFF', radius=0.05):
    l = bpy.data.lights.new(name, 'POINT'); l.energy = power; l.color = hexrgb(col)[:3]; l.shadow_soft_size = radius
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o); o.location = loc
    return o

def aim(o, target):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def camera(loc, look, lens=50, dof=None, fstop=2.8, shift=(0, 0)):
    c = bpy.data.cameras.new('Cam'); c.lens = lens
    o = bpy.data.objects.new('Cam', c); bpy.context.collection.objects.link(o)
    o.location = loc; aim(o, look)
    c.shift_x, c.shift_y = shift
    if dof is not None:
        c.dof.use_dof = True; c.dof.focus_distance = dof; c.dof.aperture_fstop = fstop
    bpy.context.scene.camera = o
    return o

def cylinder(name, r, h, loc, mat, verts=96, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts)
    o = bpy.context.active_object; o.name = name
    o.rotation_euler = Euler([math.radians(a) for a in rot])
    o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    return o

def bevel_box(name, size, loc, mat, bevel=0.002, rot=(0, 0, 0), segs=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = Euler([math.radians(a) for a in rot]); o.location = loc
    if bevel:
        b = o.modifiers.new('bev', 'BEVEL'); b.width = bevel; b.segments = segs
    if mat:
        o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    try:
        o.data.use_auto_smooth = True
    except Exception:
        pass
    return o

def render(path):
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)

def cyc(name, col='#140F1E', rough=0.45, w=6, depth=4, height=3, radius=0.6):
    """seamless studio backdrop: floor + curved wall"""
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    prof = []
    prof.append((-depth, 0))
    n = 16
    for i in range(n + 1):
        a = math.pi / 2 * i / n
        prof.append((depth*0 + radius * math.sin(a) - radius + 0 + 2.0, radius - radius * math.cos(a)))
    prof.append((2.0, height))
    rows = []
    for x in (-w / 2, w / 2):
        rows.append([bm.verts.new((x, y, z)) for (y, z) in prof])
    for i in range(len(prof) - 1):
        bm.faces.new((rows[0][i], rows[1][i], rows[1][i + 1], rows[0][i + 1]))
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    o.data.materials.append(mat_floor(name + 'm', col, rough, 2.0, 0.08, 0.02))
    for p in o.data.polygons:
        p.use_smooth = True
    return o

def rope(name, pts, radius, mat):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    cu.bevel_depth = radius; cu.bevel_resolution = 6
    o = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(o)
    o.data.materials.append(mat)
    return o

def bag(name, w, d, h, loc, rotz, front_mat, side_mat, inner_mat, handle_mat):
    from mathutils import Matrix
    objs = []
    hw, hd = w / 2, d / 2
    # front (faces -Y)
    objs.append(plane(name + 'F', w, h, (0, -hd, h / 2), (90, 0, 0), front_mat, .0012, side_mat))
    objs.append(plane(name + 'B', w, h, (0, hd, h / 2), (90, 0, 180), side_mat, .0012))
    objs.append(plane(name + 'L', d, h, (-hw, 0, h / 2), (90, 0, -90), side_mat, .0012))
    objs.append(plane(name + 'R', d, h, (hw, 0, h / 2), (90, 0, 90), side_mat, .0012))
    objs.append(plane(name + 'Bot', w, d, (0, 0, 0.004), (0, 0, 0), inner_mat))
    # inner lining near top
    objs.append(plane(name + 'IF', w - .004, .06, (0, -hd + .0015, h - .03), (90, 0, 0), inner_mat))
    objs.append(plane(name + 'IB', w - .004, .06, (0, hd - .0015, h - .03), (90, 0, 180), inner_mat))
    hx = w * 0.22
    for sy, tag in ((-hd - .0015, 'h1'), (hd + .0015, 'h2')):
        objs.append(rope(name + tag, [(-hx, sy, h - .03), (-hx * .8, sy, h + .07), (0, sy, h + .11), (hx * .8, sy, h + .07), (hx, sy, h - .03)], .0035, handle_mat))
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    for o in objs:
        o.parent = root
    root.location = loc; root.rotation_euler = (0, 0, math.radians(rotz))
    return root

def box(name, w, d, h, loc, rotz, top_mat, side_mat, lid_h=0.03):
    base = bevel_box(name + 'base', (w - .004, d - .004, h - .005), (0, 0, (h - .005) / 2), side_mat, .0015)
    lid = bevel_box(name + 'lid', (w, d, lid_h), (0, 0, h - lid_h / 2), side_mat, .0015)
    top = plane(name + 'top', w - .002, d - .002, (0, 0, h + .0004), (0, 0, 0), top_mat)
    root = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(root)
    for o in (base, lid, top):
        o.parent = root
    root.location = loc; root.rotation_euler = (0, 0, math.radians(rotz))
    return root

def mug(name, loc, rotz, tex_mat, inner_mat, r=.042, h=.098, n=128):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    uv = bm.loops.layers.uv.new()
    t = .0035
    rings = [(r, 0.0), (r, h), (r - t, h), (r - t, .006)]
    vs = []
    for rr, z in rings:
        vs.append([bm.verts.new((rr * math.cos(2 * math.pi * i / n), rr * math.sin(2 * math.pi * i / n), z)) for i in range(n)])
    for k in range(len(rings) - 1):
        for i in range(n):
            j = (i + 1) % n
            f = bm.faces.new((vs[k][i], vs[k][j], vs[k + 1][j], vs[k + 1][i]))
            f.material_index = 0 if k == 0 else 1
            for lp in f.loops:
                co = lp.vert.co
                a = math.atan2(co.y, co.x) / (2 * math.pi) + .5
                if j == 0 and lp.vert in (vs[k][0], vs[k + 1][0]):
                    a = 1.0
                lp[uv].uv = (a, co.z / h)
    bot = bm.faces.new(list(reversed(vs[3]))); bot.material_index = 1
    base = bm.faces.new(list(reversed(vs[0]))); base.material_index = 1
    bm.normal_update(); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    o.data.materials.append(tex_mat); o.data.materials.append(inner_mat)
    for p in o.data.polygons:
        p.use_smooth = True
    bv = o.modifiers.new('bev', 'BEVEL'); bv.width = .0012; bv.segments = 3; bv.limit_method = 'ANGLE'
    hd = rope(name + 'h', [(0, r - .002, h * .8), (0, r + .03, h * .78), (0, r + .036, h * .5), (0, r + .03, h * .22), (0, r - .002, h * .2)], .0055, inner_mat)
    hd.parent = o
    o.location = loc; o.rotation_euler = (0, 0, math.radians(rotz))
    return o

def standard_view():
    s = bpy.context.scene
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'

def mat_emit_mask(name, tex, mask, strength=6.0, rough=0.4):
    """printed panel whose masked areas glow (backlit acrylic)"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    t = img_node(nt, tex); mk = img_node(nt, mask, non_color=True)
    nt.links.new(t.outputs['Color'], p.inputs['Base Color'])
    nt.links.new(t.outputs['Color'], p.inputs['Emission Color'])
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = strength
    nt.links.new(mk.outputs['Color'], mul.inputs[0]); nt.links.new(mul.outputs[0], p.inputs['Emission Strength'])
    p.inputs['Roughness'].default_value = rough
    return m
