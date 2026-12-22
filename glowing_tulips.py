"""Tulip pink berpendar dari pigmen huruf, gaya sama seperti glowing_lilies.
Jalankan: python glowing_tulips.py
Butuh: pip install pygame pillow
Klik / SPASI mengulang, ESC keluar.
"""
import math, os, random
import pygame
from PIL import Image

random.seed(11)
FOLDER = os.path.dirname(os.path.abspath(__file__))
LEBAR, TINGGI = 540, 960
USERNAME = "for u aul"
KATA = "tulipbloompetal*+"

gambar = Image.open(os.path.join(FOLDER, "tulip.jpg")).convert("RGB")
gambar.thumbnail((LEBAR, TINGGI))
gw, gh = gambar.size
ox, oy = (LEBAR - gw) // 2, (TINGGI - gh) // 2
piksel = gambar.load()

target = []
for y in range(0, gh, 4):
    for x in range(0, gw, 4):
        r, g, b = piksel[x, y]
        if r < 26 and g < 26 and b < 26:
            continue
        target.append((ox + x, oy + y, (r, g, b)))

pygame.init()
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption(USERNAME)
jam = pygame.time.Clock()
font = pygame.font.SysFont("consolas,couriernew,monospace", 9, bold=True)
font_hud = pygame.font.SysFont("consolas,couriernew,monospace", 15)

GLYPH = {}
def glyph(warna, huruf):
    kunci = (warna[0] // 16, warna[1] // 16, warna[2] // 16, huruf)
    if kunci not in GLYPH:
        c = tuple(min(255, v * 16 + 8) for v in kunci[:3])
        GLYPH[kunci] = font.render(KATA[huruf], True, c)
    return GLYPH[kunci]

def buat_pigmen():
    return [{
        "sx": tx + random.uniform(-220, 220), "sy": ty + random.uniform(240, 520),
        "tx": tx, "ty": ty, "warna": warna,
        "tunda": (1 - ty / TINGGI) * 2.6 + random.uniform(0, 1.1),
        "huruf": random.randrange(len(KATA)),
        "goyang": random.uniform(0, math.tau),
    } for tx, ty, warna in target]

pigmen = buat_pigmen()
kilau = [(random.uniform(0, LEBAR), random.uniform(0, TINGGI), random.uniform(0, math.tau))
         for _ in range(90)]
mulai = pygame.time.get_ticks() / 1000
jalan = True
while jalan:
    for e in pygame.event.get():
        if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
            jalan = False
        if e.type == pygame.MOUSEBUTTONDOWN or (e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE):
            pigmen = buat_pigmen()
            mulai = pygame.time.get_ticks() / 1000
    t = (pygame.time.get_ticks() / 1000 - mulai) % 15
    layar.fill((4, 2, 3))
    tampil = 0
    for p in pigmen:
        k = max(0.0, min(1.0, (t - p["tunda"]) / 2.2))
        if k <= 0:
            continue
        tampil += 1
        k = 1 - (1 - k) ** 3
        napas = 0.88 + 0.12 * math.sin(t * 1.4 + p["ty"] / 90)
        warna = tuple(int(c * napas) for c in p["warna"])
        x = p["sx"] + (p["tx"] - p["sx"]) * k + math.sin(t * 1.6 + p["goyang"]) * 1.6 * k
        y = p["sy"] + (p["ty"] - p["sy"]) * k
        layar.blit(glyph(warna, p["huruf"]), (x, y))
    if t > 5.2:
        permukaan = pygame.image.fromstring(gambar.tobytes(), gambar.size, "RGB")
        permukaan.set_alpha(min(255, int((t - 5.2) / 1.8 * 255)))
        layar.blit(permukaan, (ox, oy))
    for kx, ky, f in kilau:
        a = math.sin(t * 2.4 + f)
        if a > 0.55:
            layar.blit(font.render("*", True, (255, 225, 190)), (kx, ky))
    bloom = min(1.0, t / 5.2)
    baris = [USERNAME, f"bloom {bloom:4.0%}   glow {min(1.0, bloom + 0.05):4.0%}",
             f"letters {tampil:,}"]
    for i, s in enumerate(baris):
        warna = (255, 215, 232) if i == 0 else (150, 130, 145)
        layar.blit(font_hud.render(s, True, warna), (18, TINGGI - 78 + i * 20))
    pygame.display.flip()
    jam.tick(60)
pygame.quit()
