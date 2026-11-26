#!/usr/bin/env python3
"""Reproduction fidele des 4 visuels GreenDeals fournis par le client, aux formats imprimeur (300 DPI + fond perdu 3mm, PDF exact)."""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import matplotlib, glob as _glob, qrcode

BASE = "/workspace/greendeals-marquage"
SRC = "/workspace/uploads-check/pdf/extracted"
DPI = 300
PPCM = DPI / 2.54
BLEED = 0.3
QR_URL = "https://wa.me/message/N5IALPFG43I4M1"

MPL = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
FONTS = {
    "bold": os.path.join(MPL, "DejaVuSans-Bold.ttf"),
    "reg": os.path.join(MPL, "DejaVuSans.ttf"),
}
_fc = {}
def F(name, size_cm):
    key = (name, round(size_cm * PPCM))
    if key not in _fc:
        _fc[key] = ImageFont.truetype(FONTS[name], int(round(size_cm * PPCM)))
    return _fc[key]

PILL = (74, 100, 48)
DARK = (10, 60, 35)
BRACKET = (63, 154, 60)
ORANGE = (216, 127, 24)
TITRE = (28, 28, 26)
SOMBRE = (40, 62, 35)
BLANC = (255, 255, 255)

def c2p(v): return int(round(v * PPCM))

def quad(p0, p1, p2, n=30):
    return [((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t**2*p2[0],
             (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t**2*p2[1]) for t in [i/n for i in range(n+1)]]

def rot(px, py, cx, cy, deg):
    a = math.radians(deg)
    dx, dy = px - cx, py - cy
    return (cx + dx*math.cos(a) - dy*math.sin(a), cy + dx*math.sin(a) + dy*math.cos(a))

def leaf_poly(cx, cy, L, W, deg):
    tip = (cx, cy - L/2); base = (cx, cy + L/2)
    return [rot(x, y, cx, cy, deg) for x, y in quad(tip, (cx - W, cy), base) + quad(base, (cx + W, cy), tip)]

# ---------- illustrations : extraction + amelioration ----------
def prep_assets():
    os.makedirs(f"{BASE}/assets", exist_ok=True)
    def up(img, factor=4):
        img = img.resize((img.width * factor, img.height * factor), Image.LANCZOS)
        return img.filter(ImageFilter.UnsharpMask(radius=3, percent=120, threshold=2))
    fl = Image.open(f"{SRC}/IgKRMI9t_img3.png").convert("RGB")
    W, H = fl.size
    up(fl.crop((int(0.025*W), int(0.025*H), int(0.28*W), int(0.40*H)))).save(f"{BASE}/assets/illu_haut_gauche.png")
    up(fl.crop((int(0.72*W), int(0.025*H), int(0.975*W), int(0.20*H)))).save(f"{BASE}/assets/illu_haut_droite.png")
    up(fl.crop((int(0.015*W), int(0.795*H), int(0.17*W), int(0.945*H)))).save(f"{BASE}/assets/illu_olives.png")
    pg = Image.open(f"{SRC}/U6u1VNPj_img3.png").convert("RGB")
    W, H = pg.size
    up(pg.crop((0, int(0.70*H), int(0.19*W), H))).save(f"{BASE}/assets/pg_bas_gauche.png")
    up(pg.crop((int(0.81*W), int(0.70*H), W, H))).save(f"{BASE}/assets/pg_bas_droite.png")
    lv = Image.open(f"{SRC}/UDEaHSIC_img3.png").convert("RGB")
    up(lv, 4).save(f"{BASE}/assets/pd_feuilles.png")

def paste_asset(im, name, x0, y0, x1, y1):
    """colle l'illustration dans le rectangle (cm, canvas)"""
    a = Image.open(f"{BASE}/assets/{name}")
    a = a.resize((max(1, c2p(x1 - x0)), max(1, c2p(y1 - y0))), Image.LANCZOS)
    im.paste(a, (c2p(x0), c2p(y0)))

# ---------- pictogrammes ----------
def icon_phone(d, cx, cy, size, color):
    s = size
    d.arc([cx - 0.55*s, cy - 0.55*s, cx + 0.55*s, cy + 0.55*s], start=300, end=150, fill=color, width=int(0.16*s))
    r = 0.22*s
    for ang in (330, 150):
        ax = cx + 0.55*s*math.cos(math.radians(ang))
        ay = cy + 0.55*s*math.sin(math.radians(ang))
        d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=color)

def icon_globe(d, cx, cy, size, color):
    s = size
    d.ellipse([cx - s/2, cy - s/2, cx + s/2, cy + s/2], outline=color, width=int(0.09*s))
    d.line([cx - s/2, cy, cx + s/2, cy], fill=color, width=int(0.07*s))
    d.ellipse([cx - 0.18*s, cy - s/2, cx + 0.18*s, cy + s/2], outline=color, width=int(0.06*s))

def icon_wa(d, cx, cy, qr_size):
    """logo WhatsApp simplifie au centre du QR"""
    r1 = qr_size * 0.105
    d.ellipse([cx - r1, cy - r1, cx + r1, cy + r1], fill=BLANC)
    r2 = qr_size * 0.088
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=PILL)
    rb = qr_size * 0.055
    d.ellipse([cx - rb, cy - rb, cx + rb, cy + rb], fill=BLANC)
    tail = [(cx - 0.010*qr_size, cy + 0.030*qr_size), (cx - 0.070*qr_size, cy + 0.075*qr_size), (cx - 0.015*qr_size, cy + 0.062*qr_size)]
    d.polygon(tail, fill=BLANC)
    icon_phone(d, cx, cy, qr_size * 0.10, PILL)

def draw_qr(im, cx_cm, cy_cm, size_cm, wa=True):
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=1)
    qr.add_data(QR_URL)
    qr.make(fit=True)
    m = qr.get_matrix()
    n = len(m)
    size = c2p(size_cm)
    q = Image.new("RGB", (size, size), BLANC)
    d = ImageDraw.Draw(q)
    ms = size / n
    for i, row in enumerate(m):
        for j, dark in enumerate(row):
            if dark:
                d.rectangle([j*ms, i*ms, (j+1)*ms - 0.5, (i+1)*ms - 0.5], fill=(15, 15, 15))
    if wa:
        icon_wa(d, size/2, size/2, size)
    im.paste(q, (c2p(cx_cm) - size//2, c2p(cy_cm) - size//2))

def frame(d, W, H, inset_cm, width_cm, color, radius_cm=0.8):
    d.rounded_rectangle([c2p(inset_cm), c2p(inset_cm), W - c2p(inset_cm), H - c2p(inset_cm)],
                        radius=c2p(radius_cm), outline=color, width=max(2, c2p(width_cm)))

# ---------- zones ----------
def flanc(w_cm, h_cm, out, y_design_cm=None):
    im, W, H = Image.new("RGB", (c2p(w_cm + 2*BLEED), c2p(h_cm + 2*BLEED)), BLANC), None, None
    W, H = im.size
    d = ImageDraw.Draw(im)
    if y_design_cm is None:
        y_design_cm = 0.0
    k = w_cm / 100.0
    # illustrations d'abord
    paste_asset(im, "illu_haut_gauche.png", 0.3 + 2.5*k, y_design_cm + 1.1*k, 0.3 + 28*k, y_design_cm + 17.2*k)
    paste_asset(im, "illu_haut_droite.png", 0.3 + 72*k, y_design_cm + 1.1*k, 0.3 + 97.5*k, y_design_cm + 8.6*k)
    # titre
    d.text((c2p(0.3 + 39*k), c2p(y_design_cm + 13.5*k)), "GreenDeals", font=F("bold", 6.2*k), fill=TITRE, anchor="mm")
    # bande verte
    bx0, by0, bx1, by1 = 0.3 + 1*k, y_design_cm + 18.4*k, 0.3 + 77*k, y_design_cm + 24.3*k
    d.rounded_rectangle([c2p(bx0), c2p(by0), c2p(bx1), c2p(by1)], radius=c2p(2.9*k), fill=PILL)
    d.text((c2p(0.3 + 39*k), c2p(y_design_cm + 21.35*k)), "Végétaux à prix négociés", font=F("bold", 2.8*k), fill=BLANC, anchor="mm")
    # ligne orange courbee
    sw = [(c2p(0.3 + 28*k + t*(20*k)), c2p(y_design_cm + 25.9*k - 0.8*k*math.sin(math.pi*t))) for t in [i/40 for i in range(41)]]
    d.line(sw, fill=ORANGE, width=max(2, c2p(0.22*k)))
    # creation & entretien
    d.text((c2p(0.3 + 39*k), c2p(y_design_cm + 28.8*k)), "Création & entretien de jardins", font=F("bold", 2.5*k), fill=SOMBRE, anchor="mm")
    # QR avec cadre noir fin
    qcx, qcy, qs = 0.3 + 85.5*k, y_design_cm + 25.6*k, 10.0*k
    pad = 0.55*k
    d.rectangle([c2p(qcx - qs/2 - pad), c2p(qcy - qs/2 - pad), c2p(qcx + qs/2 + pad), c2p(qcy + qs/2 + pad)], outline=(20, 20, 20), width=max(2, c2p(0.14*k)))
    draw_qr(im, qcx, qcy, qs)
    # bande du bas
    ty0, ty1 = y_design_cm + 34.4*k, y_design_cm + 40.8*k
    if y_design_cm == 0.0:
        ty1 = min(ty1, h_cm - 0.6)
    d.rounded_rectangle([c2p(0.3 + 1*k), c2p(ty0), c2p(0.3 + 99*k), c2p(ty1)], radius=c2p(1.2*k), fill=DARK)
    paste_asset(im, "illu_olives.png", 0.3 + 1.5*k, ty0 + 0.1*k, 0.3 + 17*k, ty1 - 0.1*k)
    ymid = (ty0 + ty1) / 2
    icon_phone(d, c2p(0.3 + 19.5*k) , c2p(ymid), c2p(2.6*k), BLANC)
    d.text((c2p(0.3 + 21.5*k), c2p(ymid)), "07 44 85 84 80", font=F("bold", 2.5*k), fill=BLANC, anchor="lm")
    d.line([c2p(0.3 + 45.5*k), c2p(ty0 + 1.0*k), c2p(0.3 + 45.5*k), c2p(ty1 - 1.0*k)], fill=BLANC, width=max(2, c2p(0.1*k)))
    icon_globe(d, c2p(0.3 + 49*k), c2p(ymid), c2p(2.2*k), ORANGE)
    d.text((c2p(0.3 + 50.5*k), c2p(ymid)), "greendeals.fr", font=F("bold", 2.4*k), fill=ORANGE, anchor="lm")
    d.text((c2p(0.3 + 85.5*k), c2p(ymid)), "Contactez-moi sur WhatsApp", font=F("bold", 1.55*k), fill=BLANC, anchor="mm")
    # cadre general
    frame(d, W, H, 0.5, 0.28, DARK)
    im.save(out, dpi=(DPI, DPI))
    return im

def porte_gauche(out):
    im = Image.new("RGB", (c2p(65 + 2*BLEED), c2p(40 + 2*BLEED)), BLANC)
    d = ImageDraw.Draw(im)
    # illustrations d'abord
    paste_asset(im, "pg_bas_gauche.png", 0.3 + 1.0, 28.0, 0.3 + 13.0, 37.7)
    paste_asset(im, "pg_bas_droite.png", 0.3 + 51.5, 28.0, 0.3 + 63.7, 37.7)
    # feuille logo
    size = c2p(2.4)
    S = 4
    tile = Image.new("RGBA", (size*S, size*S), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.polygon(leaf_poly(size*S/2, size*S/2, 0.9*size*S, 0.34*size*S, 0), fill=PILL + (255,))
    tile = tile.resize((size, size), Image.LANCZOS)
    im.paste(tile, (c2p(32.8) - size//2, c2p(6.0) - size//2), tile)
    d.text((c2p(32.5), c2p(12.8)), "GreenDeals", font=F("bold", 4.8), fill=TITRE, anchor="mm")
    d.rounded_rectangle([c2p(1.5), c2p(16.6), c2p(63.5), c2p(20.3)], radius=c2p(1.85), fill=PILL)
    d.text((c2p(32.5), c2p(18.45)), "Végétaux à prix négociés", font=F("bold", 2.4), fill=BLANC, anchor="mm")
    d.text((c2p(32.5), c2p(23.4)), "Création & entretien de jardins", font=F("bold", 2.6), fill=TITRE, anchor="mm")
    d.line([c2p(21), c2p(26.2), c2p(30.4), c2p(26.2)], fill=PILL, width=c2p(0.18))
    d.line([c2p(34.6), c2p(26.2), c2p(44), c2p(26.2)], fill=PILL, width=c2p(0.18))
    size = c2p(1.7)
    tile = Image.new("RGBA", (size*S, size*S), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.polygon(leaf_poly(size*S/2, size*S/2, 0.9*size*S, 0.34*size*S, 90), fill=PILL + (255,))
    tile = tile.resize((size, size), Image.LANCZOS)
    im.paste(tile, (c2p(32.5) - size//2, c2p(26.2) - size//2), tile)
    # encadre telephone
    d.rounded_rectangle([c2p(9.5), c2p(28.2), c2p(37.5), c2p(32.2)], radius=c2p(2.0), fill=PILL)
    icon_phone(d, c2p(12.2), c2p(30.2), c2p(1.9), BLANC)
    d.text((c2p(13.8), c2p(30.2)), "07 44 85 84 80", font=F("bold", 2.3), fill=BLANC, anchor="lm")
    icon_globe(d, c2p(41.5), c2p(30.2), c2p(2.0), ORANGE)
    d.text((c2p(43.2), c2p(30.2)), "greendeals.fr", font=F("bold", 2.3), fill=ORANGE, anchor="lm")
    im.save(out, dpi=(DPI, DPI))
    return im

def porte_droite(out):
    im = Image.new("RGB", (c2p(30 + 2*BLEED), c2p(40 + 2*BLEED)), BLANC)
    d = ImageDraw.Draw(im)
    # feuilles en bas
    paste_asset(im, "pd_feuilles.png", 0.3 + 1.2, 30.3, 0.3 + 28.8, 38.8)
    # bordure verte arrondie
    frame(d, im.size[0], im.size[1], 0.6, 0.25, DARK, radius_cm=1.0)
    # angles photo (brackets) autour du QR
    for (bx, by, sx, sy) in [(3.5, 3.1, 1, 1), (26.5, 3.1, -1, 1), (3.5, 26.1, 1, -1), (26.5, 26.1, -1, -1)]:
        x0, y0 = 0.3 + bx, 0.3 + by
        L = 2.4
        d.line([c2p(x0), c2p(y0), c2p(x0 + sx*L), c2p(y0)], fill=BRACKET, width=c2p(0.22))
        d.line([c2p(x0), c2p(y0), c2p(x0), c2p(y0 + sy*L)], fill=BRACKET, width=c2p(0.22))
    # QR
    draw_qr(im, 15.0 + 0.3, 14.6 + 0.3, 16.5)
    # bandeau
    d.rounded_rectangle([c2p(0.3 + 2.0), c2p(26.5), c2p(0.3 + 28.0), c2p(30.2)], radius=c2p(0.9), fill=DARK)
    d.text((c2p(15.3), c2p(27.55)), "Contactez-moi", font=F("bold", 1.7), fill=BLANC, anchor="mm")
    d.text((c2p(15.3), c2p(29.30)), "sur WhatsApp", font=F("bold", 1.3), fill=BLANC, anchor="mm")
    im.save(out, dpi=(DPI, DPI))
    return im

def make_pdfs(ims, names):
    from reportlab.pdfgen import canvas as rl
    os.makedirs(f"{BASE}/maquettes_pdf", exist_ok=True)
    for im, name in zip(ims, names):
        w_pt = im.width / DPI * 72
        h_pt = im.height / DPI * 72
        tmp = f"/tmp/{name}.jpg"
        im.convert("RGB").save(tmp, quality=95, dpi=(DPI, DPI))
        c = rl.Canvas(f"{BASE}/maquettes_pdf/{name}", pagesize=(w_pt, h_pt))
        c.drawImage(tmp, 0, 0, w_pt, h_pt)
        c.showPage()
        c.save()
        print("PDF:", name)

if __name__ == "__main__":
    prep_assets()
    os.makedirs(f"{BASE}/apercus", exist_ok=True)
    os.makedirs(f"{BASE}/maquettes_finales", exist_ok=True)
    ims = []
    ims.append(flanc(100, 43, f"{BASE}/maquettes_finales/1_flanc_gauche_100x43cm.png"))
    ims.append(flanc(88, 45, f"{BASE}/maquettes_finales/2_flanc_droit_88x45cm.png", y_design_cm=3.3))
    ims.append(porte_gauche(f"{BASE}/maquettes_finales/3_porte_arriere_gauche_65x40cm.png"))
    ims.append(porte_droite(f"{BASE}/maquettes_finales/4_porte_arriere_droite_30x40cm.png"))
    names = ["1_flanc_gauche_100x43cm.pdf", "2_flanc_droit_88x45cm.pdf",
             "3_porte_arriere_gauche_65x40cm.pdf", "4_porte_arriere_droite_30x40cm.pdf"]
    make_pdfs(ims, names)
    for im, name in zip(ims, names):
        p = im.copy(); p.thumbnail((1500, 1500), Image.LANCZOS)
        p.save(f"{BASE}/apercus/final_{name.replace('.pdf', '.png')}", dpi=(96, 96))
    QR_FILES = {"1_flanc_gauche_100x43cm.pdf", "2_flanc_droit_88x45cm.pdf", "4_porte_arriere_droite_30x40cm.pdf"}
    import numpy as np, cv2
    allok = True
    for im, name in zip(ims, names):
        data = None
        if name in QR_FILES:
            for scale in (1.0, 0.25, 0.12):
                if scale < 1.0:
                    t = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
                else:
                    t = im
                arr = cv2.cvtColor(np.array(t), cv2.COLOR_RGB2BGR)
                data, _, _ = cv2.QRCodeDetector().detectAndDecode(arr)
                if data:
                    break
        ok = (data == QR_URL) if name in QR_FILES else (data in (None, ""))
        allok = allok and ok
        print(f"QR {name}: {data!r} [{'OK' if ok else 'ECHEC'}]")
    print("TOUS LES QR OK" if allok else "ATTENTION: QR NON LU")
