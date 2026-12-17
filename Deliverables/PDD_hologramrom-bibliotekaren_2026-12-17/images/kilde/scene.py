"""Hologramrommet: Blender-scene for G1-GUI-bildene (Blender 5.1, hodeløs, Cycles).

Bruk:
  Blender --background --factory-startup --python scene.py -- <tex-mappe> <data-mappe> <utmappe> <visning> [samples]
visning: ankomst | ornament | hologram | celleflate | book23
Skriver <utmappe>/<visning>-render.png og <utmappe>/<visning>-merker.json (2D-posisjoner for etiketter).
"""
import bpy, bmesh, json, math, sys, random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
TEX, DATA, OUT, VIEW = argv[:4]
SAMPLES = int(argv[4]) if len(argv) > 4 else 96
random.seed(4)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
try:
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    sc.cycles.device = 'GPU'
except Exception as ex:  # CPU fallback
    print("GPU ikke tilgjengelig:", ex)
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8
sc.cycles.transmission_bounces = 8
sc.cycles.transparent_max_bounces = 24
sc.render.resolution_x, sc.render.resolution_y = 1600, 900
sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'

# ---------- materialer ----------
def node_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    return m, nt, out

def marble_color(nt, base, vein, scale=2.0, coord=None):
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = scale
    noise.inputs['Detail'].default_value = 12
    noise.inputs['Distortion'].default_value = 0.8
    if coord is not None:
        nt.links.new(coord, noise.inputs['Vector'])
    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.inputs['Scale'].default_value = scale * 0.7
    wave.inputs['Distortion'].default_value = 14
    wave.inputs['Detail'].default_value = 8
    if coord is not None:
        nt.links.new(coord, wave.inputs['Vector'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'FLOAT'
    mix.inputs['Factor'].default_value = 0.12
    nt.links.new(noise.outputs['Fac'], mix.inputs['A'])
    nt.links.new(wave.outputs['Fac'], mix.inputs['B'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.50
    ramp.color_ramp.elements[0].color = base
    ramp.color_ramp.elements[1].position = 0.60
    ramp.color_ramp.elements[1].color = vein
    nt.links.new(mix.outputs['Result'], ramp.inputs['Fac'])
    return ramp.outputs['Color']

def mat_marble_inlay(name, mask_path, mapping='generated', scale=1.0):
    m, nt, out = node_mat(name)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    coord = tc.outputs['Generated'] if mapping == 'generated' else tc.outputs['UV']
    black = marble_color(nt, (0.008, 0.008, 0.010, 1), (0.10, 0.10, 0.11, 1), 1.6, tc.outputs['Object'])
    white = marble_color(nt, (0.86, 0.84, 0.80, 1), (0.55, 0.53, 0.52, 1), 2.4, tc.outputs['Object'])
    img = nt.nodes.new('ShaderNodeTexImage')
    img.image = bpy.data.images.load(mask_path)
    img.image.colorspace_settings.name = 'Non-Color'
    img.interpolation = 'Cubic'
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale, 1, 1)
    nt.links.new(coord, mp.inputs['Vector'])
    nt.links.new(mp.outputs['Vector'], img.inputs['Vector'])
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    nt.links.new(img.outputs['Color'], mix.inputs['Factor'])
    nt.links.new(black, mix.inputs['A'])
    nt.links.new(white, mix.inputs['B'])
    nt.links.new(mix.outputs['Result'], bsdf.inputs['Base Color'])
    rough = nt.nodes.new('ShaderNodeMapRange')
    rough.inputs['To Min'].default_value = 0.30
    rough.inputs['To Max'].default_value = 0.18
    nt.links.new(img.outputs['Color'], rough.inputs['Value'])
    nt.links.new(rough.outputs['Result'], bsdf.inputs['Roughness'])
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return m

def mat_simple(name, color, metallic=0.0, rough=0.4, emit=None, strength=0.0):
    m, nt, out = node_mat(name)
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    b.inputs['Base Color'].default_value = color
    b.inputs['Metallic'].default_value = metallic
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = emit
        b.inputs['Emission Strength'].default_value = strength
    nt.links.new(b.outputs['BSDF'], out.inputs['Surface'])
    return m

def mat_white_marble(name):
    m, nt, out = node_mat(name)
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    col = marble_color(nt, (0.85, 0.83, 0.79, 1), (0.52, 0.50, 0.50, 1), 3.0, tc.outputs['Object'])
    nt.links.new(col, b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.15
    nt.links.new(b.outputs['BSDF'], out.inputs['Surface'])
    return m

def mat_black_marble(name):
    m, nt, out = node_mat(name)
    b = nt.nodes.new('ShaderNodeBsdfPrincipled')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    col = marble_color(nt, (0.01, 0.01, 0.012, 1), (0.12, 0.12, 0.13, 1), 2.0, tc.outputs['Object'])
    nt.links.new(col, b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.12
    nt.links.new(b.outputs['BSDF'], out.inputs['Surface'])
    return m

def mat_glow_transparent(name, color, strength, alpha):
    """Gjennomsiktig glød: blanding av transparent og emisjon (hologramlys, nervetråder)."""
    m, nt, out = node_mat(name)
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = color
    em.inputs['Strength'].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    lw = nt.nodes.new('ShaderNodeLayerWeight')
    lw.inputs['Blend'].default_value = 0.35
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    nt.links.new(lw.outputs['Facing'], mul.inputs[0])
    mul.inputs[1].default_value = alpha
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(mul.outputs['Value'], mix.inputs['Fac'])
    nt.links.new(tr.outputs['BSDF'], mix.inputs[1])
    nt.links.new(em.outputs['Emission'], mix.inputs[2])
    nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
    return m

def mat_cell_membrane(name, tint, edge_strength):
    """Avlang gjennomsiktig celle: glass med lysende kant (fresnel)."""
    m, nt, out = node_mat(name)
    glass = nt.nodes.new('ShaderNodeBsdfPrincipled')
    glass.inputs['Base Color'].default_value = tint
    glass.inputs['Transmission Weight'].default_value = 1.0
    glass.inputs['Roughness'].default_value = 0.05
    glass.inputs['IOR'].default_value = 1.15
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = tint
    em.inputs['Strength'].default_value = edge_strength
    fr = nt.nodes.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value = 0.25
    add = nt.nodes.new('ShaderNodeAddShader')
    mix = nt.nodes.new('ShaderNodeMixShader')
    mix.inputs['Fac'].default_value = 0.55
    nt.links.new(tr.outputs['BSDF'], mix.inputs[1])
    nt.links.new(glass.outputs['BSDF'], mix.inputs[2])
    edge = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(fr.outputs['Fresnel'], edge.inputs['Fac'])
    nt.links.new(mix.outputs['Shader'], edge.inputs[1])
    nt.links.new(em.outputs['Emission'], edge.inputs[2])
    nt.links.new(edge.outputs['Shader'], out.inputs['Surface'])
    return m

def mat_emit(name, color, strength):
    m, nt, out = node_mat(name)
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = color
    em.inputs['Strength'].default_value = strength
    nt.links.new(em.outputs['Emission'], out.inputs['Surface'])
    return m

def mat_portal(name):
    m, nt, out = node_mat(name)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'RINGS'
    wave.inputs['Scale'].default_value = 6.0
    wave.inputs['Distortion'].default_value = 4
    nt.links.new(tc.outputs['Object'], wave.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (0.05, 0.55, 0.65, 1)
    ramp.color_ramp.elements[1].color = (1.0, 0.75, 0.45, 1)
    nt.links.new(wave.outputs['Fac'], ramp.inputs['Fac'])
    em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Strength'].default_value = 3.0
    nt.links.new(ramp.outputs['Color'], em.inputs['Color'])
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader')
    mix.inputs['Fac'].default_value = 0.45
    nt.links.new(tr.outputs['BSDF'], mix.inputs[1])
    nt.links.new(em.outputs['Emission'], mix.inputs[2])
    nt.links.new(mix.outputs['Shader'], out.inputs['Surface'])
    return m

# ---------- verden (Moebius/Giménez: stor himmel, bleke farger, fjern måne, mesaer) ----------
world = bpy.data.worlds.new("Himmel")
sc.world = world
world.use_nodes = True
wn = world.node_tree
for n in list(wn.nodes):
    wn.nodes.remove(n)
wout = wn.nodes.new('ShaderNodeOutputWorld')
bg = wn.nodes.new('ShaderNodeBackground')
tc = wn.nodes.new('ShaderNodeTexCoord')
sep = wn.nodes.new('ShaderNodeSeparateXYZ')
wn.links.new(tc.outputs['Generated'], sep.inputs['Vector'])
zmap = wn.nodes.new('ShaderNodeMapRange')
zmap.inputs['From Min'].default_value = -1.0
zmap.inputs['From Max'].default_value = 1.0
wn.links.new(sep.outputs['Z'], zmap.inputs['Value'])
ramp = wn.nodes.new('ShaderNodeValToRGB')
el = ramp.color_ramp.elements
el[0].position = 0.50; el[0].color = (0.98, 0.66, 0.44, 1)    # varm horisont
el[1].position = 0.85; el[1].color = (0.06, 0.14, 0.30, 1)    # dyp blå
mid = el.new(0.58); mid.color = (0.52, 0.74, 0.76, 1)         # turkis
low = el.new(0.40); low.color = (0.55, 0.32, 0.30, 1)         # dis under horisonten
wn.links.new(zmap.outputs['Result'], ramp.inputs['Fac'])
wn.links.new(ramp.outputs['Color'], bg.inputs['Color'])
bg.inputs['Strength'].default_value = 0.9
wn.links.new(bg.outputs['Background'], wout.inputs['Surface'])

def add(obj, mat):
    if mat:
        obj.data.materials.append(mat)
    return obj

# Sol
bpy.ops.object.light_add(type='SUN', location=(0, 0, 30))
sun = bpy.context.object
sun.data.energy = 2.6
sun.data.color = (1.0, 0.86, 0.72)
sun.rotation_euler = (math.radians(58), 0, math.radians(35))

# Fjern måne
bpy.ops.mesh.primitive_uv_sphere_add(radius=9, location=(-150, 60, 28), segments=64, ring_count=32)
add(bpy.context.object, mat_emit("Måne", (0.98, 0.85, 0.72, 1), 1.1))

# Mesaer og spir i det fjerne, flate farger
mesa = mat_simple("Mesa", (0.55, 0.30, 0.22, 1), rough=0.9)
mesa2 = mat_simple("MesaLys", (0.78, 0.50, 0.38, 1), rough=0.9)
for i in range(22):
    a = random.uniform(0, 2 * math.pi)
    d = random.uniform(70, 150)
    h = random.uniform(8, 30)
    rr = random.uniform(4, 12)
    bpy.ops.mesh.primitive_cylinder_add(vertices=7, radius=rr, depth=h,
                                        location=(d * math.cos(a), d * math.sin(a), -38 + h / 2))
    o = bpy.context.object
    o.scale = (1, random.uniform(0.6, 1.4), 1)
    add(o, mesa if i % 2 else mesa2)
for i in range(6):
    a = random.uniform(0.8, 2.3)
    d = random.uniform(55, 90)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=2.5, radius2=0.4, depth=random.uniform(30, 55),
                                    location=(d * math.cos(a), d * math.sin(a), -20))
    add(bpy.context.object, mesa2)
# Ørkengulv langt under
bpy.ops.mesh.primitive_plane_add(size=800, location=(0, 0, -38))
add(bpy.context.object, mat_simple("Sand", (0.72, 0.52, 0.38, 1), rough=1.0))

# ---------- plattformen ----------
R = 12.0
bpy.ops.mesh.primitive_cylinder_add(vertices=256, radius=R, depth=0.6, location=(0, 0, -0.3))
plat = bpy.context.object
add(plat, mat_marble_inlay("Gulv", f"{TEX}/ornament_gulv.png"))
# Under plattformen: en omvendt kjegle av svart marmor, som et svevende fundament
bpy.ops.mesh.primitive_cone_add(vertices=128, radius1=R * 0.98, radius2=1.5, depth=9, location=(0, 0, -5.1))
o = bpy.context.object; o.rotation_euler = (math.pi, 0, 0)
add(o, mat_black_marble("Fundament"))
# Hvit marmorkant
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.14, major_segments=256, minor_segments=16,
                                 location=(0, 0, 0.0))
add(bpy.context.object, mat_white_marble("Kant"))

# Rekkverk: frise-bånd, håndlist og stolper
bpy.ops.mesh.primitive_cylinder_add(vertices=256, radius=R - 0.35, depth=0.62, location=(0, 0, 0.62),
                                    end_fill_type='NOTHING')
fr = bpy.context.object
sol = fr.modifiers.new("tykk", 'SOLIDIFY'); sol.thickness = 0.08
add(fr, mat_marble_inlay("Frise", f"{TEX}/ornament_frise.png", mapping='uv', scale=1.0))
bpy.ops.mesh.primitive_torus_add(major_radius=R - 0.35, minor_radius=0.09, major_segments=256, minor_segments=16,
                                 location=(0, 0, 1.12))
add(bpy.context.object, mat_white_marble("Håndlist"))
bpy.ops.mesh.primitive_torus_add(major_radius=R - 0.35, minor_radius=0.06, major_segments=256, minor_segments=12,
                                 location=(0, 0, 0.26))
add(bpy.context.object, mat_white_marble("Fotlist"))
post_mat = mat_black_marble("Stolpe")
cap_mat = mat_white_marble("Stolpetopp")
for i in range(36):
    a = i * 2 * math.pi / 36
    if abs(math.degrees(a) - 270) < 8:
        continue  # åpning ved portalen
    x, y = (R - 0.35) * math.cos(a), (R - 0.35) * math.sin(a)
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.13, depth=1.25, location=(x, y, 0.62))
    add(bpy.context.object, post_mat)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, location=(x, y, 1.3), segments=24, ring_count=12)
    add(bpy.context.object, cap_mat)

# ---------- portalen ----------
PY = -(R + 0.2)
bpy.ops.mesh.primitive_torus_add(major_radius=2.3, minor_radius=0.22, major_segments=128, minor_segments=24,
                                 location=(0, PY, 2.45), rotation=(math.pi / 2, 0, 0))
add(bpy.context.object, mat_white_marble("Portalring"))
bpy.ops.mesh.primitive_torus_add(major_radius=2.65, minor_radius=0.09, major_segments=128, minor_segments=12,
                                 location=(0, PY, 2.45), rotation=(math.pi / 2, 0, 0))
add(bpy.context.object, mat_black_marble("Portalring2"))
bpy.ops.mesh.primitive_circle_add(vertices=96, radius=2.1, fill_type='NGON', location=(0, PY, 2.45),
                                  rotation=(math.pi / 2, 0, 0))
add(bpy.context.object, mat_portal("Portalflate"))
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * 2.1, PY, 0.25))
    o = bpy.context.object; o.scale = (0.7, 0.7, 0.5)
    add(o, mat_black_marble("Portalfot"))

# ---------- fremviseren ----------
gold = mat_simple("Messing", (0.85, 0.62, 0.32, 1), metallic=1.0, rough=0.25)
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.35, depth=0.9, location=(0, 0, 0.45))
add(bpy.context.object, mat_black_marble("Sokkel"))
bpy.ops.mesh.primitive_torus_add(major_radius=1.36, minor_radius=0.06, location=(0, 0, 0.9))
add(bpy.context.object, gold)
bpy.ops.mesh.primitive_torus_add(major_radius=1.36, minor_radius=0.05, location=(0, 0, 0.05))
add(bpy.context.object, gold)
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.95, depth=0.06, location=(0, 0, 0.93))
add(bpy.context.object, mat_emit("Emitter", (0.45, 0.95, 1.0, 1), 6))
# Lyskjegle
bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=0.9, radius2=4.6, depth=6.6, location=(0, 0, 4.25),
                                end_fill_type='NOTHING')
add(bpy.context.object, mat_glow_transparent("Lyskjegle", (0.4, 0.9, 1.0, 1), 1.2, 0.10))
# Kontrollpanel: en skrå messingpult på sokkelen, mot portalen
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -1.75, 0.75))
pult = bpy.context.object; pult.scale = (1.3, 0.5, 0.08); pult.rotation_euler = (math.radians(-28), 0, 0)
add(pult, gold)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -1.76, 0.80))
skjerm = bpy.context.object; skjerm.scale = (1.15, 0.42, 1); skjerm.rotation_euler = (math.radians(-28), 0, 0)
add(skjerm, mat_emit("Panelskjerm", (0.3, 0.85, 0.95, 1), 1.5))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -1.6, 0.42))
o = bpy.context.object; o.scale = (0.5, 0.35, 0.4)
add(o, mat_black_marble("Pultfot"))

# ---------- hologrammet ----------
labels = []  # (tekst, verdensposisjon, type)
CENTER = Vector((0, 0, 4.6))
cyan = (0.35, 0.92, 1.0, 1)

def curve_between(p0, p1, bend, mat, width):
    cd = bpy.data.curves.new("tråd", 'CURVE'); cd.dimensions = '3D'
    cd.bevel_depth = width; cd.bevel_resolution = 3
    sp = cd.splines.new('BEZIER'); sp.bezier_points.add(1)
    a, b = sp.bezier_points
    mid = (p0 + p1) / 2 + bend
    a.co, b.co = p0, p1
    a.handle_right = p0 + (mid - p0) * 0.8; a.handle_left = p0 - (mid - p0) * 0.2
    b.handle_left = p1 + (mid - p1) * 0.8; b.handle_right = p1 - (mid - p1) * 0.2
    ob = bpy.data.objects.new("tråd", cd); sc.collection.objects.link(ob)
    cd.materials.append(mat)
    return sp

def bez(p0, c0, c1, p1, t):
    u = 1 - t
    return p0 * u ** 3 + c0 * 3 * u * u * t + c1 * 3 * u * t * t + p1 * t ** 3

def packets(sp, count, mat, size):
    a, b = sp.bezier_points
    for k in range(count):
        t = (k + random.uniform(0.2, 0.8)) / count
        p = bez(a.co, a.handle_right, b.handle_left, b.co, t)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=size, location=p, segments=12, ring_count=8)
        add(bpy.context.object, mat)

def place_graph(highlight=None, dim_others=False, theme=None):
    g = json.load(open(f"{DATA}/syntetisk-graf.json"))
    cells = [n for n in g["nodes"] if n["kind"] == "cell"]
    servers = sorted({n["x"]["server"] for n in cells})
    conts = {}
    for n in cells:
        conts.setdefault((n["x"]["server"], n["x"]["container"]), []).append(n)
    pos = {}
    # Server = stor klynge, kontainer = underklynge
    srv_centers = {servers[0]: CENTER + Vector((1.6, 0.6, 0.6)), servers[1]: CENTER + Vector((-2.4, -0.4, -0.5))}
    bubble = mat_glow_transparent("Klynge", (0.55, 0.85, 1.0, 1), 0.9, 0.16)
    bubble2 = mat_glow_transparent("Underklynge", (1.0, 0.8, 0.55, 1), 0.8, 0.14)
    for s in servers:
        cs = [k for k in conts if k[0] == s]
        sc_ = srv_centers[s]
        srad = 1.2 + 0.9 * len(cs)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=srad, location=sc_, segments=48, ring_count=24)
        add(bpy.context.object, bubble)
        labels.append((s, sc_ + Vector((0, 0, srad + 0.15)), "server"))
        for j, k in enumerate(cs):
            ang = j * 2 * math.pi / max(len(cs), 1) + 0.4
            cc = sc_ + Vector((math.cos(ang), math.sin(ang), 0.35 * (j - 1))) * (srad * 0.5 if len(cs) > 1 else 0)
            members = conts[k]
            crad = 0.45 + 0.17 * len(members)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=crad, location=cc, segments=40, ring_count=20)
            add(bpy.context.object, bubble2)
            svc = members[0]["x"]["service"]
            labels.append((f"{k[1]} · {svc}", cc + Vector((0, 0, -crad - 0.25)), "container"))
            for i, n in enumerate(members):
                # fordel på en kule (fibonacci)
                phi = math.acos(1 - 2 * (i + 0.5) / len(members))
                th = math.pi * (1 + 5 ** 0.5) * i
                p = cc + Vector((math.sin(phi) * math.cos(th), math.sin(phi) * math.sin(th), math.cos(phi))) * crad * 0.62
                pos[n["id"]] = p
    act_core = {}
    for n in cells:
        p = pos[n["id"]]
        active = n["x"]["runtimeState"] == "active"
        rate = n["x"]["stats"]["flowInPerSec"]
        is_hi = highlight == n["label"]
        in_theme = theme is not None and theme in n["x"]["themes"]
        faded = (dim_others and not is_hi) or (theme is not None and not in_theme)
        tint = (0.55, 0.95, 1.0, 1) if active else (0.62, 0.66, 0.85, 1)
        if is_hi or in_theme:
            tint = (1.0, 0.85, 0.5, 1)
        memb = mat_cell_membrane(f"Membran-{n['label']}", tint, 0.6 if faded else (2.2 if (is_hi or in_theme) else 1.1))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=p, segments=32, ring_count=16)
        o = bpy.context.object
        o.scale = (0.13, 0.13, 0.34) if not is_hi else (0.2, 0.2, 0.5)
        o.rotation_euler = (random.uniform(-0.6, 0.6), random.uniform(-0.6, 0.6), 0)
        add(o, memb)
        if active:
            strength = 4 + rate * 0.6
            if faded:
                strength *= 0.25
            core = mat_emit(f"Kjerne-{n['label']}", (1.0, 0.78, 0.45, 1) if rate > 10 else (0.6, 0.95, 1.0, 1), strength)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045 + min(rate, 40) * 0.0012, location=p, segments=16, ring_count=8)
        else:
            # persistert, ikke instansiert: hul ring i stedet for kjerne
            core = mat_emit(f"Sovende-{n['label']}", (0.55, 0.6, 0.95, 1), 0.8 if not faded else 0.2)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.06, minor_radius=0.008, location=p)
        add(bpy.context.object, core)
        if is_hi or (theme is None and (rate > 25 or not active)) or in_theme:
            labels.append((n["label"], p + Vector((0, 0, 0.42)), "cell-hi" if is_hi else ("cell-dim" if not active else "cell")))
    m_abs = mat_glow_transparent("Absorb", (0.35, 0.92, 1.0, 1), 3.0, 0.55)
    m_att = mat_glow_transparent("Attach", (0.85, 0.6, 1.0, 1), 3.0, 0.55)
    m_id = mat_glow_transparent("Identitet", (1.0, 0.8, 0.45, 1), 2.0, 0.35)
    pk_abs = mat_emit("PakkeA", (0.7, 1.0, 1.0, 1), 25)
    pk_att = mat_emit("PakkeB", (0.95, 0.8, 1.0, 1), 25)
    # Identiteter: anonyme merker utenfor klyngene
    id_nodes = [n for n in g["nodes"] if n["kind"] == "identity"]
    idpos = {}
    for i, n in enumerate(id_nodes):
        a = i * 2 * math.pi / len(id_nodes) + 0.9
        p = CENTER + Vector((math.cos(a) * 3.3, math.sin(a) * 2.0, 1.7))
        idpos[n["id"]] = p
        named = n["x"]["persona"] and n["x"]["persona"].get("consent")
        bpy.ops.mesh.primitive_ico_sphere_add(radius=0.22, subdivisions=1, location=p)
        add(bpy.context.object, mat_cell_membrane(f"Id-{i}", (1.0, 0.8, 0.45, 1), 1.6))
        bpy.ops.mesh.primitive_torus_add(major_radius=0.32, minor_radius=0.012, location=p, rotation=(1.2, 0, a))
        add(bpy.context.object, mat_emit(f"IdRing-{i}", (1.0, 0.8, 0.45, 1), 3))
        labels.append((n["label"] if named else "identitet (skjult)", p + Vector((0, 0, 0.42)), "identity"))
    for e in g["edges"]:
        a = pos.get(e["fromNodeID"], idpos.get(e["fromNodeID"]))
        b = pos.get(e["toNodeID"], idpos.get(e["toNodeID"]))
        if a is None or b is None:
            continue
        bend = Vector((random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4), random.uniform(0.2, 0.7)))
        if e["kind"] == "absorb":
            sp = curve_between(a, b, bend, m_abs, 0.012); packets(sp, 2, pk_abs, 0.028)
        elif e["kind"] == "attach":
            sp = curve_between(a, b, bend, m_att, 0.010); packets(sp, 1, pk_att, 0.026)
        else:
            sp = curve_between(a, b, bend * 0.5, m_id, 0.006)
    return pos

def place_book23():
    d = json.load(open(f"{DATA}/book23-utvalg.json"))
    sel = d["selected"]
    pos = {}
    d1 = [s for s in sel if s["depth"] == 1]
    crystal = mat_cell_membrane("Formål", (0.75, 0.95, 0.7, 1), 1.4)
    crystal_root = mat_cell_membrane("Rot", (1.0, 0.85, 0.55, 1), 2.5)
    link = mat_glow_transparent("Formålslink", (0.75, 1.0, 0.75, 1), 2.0, 0.45)
    pos[sel[0]["ref"]] = CENTER + Vector((0, 0, 1.6))
    bpy.ops.mesh.primitive_ico_sphere_add(radius=0.35, subdivisions=1, location=pos[sel[0]["ref"]])
    add(bpy.context.object, crystal_root)
    labels.append((sel[0]["title"], pos[sel[0]["ref"]] + Vector((0, 0, 0.55)), "cell-hi"))
    for i, s in enumerate(d1):
        a = i * 2 * math.pi / len(d1)
        p = CENTER + Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, 0.4))
        pos[s["ref"]] = p
        bpy.ops.mesh.primitive_ico_sphere_add(radius=0.2, subdivisions=1, location=p)
        add(bpy.context.object, crystal)
        labels.append((s["title"], p + Vector((0, 0, 0.35)), "cell"))
        curve_between(pos[sel[0]["ref"]], p, Vector((0, 0, 0.2)), link, 0.01)
        kids = [k for k in sel if k["parent"] == s["ref"]]
        for j, k in enumerate(kids):
            aa = a + (j - (len(kids) - 1) / 2) * 0.13
            q = CENTER + Vector((math.cos(aa) * 3.6, math.sin(aa) * 3.6, -0.6 - 0.15 * j))
            bpy.ops.mesh.primitive_ico_sphere_add(radius=0.09, subdivisions=1, location=q)
            add(bpy.context.object, crystal)
            curve_between(p, q, Vector((0, 0, -0.1)), link, 0.005)

if VIEW == "book23":
    place_book23()
elif VIEW == "celleflate":
    place_graph(highlight="ConversationCell", dim_others=True)
else:
    place_graph()

# ---------- kamera ----------
cams = {
    "ankomst": ((7.5, -21.5, 4.2), (0, 0, 3.2), 30),
    "ornament": ((2.5, -5.5, 8.5), (-1.5, -9.0, 0.0), 30),
    "hologram": ((5.6, -11.6, 6.6), (0, 0, 3.9), 32),
    "celleflate": ((5.6, -11.6, 6.6), (0, 0, 3.9), 32),
    "book23": ((5.6, -11.6, 6.6), (0, 0, 3.9), 32),
}
loc, tgt, lens = cams[VIEW]
bpy.ops.object.camera_add(location=loc)
cam = bpy.context.object
cam.data.lens = lens
d = Vector(tgt) - Vector(loc)
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam
cam.data.dof.use_dof = VIEW in ("hologram", "celleflate", "book23")
cam.data.dof.focus_distance = d.length
cam.data.dof.aperture_fstop = 5.6

# ---------- etikettposisjoner til overlegget ----------
bpy.context.view_layer.update()
marks = []
for text, p, kind in labels:
    co = world_to_camera_view(sc, cam, p)
    if 0 <= co.x <= 1 and 0 <= co.y <= 1 and co.z > 0:
        marks.append({"text": text, "x": co.x * 1600, "y": (1 - co.y) * 900, "kind": kind})
json.dump(marks, open(f"{OUT}/{VIEW}-merker.json", "w"), ensure_ascii=False, indent=1)

try:
    tree = bpy.data.node_groups.new("Glød", 'CompositorNodeTree')
    sc.compositing_node_group = tree
    rl = tree.nodes.new('CompositorNodeRLayers')
    gl = tree.nodes.new('CompositorNodeGlare')
    for k, v in (('glare_type', 'BLOOM'), ('quality', 'HIGH')):
        try: setattr(gl, k, v)
        except Exception: pass
    for nm in ('Type', 'Glare Type'):
        if nm in gl.inputs:
            try: gl.inputs[nm].default_value = 'Bloom'
            except Exception as ex2: print('type', ex2)
    for name, val in (('Threshold', 1.2), ('Size', 0.6), ('Strength', 0.6)):
        if name in gl.inputs: gl.inputs[name].default_value = val
    gout = tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    go = tree.nodes.new('NodeGroupOutput')
    tree.links.new(rl.outputs['Image'], gl.inputs['Image'])
    tree.links.new(gl.outputs['Image'], go.inputs[0])
    print("BLOOM på")
except Exception as ex:
    print("BLOOM av:", ex)
sc.render.filepath = f"{OUT}/{VIEW}-render.png"
bpy.ops.render.render(write_still=True)
print("FERDIG", VIEW)
