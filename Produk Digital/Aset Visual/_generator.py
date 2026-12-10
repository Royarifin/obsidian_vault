#!/usr/bin/env python3
# Visual assets v2 - modern scroll-stopping style
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, shutil

SRC = "/tmp/vf"
FD = "/home/ubuntu/.hermes/cache/scratch/fonts"
os.makedirs(FD, exist_ok=True)
for fn in os.listdir(SRC):
    dst = fn.replace("%5Bwght%5D", "")
    shutil.copy(os.path.join(SRC, fn), os.path.join(FD, dst))

OUT = "/home/ubuntu/vault/Produk Digital/Aset Visual"
os.makedirs(OUT, exist_ok=True)

W, H = 1080, 1920
ANTON = f"{FD}/Anton-Regular.ttf"
POP_XB = f"{FD}/Poppins-ExtraBold.ttf"
POP_B = f"{FD}/Poppins-Bold.ttf"
POP_SB = f"{FD}/Poppins-SemiBold.ttf"
POP_R = f"{FD}/Poppins-Regular.ttf"

NAVY = (13, 20, 40)
NAVY2 = (26, 40, 78)
BLUE = (47, 107, 255)
YELLOW = (255, 212, 59)
RED = (255, 77, 79)
GREEN = (34, 197, 94)
WHITE = (255, 255, 255)
INK = (16, 24, 40)
CREAM = (247, 245, 240)

def font(p, s):
    return ImageFont.truetype(p, s)

def vgrad(top, bottom):
    img = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        c = tuple(int(top[i] + (bottom[i]-top[i])*t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img

def dots(img, color, spacing=58, r=4, alpha=40):
    ov = Image.new("RGBA", (W, H), (0,0,0,0))
    d = ImageDraw.Draw(ov)
    for y in range(0, H, spacing):
        for x in range(0, W, spacing):
            d.ellipse([x-r, y-r, x+r, y+r], fill=color+(alpha,))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def tag(d, x, y, text, bg, fg, fs=40):
    f = font(POP_B, fs)
    w = d.textlength(text, font=f)
    pad = 26
    d.rounded_rectangle([x, y, x+w+pad*2, y+fs+28], radius=(fs+28)//2, fill=bg)
    d.text((x+pad, y+12), text, font=f, fill=fg)
    return w + pad*2

def hlines(d, lines, y, f, lh, hl_fill, hl_fg, fg, maxw=960):
    """lines: list of (text, highlighted?)"""
    for text, hl in lines:
        w = d.textlength(text, font=f)
        x = (W - w) / 2
        if hl:
            padx, pady = 26, 10
            d.rounded_rectangle([x-padx, y-pady, x+w+padx, y+ (f.size*1.28) + pady],
                                radius=18, fill=hl_fill)
            d.text((x, y), text, font=f, fill=hl_fg)
        else:
            d.text((x, y), text, font=f, fill=fg)
        y += lh
    return y

# ---------------- Slide 1: Cover hook (dark) ----------------
def cover():
    img = vgrad(NAVY, (8, 12, 26))
    img = dots(img, BLUE, alpha=28)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=YELLOW)
    tag(d, 60, 120, "CV TIPS", YELLOW, INK)
    f = font(ANTON, 150)
    y = 520
    y = hlines(d, [
        ("3 KESALAHAN", False),
        ("CV", False),
        ("YANG BIKIN KAMU", False),
        ("NGGAK DIPANGGIL", True),
    ], y, f, 168, RED, WHITE, WHITE)
    fs = font(POP_SB, 52)
    s = "swipe - nomor 1 paling sering"
    d.text(((W - d.textlength(s, font=fs))/2, y+40), s, font=fs, fill=(170, 180, 200))
    # bottom bar
    d.rounded_rectangle([60, H-190, W-60, H-90], radius=50, fill=BLUE)
    a = font(POP_B, 46)
    t = "Follow buat tips CV tiap hari"
    d.text(((W - d.textlength(t, font=a))/2, H-158), t, font=a, fill=WHITE)
    return img

# ---------------- Before / After ----------------
def cv_card(d, x, y, w, h, kind):
    d.rounded_rectangle([x, y, x+w, y+h], radius=22, fill=WHITE,
                        outline=(228, 230, 236), width=3)
    pad = 34
    cx, cy = x+pad, y+pad
    cw = w-2*pad
    if kind == "before":
        d.ellipse([cx, cy, cx+110, cy+110], fill=(205, 209, 216))
        d.rectangle([cx+138, cy+20, cx+cw, cy+50], fill=(170, 175, 182))
        d.rectangle([cx+138, cy+68, cx+cw-100, cy+88], fill=(205, 209, 216))
        y2 = cy+150
        colw = (cw-28)//2
        nrows = (h - (y2-y) - 210)//32
        for c in range(2):
            xx = cx + c*(colw+28)
            for i in range(nrows):
                ww = colw if (i % 4) else colw*0.6
                d.rectangle([xx, y2+i*32, xx+ww, y2+i*32+14], fill=(197, 201, 208))
        yt = y2 + nrows*32 + 20
        while yt + 40 < y + h - pad:
            d.rectangle([cx, yt, cx+cw, yt+34], outline=(180, 184, 191), width=2)
            yt += 44
    else:
        d.rectangle([cx, cy+6, cx+cw*0.5, cy+46], fill=BLUE)
        d.rectangle([cx, cy+74, cx+cw*0.38, cy+92], fill=(150, 156, 165))
        y2 = cy+146
        for s in range(4):
            d.rectangle([cx, y2, cx+cw*0.34, y2+24], fill=YELLOW)
            y2 += 50
            for i in range(4):
                d.ellipse([cx+4, y2+5, cx+17, y2+18], fill=(160, 166, 175))
                ww = cw-40 if (i % 2) else cw*0.7
                d.rectangle([cx+30, y2+5, cx+30+ww, y2+19], fill=(206, 210, 216))
                y2 += 33
            y2 += 24

def badge(d, cx, cy, r, color, kind):
    d.ellipse([cx-r-6, cy-r-6, cx+r+6, cy+r+6], fill=WHITE)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color)
    lw = 11
    if kind == "x":
        d.line([cx-r*0.45, cy-r*0.45, cx+r*0.45, cy+r*0.45], fill=WHITE, width=lw)
        d.line([cx-r*0.45, cy+r*0.45, cx+r*0.45, cy-r*0.45], fill=WHITE, width=lw)
    else:
        d.line([cx-r*0.5, cy, cx-r*0.1, cy+r*0.42], fill=WHITE, width=lw)
        d.line([cx-r*0.1, cy+r*0.42, cx+r*0.55, cy-r*0.42], fill=WHITE, width=lw)

def before_after():
    img = vgrad((250, 250, 252), (232, 238, 250))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=BLUE)
    tag(d, 60, 110, "SEBELUM vs SESUDAH", INK, WHITE)
    f = font(ANTON, 96)
    t = "BEDA FORMAT, BEDA NASIB"
    d.text(((W - d.textlength(t, font=f))/2, 210), t, font=f, fill=INK)
    cw, ch = 452, 1180
    gap = 44
    x1 = (W - (cw*2+gap))/2
    y1 = 400
    d.rounded_rectangle([x1-24, y1-24, x1+cw*2+gap+24, y1+ch+24], radius=28, fill=(255,255,255))
    cv_card(d, x1, y1, cw, ch, "before")
    cv_card(d, x1+cw+gap, y1, cw, ch, "after")
    fl = font(POP_B, 40)
    def lbl(x, text, color):
        w = d.textlength(text, font=fl)
        d.rounded_rectangle([x, y1-70, x+cw, y1-6], radius=14, fill=color)
        d.text((x + (cw-w)/2, y1-62), text, font=fl, fill=WHITE)
    lbl(x1, "SEBELUM", RED)
    lbl(x1+cw+gap, "ATS FRIENDLY", GREEN)
    badge(d, x1+cw-48, y1+ch-48, 46, RED, "x")
    badge(d, x1+cw+gap+cw-48, y1+ch-48, 46, GREEN, "v")
    fb = font(POP_B, 50)
    cap = "Masih pakai tabel & 2 kolom?"
    d.text(((W - d.textlength(cap, font=fb))/2, y1+ch+70), cap, font=fb, fill=INK)
    fc = font(POP_B, 52)
    br = "link di bio"
    w = d.textlength(br, font=fc)
    d.rounded_rectangle([(W-w)/2-40, H-180, (W+w)/2+40, H-80], radius=50, fill=BLUE)
    d.text(((W-w)/2, H-152), br, font=fc, fill=WHITE)
    return img

# ---------------- Listicle slide ----------------
def listicle(num, text, sub=None, bg=CREAM, num_color=RED):
    img = Image.new("RGB", (W, H), bg)
    img = dots(img, (200, 205, 215), spacing=64, r=3, alpha=60)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=num_color)
    # big number circle
    d.ellipse([W/2-140, 540, W/2+140, 820], fill=num_color)
    fn = font(ANTON, 190)
    w = d.textlength(num, font=fn)
    d.text(((W-w)/2, 600), num, font=fn, fill=WHITE)
    f = font(POP_XB, 88)
    y = 940
    import textwrap
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        t = (cur+" "+wd).strip()
        if d.textlength(t, font=f) <= 920:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    for ln in lines:
        w = d.textlength(ln, font=f)
        d.text(((W-w)/2, y), ln, font=f, fill=INK)
        y += 108
    if sub:
        fs = font(POP_R, 54)
        y += 30
        sw = d.textlength(sub, font=fs)
        d.text(((W-sw)/2, y), sub, font=fs, fill=(110, 116, 128))
    fb = font(POP_B, 46)
    br = "link di bio"
    d.text(((W-d.textlength(br, font=fb))/2, H-130), br, font=fb, fill=num_color)
    return img

# ---------------- ATS robot (dark) ----------------
def ats():
    img = vgrad((16, 24, 48), (8, 12, 26))
    img = dots(img, YELLOW, alpha=30)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=YELLOW)
    tag(d, 60, 120, "FUN FACT", YELLOW, INK)
    f = font(ANTON, 132)
    y = 620
    y = hlines(d, [
        ("ATS = ROBOT.", False),
        ("DIA BACA TEKS,", False),
        ("BUKAN DESAIN.", True),
    ], y, f, 152, YELLOW, INK, WHITE)
    fs = font(POP_SB, 52)
    s = "Foto & 2 kolom = dibaca acak"
    d.text(((W - d.textlength(s, font=fs))/2, y+40), s, font=fs, fill=(175, 185, 205))
    fb = font(POP_B, 46)
    br = "link di bio"
    d.text(((W-d.textlength(br, font=fb))/2, H-130), br, font=fb, fill=YELLOW)
    return img

# ---------------- CTA / soft sell ----------------
def cta():
    img = vgrad(BLUE, (20, 60, 170))
    img = dots(img, WHITE, alpha=24)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=YELLOW)
    tag(d, 60, 120, "TEMPLATE SIAP PAKAI", YELLOW, INK)
    f = font(ANTON, 128)
    y = 560
    y = hlines(d, [
        ("CV ATS", True),
        ("TINGGAL ISI", False),
        ("DATA.", False),
    ], y, f, 150, YELLOW, INK, WHITE)
    fs = font(POP_SB, 50)
    for i, s in enumerate(["ATS friendly", "Word bisa diedit", "+ surat lamaran"]):
        yy = y + 50 + i*70
        d.ellipse([140, yy+14, 164, yy+38], fill=GREEN)
        d.line([148, yy+26, 155, yy+34], fill=WHITE, width=6)
        d.line([155, yy+34, 166, yy+18], fill=WHITE, width=6)
        d.text((190, yy), s, font=fs, fill=WHITE)
    fd = font(POP_B, 54)
    br = "CHECKOUT - link di bio"
    w = d.textlength(br, font=fd)
    d.rounded_rectangle([(W-w)/2-46, H-200, (W+w)/2+46, H-84], radius=58, fill=YELLOW)
    d.text(((W-w)/2, H-168), br, font=fd, fill=INK)
    return img

cover().save(f"{OUT}/01 - Cover 3 Kesalahan.png")
before_after().save(f"{OUT}/02 - Before After.png")
listicle("1", "PAKAI TABEL & 2 KOLOM", "ATS bingung baca urutannya").save(f"{OUT}/03 - Listicle 1 Tabel.png")
listicle("2", "NGGAK ADA ANGKA PENCAPAIAN", "Hasil tanpa angka = lemah").save(f"{OUT}/04 - Listicle 2 Angka.png")
listicle("3", "NGGAK ADA KEYWORD LOWONGAN", "HRD cari kata kunci spesifik").save(f"{OUT}/05 - Listicle 3 Keyword.png")
ats().save(f"{OUT}/06 - ATS Robot.png")
cta().save(f"{OUT}/07 - CTA Soft Sell.png")

# hapus versi lama yang polos
for old in ["01 - Before After CV.png","02 - Hook 3 Kesalahan.png","03 - Hook ATS Robot.png",
            "04 - Hook Ditolak vs Dipanggil.png","05 - Hook Fresh Graduate.png"]:
    p = os.path.join(OUT, old)
    if os.path.exists(p):
        os.remove(p)

print("DONE")
for fn in sorted(os.listdir(OUT)):
    print(fn, os.path.getsize(os.path.join(OUT, fn))//1024, "KB")
