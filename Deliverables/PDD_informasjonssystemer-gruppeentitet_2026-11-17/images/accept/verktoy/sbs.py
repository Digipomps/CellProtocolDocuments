import sys, os
from PIL import Image, ImageDraw, ImageFont
img_dir, acc = sys.argv[1], sys.argv[2]
label = sys.argv[3] if len(sys.argv) > 3 else "Faktisk"
names = ["gruppe-forslag-laptop","gruppe-forslag-iphone","gruppe-eier-fylt-laptop","gruppe-eier-fylt-iphone","gi-rolle-laptop","gi-rolle-iphone","min-rolle-gyldig-laptop","min-rolle-gyldig-iphone","min-rolle-trukket-laptop","min-rolle-trukket-iphone"]
font = None
for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
    if os.path.exists(f): font = ImageFont.truetype(f, 36); break
font = font or ImageFont.load_default()
for n in names:
    a = Image.open(f"{img_dir}/{n}-v2.png").convert("RGB"); b = Image.open(f"{acc}/{n}-faktisk.png").convert("RGB")
    gap, head = 40, 80
    W = a.width + gap + b.width; H = head + max(a.height, b.height)
    c = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(c)
    d.text((10, 20), "Godkjent v2", fill="black", font=font)
    d.text((a.width + gap + 10, 20), label, fill="black", font=font)
    c.paste(a, (0, head)); c.paste(b, (a.width + gap, head))
    d.line([(a.width + gap//2, 0), (a.width + gap//2, H)], fill="#999999", width=2)
    c.save(f"{acc}/{n}-side-om-side.png"); print(n, a.size, b.size, c.size)
