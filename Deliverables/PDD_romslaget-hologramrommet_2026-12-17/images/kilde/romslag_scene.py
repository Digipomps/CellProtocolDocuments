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
NAER = {"fjernt": 0.0, "naermere": 0.5, "naert": 1.0, "kikkert": 0.5, "utsikt": 0.5}[VIEW]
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

# ---------- kikkerten ved rekkverket (Moebius-messing på svart marmor) ----------
KX, KY = 2.6, 10.55          # ved rekkverket mot nord (plattform r=12, rekkverk r=11.65)
mat_black_marble = rom_globals["mat_black_marble"]
mat_white_marble = rom_globals["mat_white_marble"]
brass = mat_simple("KikkertMessing", (0.86, 0.60, 0.28, 1), metallic=1.0, rough=0.28)
brass_dark = mat_simple("KikkertMørk", (0.30, 0.20, 0.10, 1), metallic=0.8, rough=0.4)
kik = []
def kadd(o, m):
    o.data.materials.append(m); kik.append(o); return o
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.34, depth=0.16, location=(KX, KY, 0.08))
kadd(bpy.context.object, mat_black_marble("KikkertFot"))
bpy.ops.mesh.primitive_torus_add(major_radius=0.34, minor_radius=0.035, location=(KX, KY, 0.16))
kadd(bpy.context.object, mat_white_marble("KikkertRing"))
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.16, radius2=0.06, depth=1.05, location=(KX, KY, 0.68))
kadd(bpy.context.object, brass)
for zz in (0.35, 0.75, 1.1):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12 - zz * 0.04, minor_radius=0.018, location=(KX, KY, zz))
    kadd(bpy.context.object, brass_dark)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09, location=(KX, KY, 1.22))
kadd(bpy.context.object, brass)
# gaffel og to rør, pekt mot nord og litt opp
yaw = math.atan2(1.0, 0.18) - math.pi / 2
tilt = math.radians(14)
head = empty_at((KX, KY, 1.36), (tilt, 0, yaw))
coll.objects.unlink(head); sc.collection.objects.link(head)
parts = []
for s_ in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.085, depth=0.62, location=(s_ * 0.11, 0.05, 0),
                                        rotation=(math.pi / 2, 0, 0))
    parts.append(kadd(bpy.context.object, brass))
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.105, depth=0.14, location=(s_ * 0.11, 0.40, 0),
                                        rotation=(math.pi / 2, 0, 0))
    parts.append(kadd(bpy.context.object, brass))   # objektiv
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.095, depth=0.01, location=(s_ * 0.11, 0.475, 0),
                                        rotation=(math.pi / 2, 0, 0))
    parts.append(kadd(bpy.context.object, mat_emit("Linse", (0.5, 0.8, 0.9, 1), 0.6)))
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.045, depth=0.12, location=(s_ * 0.11, -0.31, 0),
                                        rotation=(math.pi / 2, 0, 0))
    parts.append(kadd(bpy.context.object, brass_dark))  # okular
    for yy in (-0.12, 0.12):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.087, minor_radius=0.012, location=(s_ * 0.11, yy, 0),
                                         rotation=(math.pi / 2, 0, 0))
        parts.append(kadd(bpy.context.object, brass_dark))
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.02, -0.04))
o = bpy.context.object; o.scale = (0.16, 0.22, 0.05); parts.append(kadd(o, brass_dark))
# Giménez-ornament: en liten finne med flettemønster på toppen
bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.08, radius2=0, depth=0.18, location=(0, 0.1, 0.1),
                                rotation=(0, math.pi / 2, 0))
o = bpy.context.object; o.scale = (0.3, 1, 1); parts.append(kadd(o, brass))
for p_ in parts:
    p_.parent = head
EYE = Vector((KX, KY, 1.36)) + Vector((0, -0.36, 0))

# ---------- helteskipet og folkene (vises i kikkerten) ----------
HERO = Vector((24, 132, 31))   # ca. 135 m unna, innenfor 60–180
def hero_ship():
    L = 64.0; W = 7.0
    hull = mat_simple("HeltSkrog", (0.46, 0.22, 0.13, 1), metallic=0.15, rough=0.6)
    plate = mat_simple("HeltPlate", (0.70, 0.48, 0.22, 1), metallic=0.2, rough=0.55)
    dark = mat_simple("HeltMørk", (0.10, 0.08, 0.08, 1), rough=0.7)
    teal = mat_simple("HeltPatina", (0.20, 0.40, 0.38, 1), rough=0.6)
    P = []
    def a(o, m):
        add(o, m); P.append(o); return o
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=W, depth=L, rotation=(0, math.pi / 2, 0))
    o = bpy.context.object; o.scale = (0.7, 1, 1); a(o, hull)
    bv = o.modifiers.new("fas", 'BEVEL'); bv.width = 0.25; bv.segments = 2
    # panelrader (Giménez: mange lag, ribber og plater)
    for i in range(22):
        x = -L * 0.45 + i * L * 0.043
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, -W * 0.97, random.uniform(-1.5, 2.5)))
        o = bpy.context.object; o.scale = (L * 0.035, 0.5, random.uniform(1.0, 2.6)); a(o, plate if i % 3 else teal)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x + L * 0.02, -W * 0.95, 0))
        o = bpy.context.object; o.scale = (0.12, 0.5, W * 0.9); a(o, dark)   # ribbe
    for i in range(40):
        x = random.uniform(-L * 0.48, L * 0.48)
        z = random.choice((W * 0.62, -W * 0.6)) + random.uniform(-0.4, 0.4)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, random.uniform(-W * 0.8, W * 0.2), z))
        o = bpy.context.object; o.scale = (random.uniform(0.4, 2.5), random.uniform(0.4, 1.6), random.uniform(0.3, 1.2))
        a(o, dark if random.random() < 0.4 else plate)
    # rør langs skroget
    for zz in (2.9, 3.4, -3.2):
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.22, depth=L * 0.8, location=(0, -W * 0.9, zz),
                                            rotation=(0, math.pi / 2, 0))
        a(bpy.context.object, teal)
    # kanontårn med løp som skyter
    for tx in (-14, 9):
        bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=2.0, depth=1.4, location=(tx, -2, W * 0.75))
        a(bpy.context.object, plate)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1.6, location=(tx, -2, W * 0.75 + 0.8))
        o = bpy.context.object; o.scale = (1.2, 1, 0.6); a(o, hull)
        for dz in (-0.3, 0.3):
            bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.18, depth=6, location=(tx + 3.5, -2.6, W * 0.75 + 1.0 + dz),
                                                rotation=(0, math.pi / 2 - 0.25, 0))
            a(bpy.context.object, dark)
    # hangaråpning mot kikkerten, varmt lys innenfra
    HX = 4.0
    bpy.ops.mesh.primitive_cube_add(size=1, location=(HX, -W * 1.0, -0.6))
    o = bpy.context.object; o.scale = (11, 0.3, 4.2); a(o, mat_emit("HangarLys", (1.0, 0.70, 0.40, 1), 3.0))
    for i in range(5):  # silhuetter av maskiner inne i hangaren
        bpy.ops.mesh.primitive_cube_add(size=1, location=(HX - 4 + i * 2, -W * 1.03, -1.6 + random.uniform(0, 1.2)))
        o = bpy.context.object; o.scale = (random.uniform(0.6, 1.4), 0.1, random.uniform(0.8, 2.2)); a(o, dark)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(HX, -W * 1.02, -2.75))
    o = bpy.context.object; o.scale = (12, 2.2, 0.25); a(o, dark)    # dekk-kant
    for cx in (-5.6, 5.6):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(HX + cx, -W * 1.0, -0.6))
        o = bpy.context.object; o.scale = (0.5, 0.9, 4.6); a(o, plate)
    # brudd med gnister
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.6, location=(-20, -W * 0.95, 1.0))
    o = bpy.context.object; o.scale = (1.4, 0.6, 1); a(o, mat_emit("Brudd", (1.0, 0.5, 0.2, 1), 9))
    for i in range(26):
        d_ = Vector((random.uniform(-1, 0.6), random.uniform(-1.6, -0.2), random.uniform(-0.8, 1))).normalized()
        p0 = Vector((-20, -W * 1.05, 1.0)) + d_ * random.uniform(0.5, 4)
        bpy.ops.mesh.primitive_cylinder_add(vertices=5, radius=0.04, depth=0.6, location=p0)
        o = bpy.context.object; o.rotation_euler = d_.to_track_quat('Z', 'Y').to_euler()
        a(o, mat_emit("Gnist", (1.0, 0.8, 0.4, 1), 14))
    # motorer bak
    for zz in (-2, 2):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=1.5, depth=0.4, location=(-L * 0.5 - 0.3, -1, zz),
                                            rotation=(0, math.pi / 2, 0))
        a(bpy.context.object, mat_emit("HeltMotor", ENGINE_WARM, 10))
    return P, (HX, W)

armor = mat_simple("Rustning", (0.62, 0.56, 0.42, 1), metallic=0.3, rough=0.5)
armor2 = mat_simple("Rustning2", (0.35, 0.16, 0.12, 1), metallic=0.2, rough=0.6)
visor = mat_emit("Visir", (0.45, 0.95, 1.0, 1), 6)
def marine(pos, rot, scale=1.0, eva=False):
    """Marinesoldat i tung drakt, Moebius-silhuett: stor hjelm, ryggsekk, våpen."""
    e = empty_at(pos, rot)
    P = []
    def a(o, m):
        add(o, m); P.append(o); return o
    s = scale
    cloak = mat_simple("Kappe", (0.55, 0.12, 0.10, 1), rough=0.8)
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.24 * s, radius2=0.17 * s, depth=0.62 * s, location=(0, 0, 1.28 * s))
    a(bpy.context.object, armor)                                     # brystplate, smal midje
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.15 * s, depth=0.2 * s, location=(0, 0, 0.92 * s))
    a(bpy.context.object, armor2)                                    # belte
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16 * s, location=(0, 0, 1.78 * s))
    o = bpy.context.object; o.scale = (1, 1.15, 1.1); a(o, armor)    # hjelm
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.02 * s, 1.95 * s))
    o = bpy.context.object; o.scale = (0.03 * s, 0.26 * s, 0.1 * s); a(o, armor2)   # hjelmkam
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.15 * s, 1.78 * s))
    o = bpy.context.object; o.scale = (0.2 * s, 0.04 * s, 0.05 * s); a(o, visor)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.2 * s, 1.35 * s))
    o = bpy.context.object; o.scale = (0.3 * s, 0.12 * s, 0.4 * s); a(o, armor2)    # ryggsekk
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.28 * s, 0.95 * s), rotation=(math.radians(-12), 0, 0))
    o = bpy.context.object; o.scale = (0.42 * s, 0.02 * s, 1.1 * s); a(o, cloak)    # kappe
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.075 * s, depth=0.95 * s, location=(sx * 0.11 * s, 0, 0.47 * s),
                                            rotation=(0, sx * 0.05, 0))
        a(bpy.context.object, armor2)                                # lange ben
        bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * 0.11 * s, -0.05 * s, 0.05 * s))
        o = bpy.context.object; o.scale = (0.1 * s, 0.22 * s, 0.1 * s); a(o, armor)   # støvler
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12 * s, location=(sx * 0.27 * s, 0, 1.55 * s))
        o = bpy.context.object; o.scale = (1.3, 1, 0.8); a(o, armor)  # skulderplate
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.05 * s, depth=0.6 * s, location=(sx * 0.3 * s, -0.05 * s, 1.22 * s))
        a(bpy.context.object, armor2)                                # armer
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.035 * s, depth=1.1 * s, location=(0.22 * s, -0.18 * s, 1.3 * s),
                                        rotation=(math.radians(12), 0, 0))
    a(bpy.context.object, mat_simple("Våpen", (0.1, 0.1, 0.1, 1)))   # langt våpen holdt opp
    if eva:  # dyse-glød fra ryggsekken
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.12 * s, radius2=0, depth=0.7 * s, location=(0, 0.45 * s, 0.75 * s),
                                        rotation=(math.pi, 0, 0))
        a(bpy.context.object, mat_emit("Dyse", ENGINE_COLD, 8))
    for p_ in P:
        p_.parent = e
    return e

if VIEW in ("kikkert", "utsikt"):
    yaw_h = math.atan2(HERO.y - EYE.y, HERO.x - EYE.x) - math.pi / 2   # siden mot kikkerten
    hp, (HX, W) = hero_ship()
    hroot = empty_at(HERO, (0, math.radians(-4), yaw_h))
    for p_ in hp:
        p_.parent = hroot
    # folk på dekk-kanten og ute i rommet, med livliner
    for i, dx in enumerate((-3.5, -1.8, 0.2, 2.6, 4.4)):
        m = marine((HX + dx, -W * 1.05, -2.6), (0, 0, random.uniform(-0.4, 0.4)), 1.0)
        m.parent = hroot
    for i, (dx, dy, dz) in enumerate(((-2.0, -4.5, 1.5), (3.0, -6.0, 3.2), (6.5, -3.8, -0.5))):
        m = marine((HX + dx, -W + dy, dz), (random.uniform(-0.8, 0.8), random.uniform(-0.8, 0.8), random.uniform(0, 6)), 1.0, eva=True)
        m.parent = hroot
        p0 = Vector((HX + dx * 0.4, -W * 1.02, -1.5)); p1 = Vector((HX + dx, -W + dy, dz + 1.2))
        cd = bpy.data.curves.new("line", 'CURVE'); cd.dimensions = '3D'; cd.bevel_depth = 0.03
        sp = cd.splines.new('BEZIER'); sp.bezier_points.add(1)
        for bp, pp in zip(sp.bezier_points, (p0, p1)):
            bp.co = pp; bp.handle_left_type = bp.handle_right_type = 'AUTO'
        lo = bpy.data.objects.new("Livline", cd); coll.objects.link(lo); lo.parent = hroot
        cd.materials.append(mat_simple("Line", (0.85, 0.75, 0.5, 1)))
    # fiendtlige sporprosjektiler og en stråle forbi helteskipet
    tracers(HERO + Vector((40, 20, 8)), HERO + Vector((-6, -4, 2)), 30, 0.6)
    beam(HERO + Vector((-60, 40, 16)), HERO + Vector((50, 30, 22)), 0.25, (0.55, 0.85, 1.0, 1), 16)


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
    "kikkert": ((-0.6, 7.2, 1.65), (4.5, 16.0, 2.4), 30),
    "utsikt": (tuple(EYE + (HERO - EYE).normalized() * 0.9), tuple(HERO + Vector((2, 0, 1))), 95),
}
loc, tgt, lens = cams[VIEW]
bpy.ops.object.camera_add(location=loc)
cam = bpy.context.object
cam.data.lens = lens
cam.data.clip_end = 3000
cam.data.clip_start = 0.01
d = Vector(tgt) - Vector(loc)
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam
if VIEW == "utsikt":
    for k in kik:
        k.hide_render = True
    cam.data.dof.use_dof = False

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
    if VIEW == "utsikt":
        out_img = gl.outputs['Image']
        masks = []
        for cx in (0.34, 0.66):
            em = tree.nodes.new('CompositorNodeEllipseMask')
            for nm, val in (('Position', (cx, 0.5)), ('Size', (0.48, 0.48))):
                if nm in em.inputs:
                    try: em.inputs[nm].default_value = val
                    except Exception as ex2: print('maske', nm, ex2)
            try:
                em.x = cx; em.y = 0.5; em.width = 0.48; em.height = 0.48
            except Exception:
                pass
            masks.append(em)
        mx = tree.nodes.new('CompositorNodeMath') if hasattr(bpy.types, 'CompositorNodeMath') else tree.nodes.new('ShaderNodeMath')
        mx.operation = 'MAXIMUM'
        tree.links.new(masks[0].outputs[0], mx.inputs[0]); tree.links.new(masks[1].outputs[0], mx.inputs[1])
        bl = tree.nodes.new('CompositorNodeBlur') if hasattr(bpy.types, 'CompositorNodeBlur') else None
        mul = tree.nodes.new('ShaderNodeMix') if not hasattr(bpy.types, 'CompositorNodeMixRGB') else tree.nodes.new('CompositorNodeMixRGB')
        try:
            mul.data_type = 'RGBA'; mul.blend_type = 'MULTIPLY'
        except Exception:
            mul.blend_type = 'MULTIPLY'
        ins = [x for x in mul.inputs if x.type == 'RGBA']
        fac = [x for x in mul.inputs if x.name in ('Factor', 'Fac')][0]
        fac.default_value = 1.0
        tree.links.new(out_img, ins[0])
        src = mx.outputs[0]
        if bl is not None:
            try:
                for nm, val in (('Size', (14, 14)),):
                    if nm in bl.inputs: bl.inputs[nm].default_value = val
                tree.links.new(mx.outputs[0], bl.inputs[0]); src = bl.outputs[0]
            except Exception as ex3:
                print('blur', ex3)
        tree.links.new(src, ins[1])
        outs = [x for x in mul.outputs if x.type == 'RGBA']
        tree.links.new(outs[0], go.inputs[0])
    else:
        tree.links.new(gl.outputs['Image'], go.inputs[0])
except Exception as ex:
    print("BLOOM av:", ex)

sc.render.filepath = f"{OUT}/romslag-{VIEW}-render.png"
bpy.ops.render.render(write_still=True)
print("FERDIG", VIEW)
