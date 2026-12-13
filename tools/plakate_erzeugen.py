"""Erzeugt die Meme-Plakate fuer die ALMAN-BOXFIGHT-Arena.

Alle Plakate sind eigene Motive (nur Text und einfache Formen, keine fremden
Logos, Marken oder Fotos), damit sie die Regeln fuer veroeffentlichte Inseln
nicht verletzen.

Ausgabe: assets/plakate/*.png, je 1024 x 1024 Pixel (Zweierpotenz, wie UEFN
es fuer Texturen ausserhalb der UI verlangt).

Aufruf (aus dem Ordner alman-boxfight):
    python3 tools/plakate_erzeugen.py
"""

from pathlib import Path
import random

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
OUT = Path(__file__).resolve().parent.parent / "assets" / "plakate"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (Dateiname, Kopfzeile, Haupttext, Unterzeile, Hintergrund, Akzentfarbe, Stempel)
PLAKATE = [
    ("01_ruhezeit", "HAUSORDNUNG", "RUHEZEIT\n13–15 UHR", "Bauen nur mit\nschriftlicher Genehmigung!",
     "#F4EBD0", "#B3261E", "AMTLICH"),
    ("02_ordnung", "MERKE", "ORDNUNG\nMUSS SEIN", "Auch beim Editieren.",
     "#FFFFFF", "#1F3A93", "GEPRÜFT"),
    ("03_muelltrennung", "HINWEIS", "MÜLL\nTRENNEN!", "Gelb · Blau · Bio · Rest\nund Holz extra.",
     "#E8F1E4", "#2E7D32", "PFLICHT"),
    ("04_schon_immer", "WEISHEIT DES TAGES", "DAS HABEN\nWIR SCHON\nIMMER SO\nGEMACHT", "– Herr Müller, 3. OG",
     "#FFF6D6", "#6D4C41", "ZITAT"),
    ("05_pfand", "ACHTUNG", "PFAND\nGEHÖRT\nDANEBEN!", "Nicht in den Mülleimer.",
     "#E3F2FD", "#0D47A1", "25 CENT"),
    ("06_sandalen", "DRESSCODE", "SOCKEN IN\nSANDALEN", "Ab 20 °C verpflichtend.",
     "#FCE4EC", "#AD1457", "STIL"),
    ("07_formular", "AMT FÜR BOXFIGHTS", "BITTE\nFORMULAR\nAUSFÜLLEN", "Antrag auf eine Rampe\n(dreifach, mit Durchschlag)",
     "#EDE7F6", "#4527A0", "EINGANG"),
    ("08_rasen", "NACHBARSCHAFT", "SONNTAGS\nKEIN\nRASENMÄHEN", "Pumpen ist erlaubt.",
     "#F1F8E9", "#33691E", "RUHE"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_multiline(draw, text, path, max_w, max_h, start):
    size = start
    while size > 20:
        f = font(path, size)
        box = draw.multiline_textbbox((0, 0), text, font=f, spacing=size // 6, align="center")
        if box[2] - box[0] <= max_w and box[3] - box[1] <= max_h:
            return f
        size -= 4
    return font(path, size)


def paper_noise(img, seed):
    rnd = random.Random(seed)
    px = img.load()
    for _ in range(22000):
        x, y = rnd.randrange(SIZE), rnd.randrange(SIZE)
        r, g, b = px[x, y][:3]
        d = rnd.randint(-10, 6)
        px[x, y] = (max(0, min(255, r + d)), max(0, min(255, g + d)), max(0, min(255, b + d)))


def make(name, head, main, sub, bg, accent, stamp, seed):
    img = Image.new("RGB", (SIZE, SIZE), bg)
    paper_noise(img, seed)
    d = ImageDraw.Draw(img)

    # Rahmen
    d.rectangle([28, 28, SIZE - 29, SIZE - 29], outline=accent, width=14)
    d.rectangle([56, 56, SIZE - 57, SIZE - 57], outline=accent, width=3)

    # Kopfband
    d.rectangle([56, 56, SIZE - 57, 186], fill=accent)
    f_head = fit_multiline(d, head, FONT_BOLD, SIZE - 200, 90, 72)
    d.text((SIZE / 2, 121), head, font=f_head, fill="#FFFFFF", anchor="mm")

    # Haupttext
    f_main = fit_multiline(d, main, FONT_BOLD, SIZE - 180, 420, 170)
    d.multiline_text((SIZE / 2, 440), main, font=f_main, fill="#1A1A1A", anchor="mm",
                     align="center", spacing=f_main.size // 6)

    # Trennlinie und Unterzeile
    d.line([180, 690, SIZE - 180, 690], fill=accent, width=6)
    f_sub = fit_multiline(d, sub, FONT_REG, SIZE - 220, 120, 56)
    d.multiline_text((SIZE / 2, 770), sub, font=f_sub, fill="#333333", anchor="mm",
                     align="center", spacing=10)

    # Stempel (leicht schraeg, unten, ueberdeckt keinen Text)
    st = Image.new("RGBA", (340, 110), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([5, 5, 334, 104], radius=14, outline=accent, width=8)
    f_st = fit_multiline(sd, stamp, FONT_BOLD, 290, 70, 64)
    sd.text((170, 56), stamp, font=f_st, fill=accent, anchor="mm")
    st = st.rotate(-6, expand=True, resample=Image.BICUBIC)
    alpha = st.split()[3].point(lambda a: int(a * 0.8))
    st.putalpha(alpha)
    img.paste(st, ((SIZE - st.width) // 2, 905 - st.height // 2), st)

    img.save(OUT / f"{name}.png", optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for i, p in enumerate(PLAKATE):
        make(*p, seed=i)
    print(f"{len(PLAKATE)} Plakate in {OUT}")


if __name__ == "__main__":
    main()
