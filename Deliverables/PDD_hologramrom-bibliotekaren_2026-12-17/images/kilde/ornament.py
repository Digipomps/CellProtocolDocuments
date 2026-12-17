"""Lager ornamentmasken for plattformen: hvit = hvit marmor, svart = svart marmor.

Flettebånd i polarkoordinater etter blyanttegningen (keltiske fletter, bladformer
som stråler ut fra midten). Kjøres med python3 (numpy + Pillow).
Bruk: python3 ornament.py <utmappe>
"""
import sys, math
import numpy as np
from PIL import Image

N = 4096
out = sys.argv[1]
y, x = np.mgrid[0:N, 0:N].astype(np.float32)
u = (x / (N - 1)) * 2 - 1
v = (y / (N - 1)) * 2 - 1
r = np.sqrt(u * u + v * v)
th = np.arctan2(v, u)
mask = np.zeros((N, N), dtype=np.float32)

def band(dist, w):
    return (np.abs(dist) < w).astype(np.float32)

def ring(r0, w):
    return band(r - r0, w)

# Kantringer
for r0, w in [(0.985, 0.006), (0.955, 0.004), (0.80, 0.004), (0.77, 0.006),
              (0.42, 0.005), (0.39, 0.003), (0.17, 0.006)]:
    mask = np.maximum(mask, ring(r0, w))

def plait(rc, amp, n, w, phase=0.0):
    """To tråder som krysser hverandre, tegnet som omriss, med over/under ved kryssene."""
    s1 = rc + amp * np.sin(n * th + phase)
    s2 = rc - amp * np.sin(n * th + phase)
    full_a = np.abs(r - s1) < w
    full_b = np.abs(r - s2) < w
    out_a = full_a & ~(np.abs(r - s1) < w * 0.42)
    out_b = full_b & ~(np.abs(r - s2) < w * 0.42)
    k = np.floor((n * th + phase) / math.pi).astype(np.int32)
    a_under = (k % 2 == 0)
    # Den tråden som går under, viskes ut der den andre tråden ligger over (med litt luft).
    over_b = np.abs(r - s2) < w * 1.35
    over_a = np.abs(r - s1) < w * 1.35
    out_a = out_a & ~(a_under & over_b)
    out_b = out_b & ~(~a_under & over_a)
    return (out_a | out_b).astype(np.float32), None

# Ytre flettebånd mellom 0.80 og 0.955
p, _ = plait(0.877, 0.052, 22, 0.024)
mask = np.maximum(mask, p)
p2, _ = plait(0.877, 0.052, 36, 0.010, phase=math.pi / 2)
mask = np.maximum(mask, p2 * 0.0)  # bare én fletting; behold variabelen for justering

# Bladformer (spissbuer) mellom 0.42 og 0.77, som i tegningens nedre del
petals = 16
t = (th * petals / (2 * math.pi)) % 1.0 - 0.5  # -0.5..0.5 innen hvert blad
rr = (r - 0.42) / (0.77 - 0.42)  # 0..1
inside = (rr > 0) & (rr < 1)
halfw = 0.42 * np.clip(np.sin(np.clip(rr, 0, 1) * math.pi), 0, 1) ** 0.8
outline = inside & (np.abs(np.abs(t) - halfw) < 0.018)
inner = inside & (np.abs(np.abs(t) - halfw * 0.55) < 0.012) & (rr > 0.12) & (rr < 0.88)
spine = inside & (np.abs(t) < 0.008) & (rr > 0.2) & (rr < 0.8)
mask = np.maximum(mask, (outline | inner | spine).astype(np.float32))

# Indre flette rundt fremviseren
p3, _ = plait(0.29, 0.07, 10, 0.026)
mask = np.maximum(mask, p3)

# Spiraler (som tegningens trippelspiraler) mellom bladene
for i in range(petals):
    a0 = (i + 0.5) * 2 * math.pi / petals
    cx, cy = 0.66 * math.cos(a0), 0.66 * math.sin(a0)
    dx, dy = u - cx, v - cy
    rs = np.sqrt(dx * dx + dy * dy)
    ts = np.arctan2(dy, dx)
    spiral_r = 0.004 + 0.0075 * ((ts - a0) % (2 * math.pi))
    sp = (rs < 0.05) & (np.abs(rs - spiral_r) < 0.0035)
    mask = np.maximum(mask, sp.astype(np.float32))

mask[r > 1.0] = 0
img = Image.fromarray((mask * 255).astype(np.uint8), 'L')
img.save(f"{out}/ornament_gulv.png")

# Rekkverksfrise: flettebånd på en rett stripe (gjentas rundt rekkverket)
W, H = 4096, 256
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
s = xx / W * 2 * math.pi * 24
c = yy / H - 0.5
s1 = 0.28 * np.sin(s); s2 = -s1
fa = np.abs(c - s1) < 0.09; fb = np.abs(c - s2) < 0.09
oa = fa & ~(np.abs(c - s1) < 0.04); ob = fb & ~(np.abs(c - s2) < 0.04)
k = np.floor(s / math.pi).astype(np.int32); au = (k % 2 == 0)
oa = oa & ~(au & (np.abs(c - s2) < 0.12)); ob = ob & ~(~au & (np.abs(c - s1) < 0.12))
a, b = oa, ob
edge = (np.abs(c) > 0.43)
fr = (a | b | edge).astype(np.uint8) * 255
Image.fromarray(fr, 'L').save(f"{out}/ornament_frise.png")
print("ok", out)
