import qrcode
from PIL import Image, ImageDraw, ImageFont
from qrcode.image.pil import PilImage

URL = "https://liamcanning.github.io/katsxmas/"
W, H = 1240, 1748  # A6 at 300 dpi
PAPER, INK, GOLD = (246, 239, 227), (11, 10, 20), (184, 134, 32)
SUP = "/System/Library/Fonts/Supplemental/"
serif = lambda s: ImageFont.truetype(SUP + "Georgia.ttf", s)
serif_i = lambda s: ImageFont.truetype(SUP + "Georgia Italic.ttf", s)
sans = lambda s: ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([40, 40, W - 41, H - 41], outline=GOLD, width=4)

def centre(y, text, font, fill, spacing=0):
    if spacing:
        widths = [d.textlength(c, font=font) for c in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = (W - total) / 2
        for c, w in zip(text, widths):
            d.text((x, y), c, font=font, fill=fill); x += w + spacing
    else:
        d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)

centre(150, "CHRISTMAS 2026", sans(38), GOLD, spacing=8)
centre(250, "Kat,", serif(150), INK)
centre(430, "scan me", serif_i(150), INK)

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=0)
qr.add_data(URL); qr.make(fit=True)
q = qr.make_image(fill_color=INK, back_color=PAPER).convert("RGB").resize((640, 640), Image.NEAREST)
img.paste(q, ((W - 640) // 2, 700))

centre(1420, "Three clues. Three guesses.", serif(54), INK)
centre(1500, "One present.", serif_i(54), INK)

out = "/Users/liam/Developer/katsxmas/card/Kat QR card"
img.save(out + ".png", dpi=(300, 300))
