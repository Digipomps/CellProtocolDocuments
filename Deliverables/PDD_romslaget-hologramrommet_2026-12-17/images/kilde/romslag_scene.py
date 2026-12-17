"""Romslaget rundt Hologramrommet: Blender-scene for G1-GUI-bildene (Blender 5.1, hodeløs, Cycles).

Rommet selv (himmel, mesaer, plattform, portal, fremviser) lastes fra romtrådens egen
scene.py, lest fram til «hologrammet», slik at vi ikke lager et rom til. Filen deres endres ikke.

Bruk:
  Blender --background --factory-startup --python romslag_scene.py -- \
      <rom-scene.py> <tex-mappe> <utmappe> <visning> [samples]
visning: fjernt | naermere | naert
Skriver <utmappe>/romslag-<visning>-render.png
"""
import bpy, math, random, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
ROM, TEX, OUT, VIEW = argv[:4]
SAMPLES = int(argv[4]) if len(argv) > 4 else 64

# ---- rommet fra romtråden, fram til hologrammet ----
src = open(ROM, encoding="utf-8").read()
cut = src.index("# ---------- hologrammet ----------")
rom_globals = {"__name__": "rom"}
sys.argv = [sys.argv[0], "--", TEX, OUT, OUT, "ankomst", str(SAMPLES)]
exec(compile(src[:cut], ROM, "exec"), rom_globals)
mat_emit = rom_globals["mat_emit"]
mat_simple = rom_globals["mat_simple"]
mat_glow_transparent = rom_globals["mat_glow_transparent"]
sc = bpy.context.scene

pass
NAER = {"fjernt": 0.0, "naermere": 0.5, "naert": 1.0}[VIEW]
random.seed(17 + int(NAER * 10))

try:
    bg = sc.world.node_tree.nodes['Background']
    bg.inputs['Strength'].default_value = 0.9 - 0.45 * NAER
    rom_globals['sun'].data.energy = 2.6 - 1.0 * NAER
except Exception as ex:
    print("himmel uendret:", ex)
coll = bpy.data.collections.new("Romslag")
sc.collection.children.link(coll)

def into_coll(o):
    for c in list(o.users_collection):
        c.objects.unlink(o)
    coll.objects.link(o)
    return o

HORISONT = (0.86, 0.64, 0.50)

def haze_mat(name, base, d, metallic=0.1, rough=0.65):
    """Luftperspektiv: skrog blekner mot horisontfargen med avstand (Moebius' flate fjernplan)."""
    h = min(0.45, 1 - math.exp(-d / 1600.0))
    c = tuple(base[i] * (1 - h) + HORISONT[i] * h for i in range(3)) + (1,)
    return mat_simple(name, c, metallic=metallic * (1 - h), rough=rough)

glow_coll = bpy.data.collections.new("RomslagGlod")  # gjennomsiktige gløder: ingen blekklinjer
sc.collection.children.link(glow_coll)

def add(o, m, glow=False):
    if m:
        o.data.materials.append(m)
    into_coll(o)
    if glow:
        coll.objects.unlink(o)
        glow_coll.objects.link(o)
    return o

def parented(objs, parent):
    for o in objs:
        o.parent = parent

def empty_at(loc, rot):
    e = bpy.data.objects.new("skip", None)
    coll.objects.link(e)
    e.location = loc
    e.rotation_euler = rot
    return e

ENGINE_WARM = (1.0, 0.55, 0.25, 1)
ENGINE_COLD = (0.45, 0.80, 1.0, 1)

# ---------- skip (langs lokal +x) ----------
def capital(loc, yaw, pitch, L, d, base=None, faction=0):
    """Stort skip i Giménez-stil: langt lagdelt skrog, rygg, sidepoder, motorbank."""
    base = base or ((0.40, 0.20, 0.14) if faction == 0 else (0.07, 0.13, 0.20))
    hull = haze_mat("Skrog", base, d)
    trim = haze_mat("Trim", (0.72, 0.50, 0.24) if faction == 0 else (0.26, 0.40, 0.48), d)
    parts = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=L * 0.07, depth=L, rotation=(0, math.pi / 2, 0))
    o = bpy.context.object; o.scale = (0.55, 0.8, 1); parts.append(add(o, hull))
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=L * 0.07, radius2=L * 0.012, depth=L * 0.28,
                                    location=(L * 0.64, 0, 0), rotation=(0, math.pi / 2, 0))
    o = bpy.context.object; o.scale = (0.55, 0.8, 1); parts.append(add(o, hull))
    for i in range(7):  # ryggplater
        x = -L * 0.4 + i * L * 0.12
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, L * 0.045))
        o = bpy.context.object; o.scale = (L * 0.09, L * 0.05, L * 0.025 * (1.4 - abs(i - 3) * 0.15))
        parts.append(add(o, trim))
    for s in (-1, 1):  # sidepoder
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=L * 0.03, depth=L * 0.55,
                                            location=(-L * 0.12, s * L * 0.11, -L * 0.01),
                                            rotation=(0, math.pi / 2, 0))
        parts.append(add(bpy.context.object, trim))
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-L * 0.12, s * L * 0.065, 0))
        o = bpy.context.object; o.scale = (L * 0.3, L * 0.06, L * 0.012); parts.append(add(o, hull))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-L * 0.52, 0, 0))  # motorbank
    o = bpy.context.object; o.scale = (L * 0.08, L * 0.2, L * 0.1); parts.append(add(o, hull))
    eng = mat_emit("Motor", ENGINE_WARM if faction == 0 else ENGINE_COLD, 8)
    for yy in (-0.06, 0, 0.06):
        for zz in (-0.025, 0.025):
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=L * 0.018, depth=L * 0.01,
                                                location=(-L * 0.565, yy * L, zz * L), rotation=(0, math.pi / 2, 0))
            parts.append(add(bpy.context.object, eng))
    for i in range(10):  # små lys langs skroget
        bpy.ops.mesh.primitive_uv_sphere_add(radius=L * 0.004, location=(-L * 0.35 + i * L * 0.08, s * L * 0.056, 0))
        parts.append(add(bpy.context.object, mat_emit("Vindu", (1.0, 0.85, 0.6, 1), 6)))
    if faction == 1:  # bærer: bredt, flatt dekk som en hammer foran
        bpy.ops.mesh.primitive_cube_add(size=1, location=(L * 0.25, 0, L * 0.02))
        o = bpy.context.object; o.scale = (L * 0.35, L * 0.32, L * 0.018); parts.append(add(o, trim))
        bpy.ops.mesh.primitive_cube_add(size=1, location=(L * 0.1, 0, L * 0.07))
        o = bpy.context.object; o.scale = (L * 0.06, L * 0.03, L * 0.06); parts.append(add(o, hull))
    dark = haze_mat("Skygge", (0.08, 0.07, 0.08), d)
    for i in range(36):  # Giménez-detaljer: rør, luker og tårn langs skroget
        x = random.uniform(-L * 0.48, L * 0.5)
        side = random.choice((-1, 1))
        y = side * random.uniform(0.0, L * 0.06)
        z = random.choice((L * 0.038, -L * 0.036, random.uniform(-L * 0.02, L * 0.02)))
        if random.random() < 0.3:
            bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=L * random.uniform(0.004, 0.01),
                                                depth=L * random.uniform(0.05, 0.16), location=(x, y, z),
                                                rotation=(0, math.pi / 2, 0))
        else:
            bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z))
            bpy.context.object.scale = (L * random.uniform(0.01, 0.05), L * random.uniform(0.008, 0.03),
                                        L * random.uniform(0.006, 0.02))
        parts.append(add(bpy.context.object, dark if random.random() < 0.4 else trim))
    for pp in parts[:2]:
        bv = pp.modifiers.new("fas", 'BEVEL'); bv.width = L * 0.004; bv.segments = 2
    e = empty_at(loc, (0, pitch, yaw))
    parented(parts, e)
    return e

def frigate(loc, yaw, pitch, L, d, faction=0):
    hull = haze_mat("Fregatt", (0.55, 0.30, 0.18) if faction == 0 else (0.10, 0.18, 0.26), d)
    parts = []
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object; o.scale = (L, L * 0.22, L * 0.12); parts.append(add(o, hull))
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=L * 0.16, radius2=0, depth=L * 0.5,
                                    location=(L * 0.75, 0, 0), rotation=(0, math.pi / 2, math.pi / 4))
    o = bpy.context.object; o.scale = (1, 1, 0.6); parts.append(add(o, hull))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(-L * 0.2, 0, L * 0.1))
    o = bpy.context.object; o.scale = (L * 0.25, L * 0.1, L * 0.08); parts.append(add(o, hull))
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=L * 0.07, depth=L * 0.02,
                                        location=(-L * 0.51, 0, 0), rotation=(0, math.pi / 2, 0))
    parts.append(add(bpy.context.object, mat_emit("Motor", ENGINE_WARM if faction == 0 else ENGINE_COLD, 8)))
    e = empty_at(loc, (0, pitch, yaw))
    parented(parts, e)
    return e

def fighter(loc, direction, L, faction=0):
    col = ENGINE_WARM if faction == 0 else ENGINE_COLD
    dvec = Vector(direction).normalized()
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=L * 0.22, radius2=0, depth=L, location=loc)
    o = bpy.context.object
    o.scale = (1, 0.35, 1)
    o.rotation_euler = dvec.to_track_quat('Z', 'Y').to_euler()
    add(o, mat_simple("Jager", (0.2, 0.2, 0.22, 1), metallic=0.5))
    # motorstripe bak jageren
    tail = Vector(loc) - dvec * L * 9
    beam(tail, Vector(loc) - dvec * L * 0.5, L * 0.08, col, 6, glow=False)

# ---------- våpen ----------
def beam(p0, p1, r, col, strength, glow=True):
    p0, p1 = Vector(p0), Vector(p1)
    v = p1 - p0
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=r, depth=v.length, location=(p0 + p1) / 2)
    o = bpy.context.object
    o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    add(o, mat_emit("Stråle", col, strength), glow=True)
    if glow:
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=r * 6, depth=v.length, location=(p0 + p1) / 2)
        g = bpy.context.object
        g.rotation_euler = o.rotation_euler
        add(g, mat_glow_transparent("Strålegløs", col, 1.0, 0.05), glow=True)

def tracers(p0, p1, n, size, col=(1.0, 0.72, 0.35, 1)):
    """Kinetiske våpen: rekker av glødende prosjektiler."""
    p0, p1 = Vector(p0), Vector(p1)
    v = p1 - p0
    m = mat_emit("Sporlys", col, 8)
    for i in range(n):
        t = (i + random.uniform(0, 0.6)) / n
        p = p0 + v * t + Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))) * size * 2
        bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=size * 0.25, depth=size * 3, location=p)
        o = bpy.context.object
        o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
        add(o, m, glow=True)

def explosion(loc, r, hot=(1.0, 0.62, 0.25, 1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=r, location=loc)
    o = bpy.context.object
    tex = bpy.data.textures.new("Røyk", 'CLOUDS'); tex.noise_scale = r * 0.4
    dm = o.modifiers.new("ujevn", 'DISPLACE'); dm.texture = tex; dm.strength = r * 0.45
    add(o, mat_emit("Ild", hot, 7))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r * 1.8, location=loc)
    s = bpy.context.object
    dm = s.modifiers.new("ujevn", 'DISPLACE'); dm.texture = tex; dm.strength = r * 0.6
    add(s, mat_glow_transparent("Røykglød", (1.0, 0.5, 0.25, 1), 0.35, 0.07), glow=True)
    for i in range(14):  # vrakdeler
        dirv = Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))).normalized()
        p = Vector(loc) + dirv * r * random.uniform(1.6, 3.2)
        bpy.ops.mesh.primitive_cube_add(size=r * random.uniform(0.05, 0.14), location=p,
                                        rotation=(random.random() * 3, random.random() * 3, random.random() * 3))
        add(bpy.context.object, mat_simple("Vrak", (0.12, 0.1, 0.1, 1)))

def big_flash(loc, r, core, ring):
    """Atom- eller antimateriebombe: kjerne, glorie og sjokkring."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24)
    add(bpy.context.object, mat_emit("Kjerne", core, 12))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=r * 1.5, location=loc)
    o = bpy.context.object
    tex = bpy.data.textures.new("Plasma", 'CLOUDS'); tex.noise_scale = r * 0.5
    dm = o.modifiers.new("ujevn", 'DISPLACE'); dm.texture = tex; dm.strength = r * 0.9
    add(o, mat_glow_transparent("Plasma", core, 2.0, 0.22), glow=True)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r * 3.2, location=loc, segments=48, ring_count=24)
    add(bpy.context.object, mat_glow_transparent("Glorie", core, 0.8, 0.05), glow=True)
    for i in range(5):  # lysstråler
        dv = Vector((random.uniform(-1, 1), random.uniform(-0.4, 0.4), random.uniform(-1, 1))).normalized()
        beam(Vector(loc) + dv * r, Vector(loc) + dv * r * random.uniform(2.5, 4.5), r * 0.015, core, 4, glow=False)
    bpy.ops.mesh.primitive_torus_add(major_radius=r * 3.4, minor_radius=r * 0.08, location=loc,
                                     rotation=(math.radians(70), math.radians(10), 0),
                                     major_segments=128, minor_segments=8)
    add(bpy.context.object, mat_glow_transparent("Sjokkring", ring, 3.0, 0.35), glow=True)
    bpy.ops.object.light_add(type='POINT', location=loc)
    li = bpy.context.object; li.data.energy = 4e7 * (r / 30) ** 2; li.data.color = core[:3]
    li.data.shadow_soft_size = r
    into_coll(li)

# ---------- selve slaget ----------
# Slaget ligger mot nord (+y), og trekker nærmere for hver visning.
dist = 680 - 470 * NAER            # sentrum av slaget
spread = 260 - 60 * NAER
alt = 70 + 40 * NAER
C = Vector((40, dist, alt))

def around(rx, ry, rz):
    return C + Vector((random.uniform(-rx, rx), random.uniform(-ry, ry), random.uniform(-rz, rz)))

# To flåter: varm (gull/oker) fra venstre, kald (stål/blå) fra høyre.
caps = []
for f in (0, 1):
    side = -1 if f == 0 else 1
    for i in range(2 + int(NAER * 1.5)):
        p = C + Vector((side * random.uniform(60, spread), random.uniform(-80, 120), random.uniform(-30, 50)))
        L = random.uniform(60, 100) * (1.0 if i else 1.3)
        capital(p, (0 if f == 0 else math.pi) + random.uniform(-0.35, 0.35), random.uniform(-0.08, 0.08),
                L, (p - Vector((0, -10, 2))).length, faction=f)
        caps.append((p, f, L))
    for i in range(4 + int(NAER * 4)):
        p = C + Vector((side * random.uniform(10, spread * 1.1), random.uniform(-150, 150), random.uniform(-40, 70)))
        frigate(p, (0 if f == 0 else math.pi) + random.uniform(-0.6, 0.6), random.uniform(-0.15, 0.15),
                random.uniform(14, 26), (p - Vector((0, -10, 2))).length, faction=f)

# Stråler mellom kapitalskipene
warm = [c for c in caps if c[1] == 0]
cold = [c for c in caps if c[1] == 1]
for a in warm:
    b = random.choice(cold)
    beam(a[0], b[0] + Vector((random.uniform(-20, 20), 0, random.uniform(-8, 8))), 0.5 + NAER * 0.6,
         (1.0, 0.78, 0.4, 1), 14)
for b in cold:
    a = random.choice(warm)
    beam(b[0], a[0] + Vector((random.uniform(-20, 20), 0, random.uniform(-8, 8))), 0.5 + NAER * 0.6,
         (0.55, 0.85, 1.0, 1), 14)
# Kinetiske salver
for i in range(6 + int(NAER * 10)):
    a = random.choice(caps)[0]; b = random.choice(caps)[0]
    if (a - b).length > 30:
        tracers(a, b, 14, 1.2 + NAER)
# Eksplosjoner
for i in range(2 + int(NAER * 3)):
    explosion(around(spread, 70, 50), random.uniform(4, 9))
# Jagere i svermer
for i in range(24 + int(NAER * 24)):
    p = around(spread * 1.2, 80, 80)
    f = i % 2
    fighter(p, (1 if f == 0 else -1, random.uniform(-0.6, 0.6), random.uniform(-0.3, 0.3)),
            1.4 + NAER * 1.4, faction=f)

if VIEW == "naermere":
    # En antimateriebombe langt bak slaget: kald hvit-fiolett glorie
    big_flash(C + Vector((-180, 260, 60)), 22, (0.85, 0.75, 1.0, 1), (0.75, 0.6, 1.0, 1))
if VIEW == "naert":
    big_flash(C + Vector((60, 420, -40)), 40, (1.0, 0.92, 0.7, 1), (1.0, 0.7, 0.4, 1))

# ---------- målestokk: rommets himmelkuppel har radius ca. 200 m ----------
# Slaget bygges i «tilsynelatende» avstand og skaleres inn mot origo til 60–180 m,
# slik romtråden ba om (bare objekter utenfor radius 60, foran kuppelen).
ACTUAL = 175 - 75 * NAER
K = ACTUAL / dist
root = bpy.data.objects.new("Slagrot", None)
coll.objects.link(root)
for o in list(coll.objects) + list(glow_coll.objects):
    if o is root or o.parent is not None:
        continue
    loc = o.location * K
    rh = math.hypot(loc.x, loc.y)
    if rh < 62:  # skyv ut av romsonen
        f = 62 / max(rh, 1e-3)
        loc.x *= f; loc.y *= f
    o.location = loc / K
    o.parent = root
    if o.type == 'LIGHT':
        o.data.energy *= K * K
        o.data.shadow_soft_size *= K
root.scale = (K, K, K)

if VIEW == "naert":
    # Et kapitalskip som brekker rett utenfor romsonen (ca. 85 m), og jagere som stuper forbi
    near = Vector((-38, 76, 26))
    capital(near, math.radians(18), math.radians(-6), 48, 300, faction=1)
    explosion(near + Vector((7, 0, 1.5)), 4.5)
    Cs = C * K
    beam(near, Cs + Vector((-45, 20, 8)), 0.35, (0.55, 0.85, 1.0, 1), 16)
    beam(Cs + Vector((-55, 25, 4)), near + Vector((-10, 0, 0)), 0.35, (1.0, 0.78, 0.4, 1), 16)
    tracers(Cs + Vector((25, -10, 12)), near + Vector((4, 0, 2)), 24, 0.8)
    for i in range(10):
        a = random.uniform(math.radians(50), math.radians(130)); r = random.uniform(64, 90)
        p = Vector((r * math.cos(a), r * math.sin(a), random.uniform(12, 30)))
        fighter(p, (random.uniform(-1, 1), -0.4, -0.3), 0.9, faction=i % 2)

# Svak varm dis i horisonten når slaget er nær (ingen tåke i rommet ellers)
if NAER > 0:
    bpy.ops.mesh.primitive_uv_sphere_add(radius=(40 + 60 * NAER) * K, location=(C + Vector((0, 80, -20))) * K)
    add(bpy.context.object, mat_glow_transparent("Slagdis", (1.0, 0.6, 0.35, 1), 0.25 * NAER, 0.04), glow=True)

# ---------- Moebius-linjer: Freestyle bare på slaget ----------
sc.render.use_freestyle = True
sc.render.line_thickness_mode = 'ABSOLUTE'
sc.render.line_thickness = 1.6
vl = bpy.context.view_layer
vl.use_freestyle = True
fs = vl.freestyle_settings
for ls in list(fs.linesets):
    fs.linesets.remove(ls)
ls = fs.linesets.new("Blekk")
ls.select_by_collection = True
ls.collection = coll
ls.select_silhouette = True
ls.select_border = True
ls.select_crease = True
ls.linestyle.color = (0.16, 0.10, 0.08)
ls.linestyle.thickness = 1.6

# ---------- kamera: fra plattformen, forbi fremviseren, mot nord ----------
cams = {
    "fjernt": ((-4.0, -10.5, 1.7), (14, 120, 18), 24),
    "naermere": ((-4.0, -10.5, 1.7), (14, 120, 24), 24),
    "naert": ((-5.0, -9.5, 1.6), (6, 110, 22), 22),
}
loc, tgt, lens = cams[VIEW]
bpy.ops.object.camera_add(location=loc)
cam = bpy.context.object
cam.data.lens = lens
cam.data.clip_end = 3000
d = Vector(tgt) - Vector(loc)
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam

# ---------- glød ----------
try:
    tree = bpy.data.node_groups.new("Glød", 'CompositorNodeTree')
    sc.compositing_node_group = tree
    rl = tree.nodes.new('CompositorNodeRLayers')
    gl = tree.nodes.new('CompositorNodeGlare')
    for nm in ('Type', 'Glare Type'):
        if nm in gl.inputs:
            try: gl.inputs[nm].default_value = 'Bloom'
            except Exception: pass
    for name, val in (('Threshold', 1.0), ('Size', 0.7), ('Strength', 0.7)):
        if name in gl.inputs: gl.inputs[name].default_value = val
    tree.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
    go = tree.nodes.new('NodeGroupOutput')
    tree.links.new(rl.outputs['Image'], gl.inputs['Image'])
    tree.links.new(gl.outputs['Image'], go.inputs[0])
except Exception as ex:
    print("BLOOM av:", ex)

sc.render.filepath = f"{OUT}/romslag-{VIEW}-render.png"
bpy.ops.render.render(write_still=True)
print("FERDIG", VIEW)
