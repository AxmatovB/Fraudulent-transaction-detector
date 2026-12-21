"""README uchun banner rasmini yaratadi: docs/images/banner.png

    python scripts/make_banner.py

Faqat Pillow kerak. Rasm kod bilan chiziladi (tashqi rasm ishlatilmaydi).
Ranglar dasturning o'z oynasidagi ranglar bilan bir xil (fraud_detector/theme.py).
Bannerdagi raqamlar README'dagi o'lchangan natijalardan olingan.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, S = 1280, 400, 2          # S — silliq chiziqlar uchun 2x chizib kichraytiramiz
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images" / "banner.png"

BG, CARD, CARD2, BORDER = (13, 17, 23), (22, 27, 34), (28, 33, 40), (48, 54, 61)
BLUE, GREEN, RED = (88, 166, 255), (63, 185, 80), (248, 81, 73)
ORANGE, PURPLE, YELLOW = (240, 136, 62), (188, 140, 255), (210, 153, 34)
TEXT, MUTED = (230, 237, 243), (139, 148, 158)
MODELS = [("Logistic Regression", BLUE), ("Decision Tree", ORANGE),
          ("Random Forest", GREEN), ("XGBoost", RED), ("LightGBM", PURPLE)]


def font(size, weight="regular", mono=False):
    if mono:
        names = ["DejaVuSansMono-Bold.ttf" if weight == "bold" else "DejaVuSansMono.ttf",
                 "consola.ttf", "Menlo.ttc"]
    else:
        names = {"bold": ["Inter-Bold.otf", "DejaVuSans-Bold.ttf", "arialbd.ttf"],
                 "semi": ["Inter-SemiBold.otf", "DejaVuSans-Bold.ttf", "arialbd.ttf"],
                 "regular": ["Inter-Medium.otf", "DejaVuSans.ttf", "arial.ttf"]}[weight]
    dirs = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu",
            "/Library/Fonts", "C:/Windows/Fonts", ""]
    for n in names:
        for d in dirs:
            try:
                return ImageFont.truetype(str(Path(d) / n) if d else n, int(size * S))
            except OSError:
                continue
    return ImageFont.load_default()


def s(*v):
    return [x * S for x in v]


def text(d, xy, t, f, fill, anchor="la"):
    d.text(s(*xy), t, font=f, fill=fill, anchor=anchor)


def text_w(d, t, f):
    return d.textlength(t, font=f) / S


def glow(img, box, color, radius=60, alpha=70):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(s(*box), fill=color + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(radius * S))
    img.alpha_composite(layer)


def main():
    img = Image.new("RGBA", (W * S, H * S), BG + (255,))
    d = ImageDraw.Draw(img)

    # Fon: nozik to'r va yorug'lik dog'lari
    for x in range(0, W, 40):
        d.line(s(x, 0, x, H), fill=(19, 24, 31), width=S)
    for y in range(0, H, 40):
        d.line(s(0, y, W, y), fill=(19, 24, 31), width=S)
    glow(img, (-120, -160, 420, 300), BLUE, 90, 45)
    glow(img, (880, 120, 1360, 520), RED, 100, 40)
    d = ImageDraw.Draw(img)

    # Tepada model ranglaridagi chiziq
    seg = W / len(MODELS)
    for i, (_, c) in enumerate(MODELS):
        d.rectangle(s(i * seg, 0, (i + 1) * seg, 4), fill=c)

    # ── Chap tomon: nom va asosiy faktlar ──────────────────────
    x0 = 64
    f_tag = font(13, "semi")
    tag = "PYTHON  ·  MACHINE LEARNING  ·  TKINTER GUI"
    tw = text_w(d, tag, f_tag)
    d.rounded_rectangle(s(x0, 52, x0 + tw + 28, 80), radius=14 * S,
                        fill=(17, 34, 56), outline=(31, 73, 125), width=S)
    text(d, (x0 + 14, 66), tag, f_tag, BLUE, "lm")

    f_title = font(44, "bold")
    text(d, (x0, 100), "Fraudulent Transaction", f_title, TEXT)
    text(d, (x0, 152), "Detector", f_title, TEXT)
    dw = text_w(d, "Detector", f_title)
    d.rounded_rectangle(s(x0 + dw + 14, 168, x0 + dw + 30, 184), radius=4 * S, fill=RED)

    text(d, (x0, 216), "Kredit karta firibgarligini 5 ta model bilan aniqlash",
         font(19, "semi"), BLUE)

    # Faktlar (README'dagi o'lchangan qiymatlar)
    stats = [("284,807", "tranzaksiya"), ("492", "fraud · 0.17%"), ("0.98", "ROC-AUC")]
    bx = x0
    f_num, f_lbl = font(22, "bold"), font(12)
    for i, (num, lbl) in enumerate(stats):
        w = max(text_w(d, num, f_num), text_w(d, lbl, f_lbl)) + 32
        d.rounded_rectangle(s(bx, 262, bx + w, 326), radius=10 * S,
                            fill=CARD, outline=BORDER, width=S)
        text(d, (bx + 16, 274), num, f_num, [TEXT, RED, GREEN][i])
        text(d, (bx + 16, 304), lbl, f_lbl, MUTED)
        bx += w + 12

    # Model nuqtalari
    f_m = font(12, "semi")
    mx = x0
    for name, c in MODELS:
        d.ellipse(s(mx, 349, mx + 9, 358), fill=c)
        text(d, (mx + 15, 354), name, f_m, MUTED, "lm")
        mx += 15 + text_w(d, name, f_m) + 20

    # ── O'ng tomon: dastur oynasiga o'xshash panel ─────────────
    px0, py0, px1, py1 = 700, 44, 1216, 364
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(s(px0 + 6, py0 + 12, px1 + 6, py1 + 12),
                                             radius=14 * S, fill=(0, 0, 0, 150))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14 * S)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(s(px0, py0, px1, py1), radius=14 * S, fill=CARD, outline=BORDER, width=S)
    d.rounded_rectangle(s(px0, py0, px1, py0 + 36), radius=14 * S, fill=CARD2)
    d.rectangle(s(px0, py0 + 22, px1, py0 + 36), fill=CARD2)
    d.line(s(px0, py0 + 36, px1, py0 + 36), fill=BORDER, width=S)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse(s(px0 + 16 + i * 18, py0 + 13, px0 + 26 + i * 18, py0 + 23), fill=c)
    text(d, ((px0 + px1) / 2, py0 + 18), "Fraud Detection — tranzaksiyalar oqimi",
         font(12, "semi"), MUTED, "mm")

    # Tranzaksiyalar jadvali
    f_h, f_row = font(11, "semi"), font(12, mono=True)
    cols = [px0 + 20, px0 + 80, px0 + 178, px0 + 286]
    hy = py0 + 54
    for cx, h in zip(cols, ["#", "Vaqt", "Summa", "Holat"]):
        text(d, (cx, hy), h, f_h, MUTED, "lm")
    rows = [("1041", "00:12:47", "$ 24.90", 0.01), ("1042", "00:12:51", "$ 3.50", 0.02),
            ("1043", "00:13:02", "$ 1.00", 0.97), ("1044", "00:13:09", "$ 149.00", 0.03),
            ("1045", "00:13:15", "$ 12.75", 0.01),
            ("1046", "00:13:22", "$ 57.30", 0.02)]
    ry = hy + 22
    for rid, t, amt, p in rows:
        fraud = p > 0.5
        if fraud:
            d.rounded_rectangle(s(px0 + 10, ry - 13, px0 + 370, ry + 13), radius=6 * S,
                                fill=(61, 21, 24), outline=RED, width=S)
        col = TEXT if fraud else (201, 209, 217)
        text(d, (cols[0], ry), rid, f_row, col, "lm")
        text(d, (cols[1], ry), t, f_row, col, "lm")
        text(d, (cols[2], ry), amt, f_row, col, "lm")
        lab, lc = ("FRAUD", RED) if fraud else ("normal", GREEN)
        d.ellipse(s(cols[3], ry - 4, cols[3] + 8, ry + 4), fill=lc)
        text(d, (cols[3] + 14, ry), lab, font(12, "bold") if fraud else f_row, lc, "lm")
        ry += 30

    # Modellar ovozi (1043-tranzaksiya uchun)
    vx0, vx1 = px0 + 390, px1 - 18
    d.line(s(px0 + 382, py0 + 46, px0 + 382, py1 - 14), fill=BORDER, width=S)
    text(d, (vx0, py0 + 54), "Modellar ovozi", f_h, MUTED, "lm")
    text(d, (vx0, py0 + 72), "#1043", font(11, mono=True), RED, "lm")
    vy = py0 + 98
    for (name, c), p in zip(MODELS, [1.00, 0.999, 0.97, 1.00, 0.999]):
        short = {"Logistic Regression": "LogReg", "Decision Tree": "D. Tree",
                 "Random Forest": "R. Forest"}.get(name, name)
        text(d, (vx0, vy), short, font(11, "semi"), c, "lm")
        d.rounded_rectangle(s(vx0, vy + 9, vx1, vy + 15), radius=3 * S, fill=(33, 38, 45))
        d.rounded_rectangle(s(vx0, vy + 9, vx0 + (vx1 - vx0) * p, vy + 15), radius=3 * S, fill=c)
        vy += 30

    # Pastki natija qatori
    by = py1 - 44
    d.rounded_rectangle(s(px0 + 14, by, px1 - 14, py1 - 14), radius=8 * S,
                        fill=(61, 21, 24), outline=RED, width=S)
    text(d, (px0 + 30, by + 15), "FIRIBGARLIK ANIQLANDI", font(13, "bold"), RED, "lm")
    text(d, (px1 - 30, by + 15), "5 / 5 model  ·  ehtimollik 96.9%",
         font(12, "semi"), (255, 166, 158), "rm")

    img = img.resize((W, H), Image.LANCZOS).convert("RGB")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, optimize=True)
    print(f"Saqlandi: {OUT}")


if __name__ == "__main__":
    main()
