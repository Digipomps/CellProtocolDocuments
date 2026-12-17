"""Skipsverftet: detaljerte skip, folk og vrakrester for romslaget (Blender 5.1, hodeløs).

Designspråk: ../../DESIGNSPRAAK.md (Moebius / Giménez). Alt er laget her fra enkle former;
ingenting er kopiert fra referansebildene.

Bruk:
  Blender --background --factory-startup --python skipsverft.py -- <utmappe> <ark> [samples]
ark: flaate-a | flaate-b | folk | vrak | eksport
Skriver <utmappe>/modellark-<ark>.png, eller for eksport én .glb per modell og telling.json
"""
import bpy, bmesh, math, random, sys
from mathutils import Vector, Matrix, Euler

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, ARK = argv[:2]
SAMPLES = int(argv[2]) if len(argv) > 2 else 48
random.seed(23)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'; prefs.get_devices()
    for d in prefs.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as ex:
    print("GPU ikke tilgjengelig:", ex)
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'

# ---------------- materialer ----------------
def _nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out

def mat_plain(name, col, metal=0.0, rough=0.5, emit=None, es=0.0):
    m, nt, out = _nodes(name)
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = col
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = emit
        b.inputs['Emission Strength'].default_value = es
    nt.links.new(b.outputs['BSDF'], out.inputs['Surface'])
    return m

def mat_emit(name, col, s):
    m, nt, out = _nodes(name)
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs['Color'].default_value = col; e.inputs['Strength'].default_value = s
    nt.links.new(e.outputs['Emission'], out.inputs['Surface'])
    return m

def mat_glass(name, col, s):
    """Kuppelglass: oransje glød innenfra, litt speiling."""
    m, nt, out = _nodes(name)
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = (0.05, 0.03, 0.02, 1)
    b.inputs['Roughness'].default_value = 0.05
    b.inputs['Coat Weight'].default_value = 1.0
    b.inputs['Emission Color'].default_value = col
    b.inputs['Emission Strength'].default_value = s
    nt.links.new(b.outputs['BSDF'], out.inputs['Surface'])
    return m

def mat_hull(name, base, alt, line, window=(1.0, 0.55, 0.2, 1), scale=1.0, wdens=0.82, metal=0.55, stripes=False):
    """Skrog med panellinjer (to murverk i kryss), plater i to toner og rader av lys."""
    m, nt, out = _nodes(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    b1 = nt.nodes.new('ShaderNodeTexBrick')
    b1.inputs['Color1'].default_value = base; b1.inputs['Color2'].default_value = alt
    b1.inputs['Mortar'].default_value = line
    b1.inputs['Scale'].default_value = 1.0
    b1.inputs['Mortar Size'].default_value = 0.012
    b1.inputs['Brick Width'].default_value = 0.55; b1.inputs['Row Height'].default_value = 0.32
    b1.inputs['Mortar Size'].default_value = 0.008
    nt.links.new(mp.outputs['Vector'], b1.inputs['Vector'])
    mp2 = nt.nodes.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (scale * 2.7, scale * 2.7, scale * 2.7)
    mp2.inputs['Rotation'].default_value = (0, math.radians(90), math.radians(90))
    nt.links.new(tc.outputs['Object'], mp2.inputs['Vector'])
    b2 = nt.nodes.new('ShaderNodeTexBrick')
    b2.inputs['Color1'].default_value = (1, 1, 1, 1); b2.inputs['Color2'].default_value = (0.94, 0.94, 0.96, 1)
    b2.inputs['Mortar'].default_value = (0.62, 0.63, 0.68, 1)
    b2.inputs['Mortar Size'].default_value = 0.02
    nt.links.new(mp2.outputs['Vector'], b2.inputs['Vector'])
    mul = nt.nodes.new('ShaderNodeMix'); mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
    mul.inputs['Factor'].default_value = 1.0
    nt.links.new(b1.outputs['Color'], mul.inputs[6]); nt.links.new(b2.outputs['Color'], mul.inputs[7])
    col_out = mul.outputs[2]
    if stripes:  # mørke striper på angriperne
        wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 0.18
        wv.inputs['Distortion'].default_value = 3.5; wv.inputs['Detail'].default_value = 1.5; wv.inputs['Scale'].default_value = 0.09
        nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].position = 0.62; ramp.color_ramp.elements[0].color = (1, 1, 1, 1)
        ramp.color_ramp.elements[1].position = 0.66; ramp.color_ramp.elements[1].color = (0.18, 0.12, 0.1, 1)
        nt.links.new(wv.outputs['Fac'], ramp.inputs['Fac'])
        mul2 = nt.nodes.new('ShaderNodeMix'); mul2.data_type = 'RGBA'; mul2.blend_type = 'MULTIPLY'
        mul2.inputs['Factor'].default_value = 1.0
        nt.links.new(col_out, mul2.inputs[6]); nt.links.new(ramp.outputs['Color'], mul2.inputs[7])
        col_out = mul2.outputs[2]
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.6 * scale
    nz.inputs['Detail'].default_value = 6
    nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    wr = nt.nodes.new('ShaderNodeValToRGB')
    wr.color_ramp.elements[0].position = 0.35; wr.color_ramp.elements[0].color = (0.72, 0.70, 0.68, 1)
    wr.color_ramp.elements[1].position = 0.7; wr.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(nz.outputs['Fac'], wr.inputs['Fac'])
    mw = nt.nodes.new('ShaderNodeMix'); mw.data_type = 'RGBA'; mw.blend_type = 'MULTIPLY'
    mw.inputs['Factor'].default_value = 1.0
    nt.links.new(col_out, mw.inputs[6]); nt.links.new(wr.outputs['Color'], mw.inputs[7])
    col_out = mw.outputs[2]
    bs = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bs.inputs['Metallic'].default_value = metal
    bs.inputs['Roughness'].default_value = 0.72
    nt.links.new(col_out, bs.inputs['Base Color'])
    # vinduer: voronoi-prikker, glisne
    mp3 = nt.nodes.new('ShaderNodeMapping'); mp3.inputs['Scale'].default_value = (scale * 9, scale * 9, scale * 9)
    nt.links.new(tc.outputs['Object'], mp3.inputs['Vector'])
    vo = nt.nodes.new('ShaderNodeTexVoronoi')
    nt.links.new(mp3.outputs['Vector'], vo.inputs['Vector'])
    lt = nt.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = 0.13
    nt.links.new(vo.outputs['Distance'], lt.inputs[0])
    sep = nt.nodes.new('ShaderNodeSeparateColor')
    nt.links.new(vo.outputs['Color'], sep.inputs['Color'])
    gt = nt.nodes.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = wdens
    nt.links.new(sep.outputs[0], gt.inputs[0])
    mm = nt.nodes.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'
    nt.links.new(lt.outputs[0], mm.inputs[0]); nt.links.new(gt.outputs[0], mm.inputs[1])
    ms = nt.nodes.new('ShaderNodeMath'); ms.operation = 'MULTIPLY'; ms.inputs[1].default_value = 4.0
    nt.links.new(mm.outputs[0], ms.inputs[0])
    bs.inputs['Emission Color'].default_value = window
    nt.links.new(ms.outputs[0], bs.inputs['Emission Strength'])
    nt.links.new(bs.outputs['BSDF'], out.inputs['Surface'])
    return m

# Flåte A: sølv og elfenben, oransje lys
A_HULL = mat_hull("A-skrog", (0.86, 0.88, 0.90, 1), (0.78, 0.81, 0.85, 1), (0.14, 0.15, 0.20, 1), scale=0.55, metal=0.12)
A_HULL2 = mat_hull("A-skrog2", (0.90, 0.88, 0.82, 1), (0.80, 0.79, 0.74, 1), (0.14, 0.13, 0.14, 1), scale=0.9, metal=0.1)
A_DARK = mat_plain("A-mørk", (0.10, 0.11, 0.13, 1), metal=0.6, rough=0.5)
A_TRIM = mat_plain("A-ribbe", (0.42, 0.46, 0.52, 1), metal=0.8, rough=0.35)
A_GLASS = mat_glass("A-kuppel", (1.0, 0.55, 0.2, 1), 3.0)
A_ENGINE = mat_emit("A-motor", (0.75, 0.90, 1.0, 1), 18)
A_PORT = mat_emit("A-koøye", (1.0, 0.62, 0.25, 1), 6)
# Flåte B: rødt og rust med striper, gule lys
B_HULL = mat_hull("B-skrog", (0.70, 0.16, 0.10, 1), (0.58, 0.12, 0.08, 1), (0.12, 0.05, 0.04, 1),
                  window=(1.0, 0.85, 0.3, 1), scale=0.8, wdens=0.9, metal=0.08, stripes=True)
B_DARK = mat_plain("B-mørk", (0.12, 0.07, 0.06, 1), metal=0.4)
B_ENGINE = mat_emit("B-motor", (1.0, 0.55, 0.2, 1), 16)

LINES = bpy.data.collections.new("Blekk")
sc.collection.children.link(LINES)
GLOW = bpy.data.collections.new("Glød")
sc.collection.children.link(GLOW)

def put(o, m, glow=False):
    if m is not None:
        o.data.materials.append(m)
    for c in list(o.users_collection): c.objects.unlink(o)
    (GLOW if glow else LINES).objects.link(o)
    return o

def smooth(o, angle=40):
    try:
        bpy.context.view_layer.objects.active = o
        o.select_set(True)
        bpy.ops.object.shade_auto_smooth(angle=math.radians(angle))
        o.select_set(False)
    except Exception:
        for p in o.data.polygons: p.use_smooth = True

class Ship:
    """Samler deler under én rot; alle mål i meter i skipets egen ramme (+x forover, +z opp)."""
    def __init__(self, name):
        self.root = bpy.data.objects.new(name, None)
        LINES.objects.link(self.root)
        self.parts = []
    def add(self, o, m, glow=False, sm=True):
        put(o, m, glow)
        if sm and o.type == 'MESH': smooth(o)
        o.parent = self.root
        self.parts.append(o)
        return o
    def place(self, loc, rot=(0, 0, 0), scale=1.0):
        self.root.location = loc; self.root.rotation_euler = rot; self.root.scale = (scale,) * 3
        return self

# ---------------- byggeklosser ----------------
def pill(S, x0, x1, r, z=0.0, y=0.0, m=A_HULL, squash=(1.0, 1.0), verts=48):
    """Lang pille langs x med runde ender (Moebius-skrog)."""
    L = x1 - x0
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=L, location=((x0 + x1) / 2, y, z),
                                        rotation=(0, math.pi / 2, 0))
    o = bpy.context.object
    o.scale = (squash[1], squash[0], 1)            # lokal x = høyde, lokal y = bredde, lokal z = lengde
    bv = o.modifiers.new("rund", 'BEVEL'); bv.width = r * 0.9; bv.segments = 10; bv.limit_method = 'ANGLE'
    S.add(o, m)
    return o

def bands(S, x0, x1, r, n, z=0.0, y=0.0, squash=(1.0, 1.0), m=A_DARK, w=0.06):
    """Dype fuger rundt skroget."""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 1) / (n + 1)
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 1.005, minor_radius=r * w * 0.3, major_segments=64,
                                         minor_segments=8, location=(x, y, z), rotation=(0, math.pi / 2, 0))
        o = bpy.context.object; o.scale = (squash[1], squash[0], 1)
        S.add(o, m)

def collars(S, x0, x1, r, n, z=0.0, y=0.0, squash=(1.0, 1.0), m=A_HULL2):
    """Svulmende krager: korte, avrundede ledd litt større enn skroget."""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        w = (x1 - x0) / n * random.uniform(0.25, 0.45)
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r * random.uniform(1.05, 1.12), depth=w, location=(x, y, z),
                                            rotation=(0, math.pi / 2, 0))
        o = bpy.context.object; o.scale = (squash[1], squash[0], 1)
        bv = o.modifiers.new("rund", 'BEVEL'); bv.width = w * 0.35; bv.segments = 5
        S.add(o, m)

def softbox(S, loc, size, m=A_HULL2, round_=0.35, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = size
    bv = o.modifiers.new("rund", 'BEVEL'); bv.width = min(size) * round_; bv.segments = 6
    S.add(o, m)
    return o

def portholes(S, x0, x1, r, z, y, angle, n, size, squash=(1.0, 1.0)):
    """Rad med koøyer på skrogflaten i vinkel 'angle' (0 = mot +y)."""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1)
        p = Vector((x, y + r * squash[0] * math.cos(angle) * 1.0, z + r * squash[1] * math.sin(angle)))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=size, location=p, segments=12, ring_count=6)
        S.add(bpy.context.object, A_PORT, glow=True, sm=False)

def dome(S, loc, r, m=A_GLASS, ring=A_TRIM):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=32, ring_count=16)
    o = bpy.context.object; o.scale = (1, 1, 0.7); S.add(o, m)
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r * 0.12, location=loc)
    S.add(bpy.context.object, ring)

def spire(S, base, height, r, up=1, tiers=4, m=A_TRIM):
    """Antennespir med etasjer og kule på tuppen."""
    z = base.z
    for t in range(tiers):
        h = height / tiers
        rr = r * (1 - t / (tiers + 0.5))
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=rr, depth=h, location=(base.x, base.y, z + up * h / 2))
        S.add(bpy.context.object, m)
        bpy.ops.mesh.primitive_torus_add(major_radius=rr * 1.3, minor_radius=rr * 0.25, location=(base.x, base.y, z + up * h))
        S.add(bpy.context.object, A_DARK)
        z += up * h
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=r * 0.25, radius2=0, depth=height * 0.6,
                                    location=(base.x, base.y, z + up * height * 0.3), rotation=(0 if up > 0 else math.pi, 0, 0))
    S.add(bpy.context.object, m)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r * 0.45, location=(base.x, base.y, z + up * height * 0.62))
    S.add(bpy.context.object, A_PORT, glow=True)

def engine(S, x, y, z, r, L, glow=A_ENGINE, m=A_HULL):
    pill(S, x - L, x, r, z=z, y=y, m=m)
    for i in range(5):
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 1.02, minor_radius=r * 0.06, location=(x - L * 0.2 - i * L * 0.12, y, z),
                                         rotation=(0, math.pi / 2, 0))
        S.add(bpy.context.object, A_TRIM)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r * 0.86, depth=r * 0.1, location=(x - L - r * 0.05, y, z),
                                        rotation=(0, math.pi / 2, 0))
    S.add(bpy.context.object, glow, glow=True)
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r * 0.8, radius2=r * 0.1, depth=r * 3, location=(x - L - r * 1.5, y, z),
                                    rotation=(0, -math.pi / 2, 0))
    o = bpy.context.object
    m2 = bpy.data.materials.new("Flamme"); m2.use_nodes = True
    nt = m2.node_tree; bsdf = nt.nodes.get('Principled BSDF')
    if bsdf:
        bsdf.inputs['Base Color'].default_value = (0.7, 0.9, 1.0, 1)
        bsdf.inputs['Alpha'].default_value = 0.25
        bsdf.inputs['Emission Color'].default_value = (0.7, 0.9, 1.0, 1)
        bsdf.inputs['Emission Strength'].default_value = 4
    S.add(o, m2, glow=True)

def pipes(S, x0, x1, y, z, r, n, m=A_TRIM):
    for i in range(n):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r, depth=x1 - x0, location=((x0 + x1) / 2, y, z + i * r * 2.4),
                                            rotation=(0, math.pi / 2, 0))
        S.add(bpy.context.object, m)

def greebles(S, x0, x1, r, n, squash=(1.0, 1.0), z0=0.0, y0=0.0, m1=A_DARK, m2=A_TRIM, scale=1.0):
    """Små kasser, luker og pigger på skrogflaten."""
    for i in range(n):
        x = random.uniform(x0, x1)
        a = random.uniform(0, 2 * math.pi)
        p = Vector((x, y0 + r * squash[0] * math.cos(a), z0 + r * squash[1] * math.sin(a)))
        if random.random() < 0.25:  # pigg (Moebius-«hår»)
            nrm = Vector((0, math.cos(a), math.sin(a)))
            bpy.ops.mesh.primitive_cone_add(vertices=5, radius1=0.08 * scale, radius2=0, depth=random.uniform(0.8, 2.2) * scale, location=p + nrm * 0.5 * scale)
            o = bpy.context.object; o.rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler()
            S.add(o, m2, sm=False)
        else:
            bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=(a, 0, 0))
            o = bpy.context.object
            o.scale = (random.uniform(0.6, 3.5) * scale, random.uniform(0.4, 1.8) * scale, random.uniform(0.2, 0.9) * scale)
            S.add(o, m1 if random.random() < 0.5 else m2, sm=False)

# ---------------- Flåte A ----------------
def moderskip():
    """Hval-formet moderskip: stablede piller, tårn med etasjer, kupler, master, store motorhus."""
    S = Ship("Moderskip")
    R = 9.0
    pill(S, -55, 55, R, squash=(1.0, 0.78))
    bands(S, -55, 55, R, 9, squash=(1.0, 0.78))
    pill(S, -40, 38, R * 0.62, z=R * 0.75, m=A_HULL2, squash=(0.9, 0.7))
    bands(S, -40, 38, R * 0.62, 6, z=R * 0.75, squash=(0.9, 0.7))
    pill(S, -30, 50, R * 0.5, z=-R * 0.7, m=A_HULL2, squash=(1.1, 0.7))
    # forbaug: en svulmende bønne
    bpy.ops.mesh.primitive_uv_sphere_add(radius=R * 1.05, location=(52, 0, -1), segments=48, ring_count=24)
    o = bpy.context.object; o.scale = (0.9, 1.0, 0.8); S.add(o, A_HULL)
    dome(S, Vector((60, 0, 3.5)), 3.2)
    collars(S, -50, 48, R, 5, squash=(1.0, 0.78))
    # tårn med etasjer og flenser (bygges fra skrogtoppen)
    top = R * 0.78 + R * 0.62 * 0.7 * 1.0 + 0.5
    z = top
    for t, (w, h) in enumerate(((20, 3.4), (15, 3.0), (11, 2.8), (8, 2.6), (5.5, 2.4))):
        softbox(S, (-8 + t * 1.2, 0, z + h / 2), (w, w * 0.5, h), round_=0.18)
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=w * 0.42, depth=0.35, location=(-8 + t * 1.2, 0, z + h + 0.1))
        o = bpy.context.object; o.scale = (1.25, 0.75, 1); S.add(o, A_TRIM)   # flens
        for k in range(int(w / 1.6)):
            for sy in (-1, 1):
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28, location=(-8 + t * 1.2 - w / 2 + 1 + k * 1.6, sy * (w * 0.25 + 0.02), z + h * 0.55))
                S.add(bpy.context.object, A_PORT, glow=True, sm=False)
        z += h + 0.35
    dome(S, Vector((-3.2, 0, z + 0.4)), 2.3)
    spire(S, Vector((-3.2, 0, z + 1.8)), 20, 0.6, up=1, tiers=5)
    spire(S, Vector((22, 2, R * 0.78 + 3.8)), 12, 0.45, up=1, tiers=3)
    spire(S, Vector((10, 0, -R * 0.7 - R * 0.5 * 0.7)), 22, 0.8, up=-1, tiers=5)   # kjøl-spir nedover
    spire(S, Vector((-30, -3, -R * 0.78)), 10, 0.4, up=-1, tiers=3)
    # sidevinger: avrundede plater
    for s in (-1, 1):
        softbox(S, (-6, s * R * 1.25, -1.5), (34, 5, 1.4), m=A_HULL2, round_=0.45)
        softbox(S, (-14, s * R * 1.6, -1.5), (14, 3, 1.0), m=A_TRIM, round_=0.45)
    for s in (-1, 1):
        engine(S, -50, s * 7.5, -2.5, 5.0, 16)
    engine(S, -45, 0, 6.5, 3.6, 12)
    pipes(S, -40, 30, -R * 0.98, -1.5, 0.35, 3)
    pipes(S, -40, 30, R * 0.98, -1.5, 0.35, 3)
    for ang in (0.35, -0.1, -0.5):
        portholes(S, -45, 45, R, 0, 0, math.pi / 2 + math.pi / 2 + ang, 28, 0.32, squash=(1.0, 0.78))
        portholes(S, -45, 45, R, 0, 0, -ang, 28, 0.32, squash=(1.0, 0.78))
    for sy in (-1, 1):   # stablede sidemoduler langs flankene
        pill(S, -38, 20, 2.6, z=-3.2, y=sy * 8.6, m=A_HULL2)
        bands(S, -38, 20, 2.6, 6, z=-3.2, y=sy * 8.6)
        pill(S, -30, 8, 1.7, z=-0.6, y=sy * 9.4, m=A_HULL)
        bands(S, -30, 8, 1.7, 4, z=-0.6, y=sy * 9.4)
        for k in range(5):
            dome(S, Vector((-34 + k * 12, sy * 8.6, -0.6 + 1.5)), 0.9, m=A_HULL2)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=5.5, location=(40, 0, -6.5), segments=48, ring_count=24)
    o = bpy.context.object; o.scale = (1.6, 0.9, 0.6); S.add(o, A_HULL2)   # hake under baugen
    portholes(S, 32, 48, 5.5 * 0.6, -6.5, 0, -0.2, 10, 0.25)
    greebles(S, -50, 50, R, 320, squash=(1.0, 0.78))
    return S

def slagskip():
    """Slagskip: bønneskrog i to ledd, kanontårn med kupler, motorhus i stjernekors."""
    S = Ship("Slagskip")
    R = 5.0
    pill(S, -30, 18, R, squash=(1.0, 0.85))
    bands(S, -30, 18, R, 6, squash=(1.0, 0.85))
    collars(S, -28, 16, R, 3, squash=(1.0, 0.85))
    pill(S, 10, 38, R * 0.82, z=0.6, m=A_HULL2, squash=(1.0, 0.85))
    bands(S, 10, 38, R * 0.82, 3, z=0.6, squash=(1.0, 0.85))
    for tx in (-14, -2, 24):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=2.2, depth=1.6, location=(tx, 0, R * 0.95))
        S.add(bpy.context.object, A_TRIM)
        dome(S, Vector((tx, 0, R * 0.95 + 1.0)), 1.9, m=A_HULL2)
        for dy in (-0.5, 0.5):
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=7, location=(tx + 4.2, dy, R * 0.95 + 1.3),
                                                rotation=(0, math.pi / 2, 0))
            S.add(bpy.context.object, A_DARK)
    softbox(S, (4, 0, R * 1.3), (9, 4, 3))
    dome(S, Vector((4, 0, R * 1.3 + 1.6)), 1.6)
    spire(S, Vector((4, 0, R * 1.3 + 2.4)), 12, 0.35, tiers=4)
    spire(S, Vector((0, 0, -R)), 10, 0.4, up=-1, tiers=3)
    for s in (-1, 1):
        engine(S, -26, s * 5.2, -1.5, 2.8, 10)
    engine(S, -26, 0, 4.2, 2.2, 8)
    for ang in (0.2, -0.25):
        portholes(S, -26, 34, R, 0, 0, math.pi + ang, 22, 0.22, squash=(1.0, 0.85))
        portholes(S, -26, 34, R, 0, 0, -ang, 22, 0.22, squash=(1.0, 0.85))
    greebles(S, -28, 36, R, 90, squash=(1.0, 0.85), scale=0.6)
    return S

def baerer():
    """Bærer: pilleskrog under et bredt, avrundet flydekk med opplyst hangar foran."""
    S = Ship("Bærer")
    R = 5.5
    pill(S, -32, 30, R, squash=(1.0, 0.8))
    bands(S, -32, 30, R, 7, squash=(1.0, 0.8))
    collars(S, -30, 28, R, 3, squash=(1.0, 0.8))
    softbox(S, (2, 0, R * 1.05), (58, 22, 2.2), m=A_HULL2, round_=0.45)
    for k in range(14):  # landingslys langs dekket
        for s in (-1, 1):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(-24 + k * 3.8, s * 10.4, R * 1.05 + 1.1))
            S.add(bpy.context.object, A_PORT, glow=True, sm=False)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(31.2, 0, R * 1.05))
    o = bpy.context.object; o.scale = (0.3, 16, 1.4); S.add(o, mat_emit("Hangar", (1.0, 0.7, 0.4, 1), 4), glow=True)
    softbox(S, (-10, -8.5, R * 1.05 + 3), (10, 4, 4.5))
    dome(S, Vector((-10, -8.5, R * 1.05 + 5.4)), 1.5)
    spire(S, Vector((-12, -8.5, R * 1.05 + 6.2)), 10, 0.35, tiers=4)
    for s in (-1, 1):
        engine(S, -28, s * 5.5, -1.0, 3.0, 10)
    greebles(S, -30, 30, R, 90, squash=(1.0, 0.8), scale=0.6)
    return S

# ---------------- Flåte B ----------------
def wedge(S, loc, length, width, height, m=B_HULL, rot=(0, 0, 0), taper=0.0):
    """Kile: spiss forover (+x), flat bak."""
    bm = bmesh.new()
    v = [bm.verts.new(p) for p in (
        (length / 2, 0, 0),
        (-length / 2, -width / 2, -height / 2), (-length / 2, width / 2, -height / 2),
        (-length / 2, width / 2 * (1 - taper), height / 2), (-length / 2, -width / 2 * (1 - taper), height / 2))]
    bm.faces.new((v[0], v[2], v[1])); bm.faces.new((v[0], v[3], v[2])); bm.faces.new((v[0], v[4], v[3]))
    bm.faces.new((v[0], v[1], v[4])); bm.faces.new((v[1], v[2], v[3], v[4]))
    me = bpy.data.meshes.new("kile"); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("kile", me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    bv = o.modifiers.new("fas", 'BEVEL'); bv.width = min(width, height) * 0.06; bv.segments = 2
    S.add(o, m, sm=False)
    return o

def fin(S, root, span, chord, sweep, thick, m=B_HULL, side=1, up=False):
    """Bakoverstrøket finne (trekantprisme)."""
    bm = bmesh.new()
    if up:
        pts = [(0, 0, 0), (-chord, 0, 0), (-chord - sweep, 0, span)]
    else:
        pts = [(0, 0, 0), (-chord, 0, 0), (-chord - sweep, side * span, 0)]
    top = [bm.verts.new((p[0], p[1] + (thick / 2 if up else 0), p[2] + (0 if up else thick / 2))) for p in pts]
    bot = [bm.verts.new((p[0], p[1] - (thick / 2 if up else 0), p[2] - (0 if up else thick / 2))) for p in pts]
    bm.faces.new(top); bm.faces.new(list(reversed(bot)))
    for i in range(3):
        j = (i + 1) % 3
        bm.faces.new((top[i], top[j], bot[j], bot[i]))
    me = bpy.data.meshes.new("finne"); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("finne", me); bpy.context.scene.collection.objects.link(o)
    o.location = root
    S.add(o, m, sm=False)
    return o

def fregatt():
    S = Ship("Fregatt")
    wedge(S, (0, 0, 0), 28, 12, 2.6, taper=0.45)                 # bred, flat kropp
    wedge(S, (-2, 0, 1.6), 18, 6, 2.0, taper=0.5)                # overbygg
    wedge(S, (-1, 0, -1.4), 22, 8, 1.2, taper=0.4, m=B_DARK)     # mørkt bukpanser
    for k, (x, w) in enumerate(((4, 9), (-3, 10.5), (-9, 11.5))):   # overlappende panserplater
        wedge(S, (x, 0, 1.05 + k * 0.05), 5.5, w, 0.35, taper=0.2)
    for s_ in (-1, 1):
        fin(S, (-7, s_ * 5.2, 0), 3.5, 5, 3.5, 0.45, side=s_)        # korte finner
        wedge(S, (-8, s_ * 6.4, -0.3), 10, 1.8, 1.6)                 # motorkapsler
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.6, depth=0.3, location=(-13.1, s_ * 6.4, -0.3), rotation=(0, math.pi / 2, 0))
        S.add(bpy.context.object, B_ENGINE, glow=True)
    for s_ in (-1.3, 1.3):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.8, depth=0.3, location=(-14.1, s_, 0), rotation=(0, math.pi / 2, 0))
        S.add(bpy.context.object, B_ENGINE, glow=True)
    for (x, y) in ((5, -1.6), (5, 1.6), (0, 0)):                 # tårn: sokkel og to løp
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.9, depth=0.6, location=(x, y, 2.75))
        S.add(bpy.context.object, B_DARK)
        softbox(S, (x + 0.2, y, 3.2), (1.6, 1.2, 0.6), m=B_HULL, round_=0.3)
        for dy in (-0.25, 0.25):
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.1, depth=2.6, location=(x + 2.1, y + dy, 3.25), rotation=(0, math.pi / 2, 0))
            S.add(bpy.context.object, B_DARK, sm=False)
    fin(S, (-6, 0, 2.6), 3.5, 4, 3, 0.35, up=True)
    return S

def jager():
    S = Ship("Jager")
    wedge(S, (0, 0, 0), 7, 1.2, 0.9, taper=0.3)
    for s in (-1, 1):
        fin(S, (0.5, s * 0.4, -0.1), 3.2, 2.6, 2.6, 0.12, side=s)
    fin(S, (-1.5, 0, 0.4), 1.8, 1.8, 1.4, 0.1, up=True)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.06, radius2=0, depth=2.0, location=(4.4, 0, 0), rotation=(0, math.pi / 2, 0))
    S.add(bpy.context.object, B_DARK, sm=False)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.3, depth=0.15, location=(-3.55, 0, 0), rotation=(0, math.pi / 2, 0))
    S.add(bpy.context.object, B_ENGINE, glow=True)
    return S

# ---------------- folk ----------------
SUIT = mat_plain("Drakt", (0.70, 0.68, 0.60, 1), metal=0.1, rough=0.7)
SUIT2 = mat_plain("Drakt2", (0.36, 0.31, 0.24, 1), metal=0.05, rough=0.75)
CLOTH = mat_plain("Klut", (0.72, 0.66, 0.54, 1), rough=0.9)
CAPE = mat_plain("Kappe", (0.55, 0.12, 0.10, 1), rough=0.85)
VISOR = mat_glass("Visir", (0.35, 0.8, 1.0, 1), 1.5)

def hose(S, pts, r, m=SUIT2, rings=14):
    cd = bpy.data.curves.new("slange", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = r; cd.bevel_resolution = 3
    sp = cd.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new("slange", cd); bpy.context.scene.collection.objects.link(o)
    S.add(o, m, sm=False)
    # ribber langs slangen
    for i in range(rings):
        t = (i + 0.5) / rings
        seg = min(int(t * (len(pts) - 1)), len(pts) - 2)
        u = t * (len(pts) - 1) - seg
        a, b = Vector(pts[seg]), Vector(pts[seg + 1])
        p = a.lerp(b, u); d = (b - a).normalized()
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 1.05, minor_radius=r * 0.35, location=p, major_segments=12, minor_segments=6)
        o2 = bpy.context.object; o2.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        S.add(o2, SUIT, sm=False)

def strip(S, top, length, width, sway, m=CLOTH):
    bpy.ops.mesh.primitive_plane_add(size=1, location=Vector(top) + Vector((0, 0, -length / 2)))
    o = bpy.context.object; o.scale = (width, 1, length); o.rotation_euler = (math.pi / 2 + sway, 0, random.uniform(-0.4, 0.4))
    sd = o.modifiers.new("tykk", 'SOLIDIFY'); sd.thickness = 0.01
    S.add(o, m, sm=False)

def body_skin(S, pose):
    """Kropp i drakt: skjelett av punkter med Skin-modifikator, glattet (organiske lemmer)."""
    arm_r = (-0.05, -0.32, 1.02) if pose != "rom" else (0.2, -0.1, 1.55)
    P = {
        'bekken': (0, 0, 0.95), 'mage': (0, 0, 1.15), 'bryst': (0, 0, 1.38), 'nakke': (0, 0, 1.6),
        'skL': (-0.22, 0, 1.5), 'skR': (0.22, 0, 1.5),
        'albL': (-0.31, -0.06, 1.18), 'albR': (0.30, -0.12, 1.2),
        'hL': (-0.2, -0.3, 1.12), 'hR': arm_r,
        'hofL': (-0.11, 0, 0.9), 'hofR': (0.11, 0, 0.9),
        'kneL': (-0.13, -0.05, 0.52), 'kneR': (0.13, 0.02 if pose != "rom" else -0.2, 0.5 if pose != "rom" else 0.6),
        'ankL': (-0.13, 0.02, 0.1), 'ankR': (0.13, 0.05 if pose != "rom" else 0.1, 0.1 if pose != "rom" else 0.25),
    }
    if pose == "vakt":   # tyngden på venstre bein, høyre fot frem, skuldrene skjeve
        P.update({'bekken': (0.03, 0, 0.94), 'hofR': (0.14, 0, 0.88), 'kneR': (0.17, -0.16, 0.52), 'ankR': (0.19, -0.24, 0.1),
                  'skL': (-0.22, 0, 1.47), 'skR': (0.22, 0, 1.52), 'nakke': (0.02, 0, 1.6)})
    E = [('bekken', 'mage'), ('mage', 'bryst'), ('bryst', 'nakke'), ('bryst', 'skL'), ('bryst', 'skR'),
         ('skL', 'albL'), ('albL', 'hL'), ('skR', 'albR'), ('albR', 'hR'),
         ('bekken', 'hofL'), ('bekken', 'hofR'), ('hofL', 'kneL'), ('kneL', 'ankL'), ('hofR', 'kneR'), ('kneR', 'ankR')]
    Rr = {'bekken': 0.13, 'mage': 0.11, 'bryst': 0.17, 'nakke': 0.07, 'skL': 0.09, 'skR': 0.09,
          'albL': 0.06, 'albR': 0.06, 'hL': 0.05, 'hR': 0.05, 'hofL': 0.1, 'hofR': 0.1,
          'kneL': 0.06, 'kneR': 0.06, 'ankL': 0.045, 'ankR': 0.045}
    names = list(P)
    me = bpy.data.meshes.new("kropp")
    me.from_pydata([P[n] for n in names], [(names.index(a), names.index(b)) for a, b in E], [])
    o = bpy.data.objects.new("kropp", me); bpy.context.scene.collection.objects.link(o)
    sk = o.modifiers.new("hud", 'SKIN')
    for k, n in enumerate(names):
        o.data.skin_vertices[0].data[k].radius = (Rr[n], Rr[n] * (0.8 if n in ('bryst', 'mage', 'bekken') else 1.0))
    o.data.skin_vertices[0].data[0].use_root = True
    sub = o.modifiers.new("glatt", 'SUBSURF'); sub.levels = 2; sub.render_levels = 2
    S.add(o, SUIT)
    return P

def marine(name, pose="står"):
    S = Ship(name)
    P = body_skin(S, pose)
    V = lambda n: Vector(P[n])
    # brystplate, skulderplater, kneplater, belte
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(0, -0.1, 1.42), segments=32, ring_count=16)
    o = bpy.context.object; o.scale = (1.05, 0.4, 0.8); S.add(o, SUIT2)
    for k in range(3):   # ribber på brystplaten
        bpy.ops.mesh.primitive_torus_add(major_radius=0.16 - k * 0.02, minor_radius=0.012, location=(0, -0.14, 1.32 + k * 0.08), rotation=(math.pi / 2, 0, 0))
        S.add(bpy.context.object, SUIT, sm=False)
    for side in ('skL', 'skR'):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.095, location=V(side) + Vector((0, 0, 0.04)), segments=24, ring_count=12)
        o = bpy.context.object; o.scale = (1.4, 1.1, 0.6); S.add(o, SUIT2)
    for side in ('kneL', 'kneR'):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=V(side) + Vector((0, -0.05, 0)), segments=16, ring_count=8)
        S.add(bpy.context.object, SUIT2)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.15, minor_radius=0.035, location=(0, 0, 0.98))
    S.add(bpy.context.object, SUIT2)
    for k in range(4):   # lommer på beltet
        a = -2.4 + k * 0.5
        softbox(S, (0.16 * math.cos(a), 0.16 * math.sin(a), 0.97), (0.06, 0.04, 0.08), m=SUIT2, round_=0.3)
    # bandasjer rundt leggene, litt skjeve
    for a_, b_ in (('kneL', 'ankL'), ('kneR', 'ankR')):
        a, b = V(a_), V(b_)
        d = (b - a).normalized()
        for k in range(7):
            p = a.lerp(b, 0.15 + k * 0.11)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.014, location=p, major_segments=16, minor_segments=6)
            o = bpy.context.object
            o.rotation_euler = (d.to_track_quat('Z', 'Y') @ Euler((random.uniform(-0.25, 0.25), random.uniform(-0.25, 0.25), 0)).to_quaternion()).to_euler()
            S.add(o, CLOTH, sm=False)
    for side in ('ankL', 'ankR'):   # støvler
        softbox(S, V(side) + Vector((0, -0.05, -0.05)), (0.095, 0.22, 0.09), m=SUIT2, round_=0.5)
    # ryggsekk med rør
    softbox(S, (0, 0.2, 1.33), (0.34, 0.18, 0.46), m=SUIT2, round_=0.25)
    for sx in (-0.09, 0.09):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.045, depth=0.4, location=(sx, 0.31, 1.36))
        S.add(bpy.context.object, SUIT)
    # rund hjelm med visir, kam og bolter
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.145, location=(0, 0, 1.76), segments=32, ring_count=16)
    S.add(bpy.context.object, SUIT)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(0, -0.085, 1.75), segments=32, ring_count=16)
    o = bpy.context.object; o.scale = (1.1, 0.75, 0.75); S.add(o, VISOR)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.14, minor_radius=0.025, location=(0, 0, 1.63))
    S.add(bpy.context.object, SUIT2)
    softbox(S, (0, 0.02, 1.92), (0.03, 0.22, 0.07), m=CAPE, round_=0.4)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.022, depth=0.06, location=(sx * 0.145, 0, 1.79), rotation=(0, math.pi / 2, 0))
        S.add(bpy.context.object, SUIT2, sm=False)
    # ribbede slanger fra hjelm til ryggsekk og til beltet
    for sx in (-1, 1):
        hose(S, [(sx * 0.1, -0.06, 1.66), (sx * 0.24, 0.02, 1.58), (sx * 0.12, 0.26, 1.5)], 0.025, rings=9)
    hose(S, [(0.1, 0.2, 1.12), (0.22, 0.05, 1.0), (0.12, -0.12, 0.98)], 0.022, rings=7)
    # kappe med folder, og fillete strimler fra skuldrene
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.32, 1.0))
    o = bpy.context.object; o.scale = (0.46, 1, 1.15); o.rotation_euler = (math.pi / 2 - 0.15, 0, 0)
    sd = o.modifiers.new("tykk", 'SOLIDIFY'); sd.thickness = 0.012
    sub = o.modifiers.new("del", 'SUBSURF'); sub.levels = 3; sub.subdivision_type = 'SIMPLE'
    tx = bpy.data.textures.new("fold", 'CLOUDS'); tx.noise_scale = 0.18
    dm = o.modifiers.new("fold", 'DISPLACE'); dm.texture = tx; dm.strength = 0.09
    bpy.context.view_layer.objects.active = o
    bm = bmesh.new(); bm.from_mesh(o.data)                     # trekantede, ujevne avslutninger nederst
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=6, use_grid_fill=True)
    bm.verts.ensure_lookup_table()
    cut = [v for v in bm.verts if v.co.y < -0.5 + 0.18 * abs(math.sin(v.co.x * 23 + random.random()))]
    bmesh.ops.delete(bm, geom=cut, context='VERTS')
    for v in bm.verts: v.co.z += 0.06 * math.sin(v.co.x * 14) * (0.5 - v.co.y)   # folder som bølger nedover
    bm.to_mesh(o.data); bm.free()
    bd = o.modifiers.new("bøy", 'SIMPLE_DEFORM'); bd.deform_method = 'BEND'; bd.angle = math.radians(35 if pose != "rom" else 70); bd.deform_axis = 'X'
    S.add(o, CAPE, sm=False)
    for i in range(8):
        strip(S, (random.uniform(-0.28, 0.28), random.uniform(-0.02, 0.12), random.uniform(1.35, 1.55)), random.uniform(0.15, 0.38), 0.035, random.uniform(-0.3, 0.3))
    # langt våpen med kolbe, kikkertsikte og løp
    h = V('hR'); h2 = V('hL')
    d = (h2 - h).normalized() if pose != "rom" else Vector((0.1, -0.3, 0.95)).normalized()
    mid = h + d * 0.25
    for (off, sz, mtl) in ((0.0, (0.07, 0.07, 0.55), SUIT2), (0.4, (0.05, 0.05, 0.4), SUIT)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=mid + d * off)
        o = bpy.context.object; o.scale = sz; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        bv = o.modifiers.new("rund", 'BEVEL'); bv.width = 0.015; bv.segments = 3
        S.add(o, mtl)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.018, depth=0.7, location=mid + d * 0.85)
    o = bpy.context.object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); S.add(o, SUIT2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.025, depth=0.18, location=mid + d * 0.2 + Vector((0, 0, 0.06)))
    o = bpy.context.object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); S.add(o, SUIT)
    if pose == "rom":
        hose(S, [(0, 0.3, 1.0), (0.2, 0.9, 0.6), (-0.3, 1.6, 0.9), (0.4, 2.4, 1.2)], 0.015, m=CLOTH, rings=0)
        for sx in (-1, 1):
            bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=0.04, radius2=0, depth=0.45, location=(sx * 0.09, 0.32, 0.95), rotation=(math.pi, 0, 0))
            S.add(bpy.context.object, mat_emit("Dyse", (0.6, 0.85, 1.0, 1), 8), glow=True)
    return S

# ---------------- vrakrester ----------------
def vrak_plate(name, R, arc, L, m):
    """Buet skrogplate med fuger, revet kant."""
    S = Ship(name)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=R, depth=L, end_fill_type='NOTHING', rotation=(0, math.pi / 2, 0))
    o = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(o.data)
    rm = [v for v in bm.verts if math.atan2(v.co.y, v.co.x) > arc - math.pi]
    bmesh.ops.delete(bm, geom=rm, context='VERTS')
    for v in bm.verts:   # revet kant
        if random.random() < 0.45: v.co.x *= random.uniform(0.8, 1.0)   # tagget, revet kant
    bm.to_mesh(o.data); bm.free()
    sd = o.modifiers.new("tykk", 'SOLIDIFY'); sd.thickness = R * 0.04
    S.add(o, m)
    for i in range(4):
        bpy.ops.mesh.primitive_torus_add(major_radius=R * 1.01, minor_radius=R * 0.015, location=(-L / 2 + L * (i + 0.5) / 4, 0, 0), rotation=(0, math.pi / 2, 0))
        t = bpy.context.object
        bmt = bmesh.new(); bmt.from_mesh(t.data)
        bmesh.ops.delete(bmt, geom=[v for v in bmt.verts if math.atan2(v.co.y, v.co.x) > arc - math.pi], context='VERTS')
        bmt.to_mesh(t.data); bmt.free()
        S.add(t, A_DARK)
    # koøyer i rader, så det synes hva platen var
    for row in range(2):
        a_ = -math.pi + arc * (0.35 + row * 0.25)
        for k in range(7):
            x = -L / 2 + L * (k + 0.5) / 7
            bpy.ops.mesh.primitive_uv_sphere_add(radius=R * 0.035, location=(x, R * 1.01 * math.sin(a_), R * 1.01 * math.cos(a_) * 0 + R * 1.01 * math.cos(a_)), segments=10, ring_count=6)
            S.add(bpy.context.object, A_PORT if random.random() < 0.6 else A_DARK, glow=False, sm=False)
    # glødende bruddkant langs den revne siden
    a_ = -math.pi + 0.02
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=R * 0.02, depth=L * 0.95, location=(0, R * math.sin(a_), R * math.cos(a_)), rotation=(0, math.pi / 2, 0))
    S.add(bpy.context.object, mat_emit("Glo", (1.0, 0.42, 0.12, 1), 6), glow=True)
    return S

def vrak_ring(name, R):
    S = Ship(name)
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=R * 0.14, major_segments=64, minor_segments=16)
    o = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if math.atan2(v.co.y, v.co.x) > 1.2], context='VERTS')
    bm.to_mesh(o.data); bm.free()
    S.add(o, A_HULL)
    for i in range(6):
        a = -math.pi + i * 0.4
        bpy.ops.mesh.primitive_torus_add(major_radius=R * 0.16, minor_radius=R * 0.03, location=(R * math.cos(a), R * math.sin(a), 0),
                                         rotation=(math.pi / 2, 0, a))
        S.add(bpy.context.object, A_TRIM)
    return S

def vrak_antenne(name, H):
    S = Ship(name)
    spire(S, Vector((0, 0, 0)), H, H * 0.04, tiers=5)
    softbox(S, (0, 0, -H * 0.04), (H * 0.25, H * 0.2, H * 0.08), m=A_HULL2)
    hose(S, [(0, 0, -H * 0.08), (H * 0.1, 0, -H * 0.25), (-H * 0.05, H * 0.05, -H * 0.45)], H * 0.012, m=A_DARK, rings=0)
    return S

def vrak_finne(name, s):
    S = Ship(name)
    fin(S, (0, 0, 0), 6 * s, 5 * s, 4 * s, 0.3 * s)
    wedge(S, (1 * s, 0.5 * s, 0), 5 * s, 1.2 * s, 0.8 * s)
    return S

def vrak_ribbe(name, R):
    S = Ship(name)
    for k in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=R * 0.05, major_segments=48, minor_segments=8, location=(k * R * 0.35, 0, 0),
                                         rotation=(0, math.pi / 2, 0))
        o = bpy.context.object
        bm = bmesh.new(); bm.from_mesh(o.data)
        lim = random.uniform(0.8, 1.8)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if math.atan2(v.co.y, v.co.x) > lim], context='VERTS')
        bm.to_mesh(o.data); bm.free()
        S.add(o, A_TRIM)
    pipes(S, -R * 0.2, R, -R * 0.9, 0, R * 0.04, 2)
    return S

# ---------------- verden, lys, kamera ----------------
world = bpy.data.worlds.new("Ark"); sc.world = world; world.use_nodes = True
wn = world.node_tree
for n in list(wn.nodes): wn.nodes.remove(n)
wout = wn.nodes.new('ShaderNodeOutputWorld'); bg = wn.nodes.new('ShaderNodeBackground')
tc = wn.nodes.new('ShaderNodeTexCoord'); sep = wn.nodes.new('ShaderNodeSeparateXYZ')
wn.links.new(tc.outputs['Generated'], sep.inputs['Vector'])
mr = wn.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1; mr.inputs['From Max'].default_value = 1
wn.links.new(sep.outputs['Z'], mr.inputs['Value'])
ramp = wn.nodes.new('ShaderNodeValToRGB'); el = ramp.color_ramp.elements
el[0].position = 0.45; el[0].color = (0.95, 0.62, 0.42, 1)
el[1].position = 0.9; el[1].color = (0.05, 0.08, 0.20, 1)
mid = el.new(0.6); mid.color = (0.42, 0.55, 0.68, 1)
wn.links.new(mr.outputs['Result'], ramp.inputs['Fac']); wn.links.new(ramp.outputs['Color'], bg.inputs['Color'])
bg.inputs['Strength'].default_value = 0.45
wn.links.new(bg.outputs['Background'], wout.inputs['Surface'])

bpy.ops.object.light_add(type='SUN', location=(0, 0, 50))
sun = bpy.context.object; sun.data.energy = 4.2; sun.data.color = (1.0, 0.95, 0.88); sun.data.angle = math.radians(1.5)
sun.rotation_euler = (math.radians(50), math.radians(10), math.radians(-35))
bpy.ops.object.light_add(type='SUN', location=(0, 0, 50))
fill = bpy.context.object; fill.data.energy = 1.5; fill.data.color = (0.45, 0.62, 1.0)
fill.rotation_euler = (math.radians(120), 0, math.radians(150))

def camera(loc, tgt, lens):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object; cam.data.lens = lens; cam.data.clip_end = 5000
    cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.camera = cam
    return cam

MAAL_TREKANTER = {"moderskip": 60000, "slagskip": 24000, "baerer": 24000, "fregatt": 4000, "jager": 600,
                  "marine-staar": 9000, "marine-rom": 9000}

def eksporter(navn, S):
    """Én modell alene: modifikatorer brukt, slått sammen til ett objekt (få tegnekall), forenklet til
    trekantbudsjettet, materialnavn beholdt (three.js setter egne materialer etter navn)."""
    for o in bpy.context.scene.objects: o.select_set(False)
    meshes = []
    for o in S.parts:
        if o.type not in ('MESH', 'CURVE'): continue
        bpy.context.view_layer.objects.active = o; o.select_set(True)
        bpy.ops.object.convert(target='MESH')          # bruker modifikatorene
        o.select_set(False); meshes.append(bpy.context.view_layer.objects.active)
    for o in meshes: o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
    bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = navn
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    tri = lambda: sum(len(p.vertices) - 2 for p in ob.data.polygons)
    foer = tri()
    maal = MAAL_TREKANTER.get(navn, 3000)
    if foer > maal:
        dm = ob.modifiers.new("forenkle", 'DECIMATE'); dm.ratio = maal / foer
        bpy.ops.object.modifier_apply(modifier="forenkle")
    path = f"{OUT}/{navn}.glb"
    bpy.ops.export_scene.gltf(filepath=path, use_selection=True, export_format='GLB',
                              export_materials='EXPORT', export_yup=True)
    etter = tri()
    for o in list(bpy.context.scene.objects):
        if o != bpy.context.scene.camera and o.type != 'LIGHT':
            bpy.data.objects.remove(o, do_unlink=True)
    return {"fil": path, "trekanter_foer": foer, "trekanter": etter,
            }

if ARK == "eksport":
    import json, os
    tell = {}
    for navn, fn in (("moderskip", moderskip), ("slagskip", slagskip), ("baerer", baerer), ("fregatt", fregatt), ("jager", jager),
                     ("marine-staar", lambda: marine("m", "står")), ("marine-rom", lambda: marine("m", "rom")),
                     ("vrak-plate", lambda: vrak_plate("v", 4, 1.4, 6, A_HULL)), ("vrak-ring", lambda: vrak_ring("v", 3)),
                     ("vrak-antenne", lambda: vrak_antenne("v", 10)), ("vrak-finne", lambda: vrak_finne("v", 1.0)),
                     ("vrak-ribbe", lambda: vrak_ribbe("v", 3))):
        tell[navn] = eksporter(navn, fn())
        tell[navn]["kb"] = round(os.path.getsize(tell[navn]["fil"]) / 1024)
    json.dump(tell, open(f"{OUT}/telling.json", "w"), indent=1)
    print("FERDIG eksport", json.dumps({k: (v["trekanter"], v["kb"]) for k, v in tell.items()}))
    raise SystemExit(0)

if ARK == "flaate-a":
    moderskip().place((0, 0, 8), (0, 0, math.radians(-25)))
    slagskip().place((-62, 55, 34), (0, math.radians(-6), math.radians(-20)))
    baerer().place((70, 40, -22), (0, math.radians(4), math.radians(-30)))
    camera((120, -190, 50), (5, 12, 6), 36)
elif ARK == "flaate-b":
    fregatt().place((-8, 0, 0), (math.radians(10), math.radians(-6), math.radians(-30)))
    for i in range(9):
        jager().place((random.uniform(5, 45), random.uniform(-25, 25), random.uniform(-10, 18)),
                      (random.uniform(-0.3, 0.3), random.uniform(-0.2, 0.2), math.radians(-30) + random.uniform(-0.3, 0.3)))
    jager().place((22, -22, 2), (math.radians(20), 0, math.radians(-35)), 1.8)
    camera((40, -70, 18), (8, 0, 2), 42)
elif ARK == "folk":
    for i, (x, pose, rz) in enumerate(((-1.1, "står", 0.35), (0.0, "vakt", -0.25), (1.2, "rom", 0.6))):
        S = marine(f"Marine{i}", pose)
        S.place((x, 0, 0.6 if pose == "rom" else 0), (0.3 if pose == "rom" else 0, 0.2 if pose == "rom" else 0, rz))
    camera((1.4, -6.2, 1.6), (0, 0, 1.05), 55)
elif ARK == "vrak":
    vrak_plate("Plate", 6, 1.6, 9, A_HULL).place((-14, 4, 4), (0.6, 0.3, 0.9))
    vrak_plate("Plate2", 4, 1.1, 5, B_HULL).place((10, 10, 7), (1.2, -0.4, 0.2))
    vrak_ring("Motorring", 4.5).place((14, -4, -3), (0.9, 0.5, 0.2))
    vrak_antenne("Antenne", 14).place((-2, 14, -2), (0.4, 1.1, 0.3))
    vrak_finne("Finne", 1.3).place((0, -6, 8), (0.8, 0.2, 1.4))
    vrak_ribbe("Ribbe", 5).place((-6, -10, -6), (0.3, 0.8, -0.4))
    camera((6, -48, 10), (0, 2, 1), 40)

# blekklinjer bare på samlingen «Blekk»
sc.render.use_freestyle = True
sc.render.line_thickness_mode = 'ABSOLUTE'; sc.render.line_thickness = 1.7
vl0 = bpy.context.view_layer; vl0.freestyle_settings.crease_angle = math.radians(120)
vl = bpy.context.view_layer; vl.use_freestyle = True
fs = vl.freestyle_settings
for ls in list(fs.linesets): fs.linesets.remove(ls)
ls = fs.linesets.new("Blekk")
ls.select_by_collection = True; ls.collection = LINES
ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
ls.linestyle.color = (0.05, 0.04, 0.07); ls.linestyle.thickness = 1.6

try:
    tree = bpy.data.node_groups.new("Glød", 'CompositorNodeTree'); sc.compositing_node_group = tree
    rl = tree.nodes.new('CompositorNodeRLayers'); gl = tree.nodes.new('CompositorNodeGlare')
    for nm in ('Type', 'Glare Type'):
        if nm in gl.inputs:
            try: gl.inputs[nm].default_value = 'Bloom'
            except Exception: pass
    for name, val in (('Threshold', 1.0), ('Size', 0.5), ('Strength', 0.5)):
        if name in gl.inputs: gl.inputs[name].default_value = val
    tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    go = tree.nodes.new('NodeGroupOutput')
    tree.links.new(rl.outputs['Image'], gl.inputs['Image']); tree.links.new(gl.outputs['Image'], go.inputs[0])
except Exception as ex:
    print("BLOOM av:", ex)

sc.render.filepath = f"{OUT}/modellark-{ARK}.png"
bpy.ops.render.render(write_still=True)
print("FERDIG", ARK)
