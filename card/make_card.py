import qrcode
from PIL import Image, ImageDraw, ImageFont
from qrcode.image.pil import PilImage

URL = "https://liamcanning.github.io/katsxmas/"
W, H = 1240, 1748  # A6 at 300 dpi
PAPER, INK, GOLD = (255, 241, 243), (74, 19, 48), (226, 85, 127)
SUP = "/System/Library/Fonts/Supplemental/"
serif = lambda s: ImageFont.truetype(SUP + "Georgia.ttf", s)
serif_i = lambda s: ImageFont.truetype(SUP + "Georgia Italic.ttf", s)
sans = lambda s: ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([40, 40, W - 41, H - 41], outline=GOLD, width=4)
d.rectangle([58, 58, W - 59, H - 59], outline=GOLD, width=1)
import random; random.seed(7)
for _ in range(60):
    x, y, r = random.randint(80, W-80), random.randint(80, H-80), random.choice([3,4,5,6])
    if 260 < x < 980 and 660 < y < 1380: continue
    d.ellipse([x-r, y-r, x+r, y+r], fill=(248, 196, 212))

def centre(y, text, font, fill, spacing=0):
    if spacing:
        widths = [d.textlength(c, font=font) for c in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = (W - total) / 2
        for c, w in zip(text, widths):
            d.text((x, y), c, font=font, fill=fill); x += w + spacing
    else:
        d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

centre(150, "MERRY CHRISTMAS", sans(38), GOLD, spacing=8)
centre(215, "Kat,", ImageFont.truetype(SUP + "SnellRoundhand.ttc", 230, index=2), GOLD)
centre(430, "scan me", serif_i(150), INK)

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=0)
qr.add_data(URL); qr.make(fit=True)
q = qr.make_image(fill_color=INK, back_color=PAPER).convert("RGB").resize((640, 640), Image.NEAREST)
img.paste(q, ((W - 640) // 2, 700))

centre(1420, "Three clues. Three guesses.", serif(54), INK)
centre(1500, "One present.", serif_i(54), INK)

out = "/Users/liam/Developer/katsxmas/card/Kat QR card"
img.save(out + ".png", dpi=(300, 300))
