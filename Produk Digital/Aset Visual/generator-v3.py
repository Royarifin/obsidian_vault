#!/usr/bin/env python3
# Visual assets v3 - dense/layered composition
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math, random

FD = "/home/ubuntu/.hermes/cache/scratch/fonts"
OUT = "/home/ubuntu/vault/Produk Digital/Aset Visual"
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
ANTON = f"{FD}/Anton-Regular.ttf"
POP_XB = f"{FD}/Poppins-ExtraBold.ttf"
POP_B = f"{FD}/Poppins-Bold.ttf"
POP_SB = f"{FD}/Poppins-SemiBold.ttf"
POP_R = f"{FD}/Poppins-Regular.ttf"

NAVY=(12,18,38); NAVY2=(30,46,92); BLUE=(47,107,255); BLUE_L=(120,165,255)
YELLOW=(255,208,49); RED=(255,77,79); GREEN=(34,197,94); WHITE=(255,255,255)
INK=(14,20,38); CREAM=(248,246,242); MUTED=(158,168,190)

def font(p,s): return ImageFont.truetype(p,s)

def vgrad(top,bottom):
    img=Image.new("RGB",(W,H),top); d=ImageDraw.Draw(img)
    for y in range(H):
        t=y/H; c=tuple(int(top[i]+(bottom[i]-top[i])*t) for i in range(3))
        d.line([(0,y),(W,y)],fill=c)
    return img

def glow(img,center,r,color,alpha=120):
    cx,cy=center
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=color+(alpha,))
    ov=ov.filter(ImageFilter.GaussianBlur(r*0.35))
    return Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")

def dots(img,color,spacing=56,r=4,alpha=45,region=None):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    x0,y0,x1,y1 = region or (0,0,W,H)
    for y in range(y0,y1,spacing):
        for x in range(x0,x1,spacing):
            d.ellipse([x-r,y-r,x+r,y+r],fill=color+(alpha,))
    return Image.alpha_composite(img.convert("RGBA"),ov).convert("RGB")

def ring(d,cx,cy,r,w,color): d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=color,width=w)
def dot(d,cx,cy,r,color): d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=color)

def squiggle(d,x,y,w,amp,color,th=8,segs=40):
    pts=[]
    for i in range(segs+1):
        px=x+w*i/segs; py=y+amp*math.sin(i/segs*math.pi*3)
        pts.append((px,py))
    d.line(pts,fill=color,width=th,joint="curve")

def confetti(d,seed,color,region,count=14,size=14):
    rnd=random.Random(seed); x0,y0,x1,y1=region
    for _ in range(count):
        x=rnd.randint(x0,x1); y=rnd.randint(y0,y1)
        k=rnd.choice(["c","r","t"])
        if k=="c": dot(d,x,y,rnd.randint(size//2,size),color)
        elif k=="r": d.rectangle([x,y,x+size,y+size],fill=color)
        else: d.polygon([(x,y+size),(x+size/2,y),(x+size,y+size)],fill=color)

def circle_badge(d,cx,cy,r,color,kind):
    dot(d,cx,cy,r,color)
    lw=max(6,r//4)
    if kind=="x":
        d.line([cx-r*0.45,cy-r*0.45,cx+r*0.45,cy+r*0.45],fill=WHITE,width=lw)
        d.line([cx-r*0.45,cy+r*0.45,cx+r*0.45,cy-r*0.45],fill=WHITE,width=lw)
    elif kind=="v":
        d.line([cx-r*0.5,cy,cx-r*0.1,cy+r*0.42],fill=WHITE,width=lw)
        d.line([cx-r*0.1,cy+r*0.42,cx+r*0.55,cy-r*0.42],fill=WHITE,width=lw)
    elif kind=="star":
        pts=[]
        for i in range(10):
            rr=r*0.62 if i%2 else r*0.95; a=-math.pi/2+i*math.pi/5
            pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
        d.polygon(pts,fill=WHITE)

def tag(d,x,y,text,bg,fg,fs=38):
    f=font(POP_B,fs); w=d.textlength(text,font=f); pad=28
    d.rounded_rectangle([x,y,x+w+pad*2,y+fs+30],radius=(fs+30)//2,fill=bg)
    d.text((x+pad,y+13),text,font=f,fill=fg); return w+pad*2

def hl_lines(d,lines,y,f,lh,hl_fill,hl_fg,fg,maxw=940):
    for text,hl in lines:
        w=d.textlength(text,font=f); x=(W-w)/2
        if hl:
            px,py=28,8
            d.rounded_rectangle([x-px,y-py,x+w+px,y+f.size*1.14+py],radius=20,fill=hl_fill)
            d.text((x,y),text,font=f,fill=hl_fg)
        else:
            d.text((x,y),text,font=f,fill=fg)
        y+=lh
    return y

def mini_cv(d,x,y,w,h,clean=True):
    d.rounded_rectangle([x,y,x+w,y+h],radius=26,fill=WHITE,outline=(230,232,238),width=3)
    p=40; cx,cy=x+p,y+p; cw=w-2*p
    if clean:
        d.rectangle([cx,cy+6,cx+cw*0.5,cy+46],fill=BLUE)
        d.rectangle([cx,cy+72,cx+cw*0.36,cy+90],fill=(150,156,165))
        y2=cy+140
        for s in range(4):
            d.rectangle([cx,y2,cx+cw*0.32,y2+22],fill=YELLOW); y2+=48
            for i in range(4):
                dot(d,cx+6,y2+11,6,(168,174,184))
                ww=cw-40 if i%2 else cw*0.66
                d.rectangle([cx+28,y2+4,cx+28+ww,y2+18],fill=(206,210,216)); y2+=32
            y2+=22
    else:
        d.ellipse([cx,cy,cx+100,cy+100],fill=(205,209,216))
        y2=cy+140; colw=(cw-26)//2
        for c in range(2):
            xx=cx+c*(colw+26)
            for i in range(14):
                ww=colw if i%4 else colw*0.6
                d.rectangle([xx,y2+i*30,xx+ww,y2+i*30+13],fill=(197,201,208))

# ---------- 1. COVER ----------
def cover():
    img=vgrad(NAVY,NAVY2)
    img=glow(img,(300,700),700,BLUE,150)
    img=glow(img,(950,1500),600,(20,30,60),160)
    img=dots(img,BLUE_L,56,4,40,(60,1500,1020,1860))
    d=ImageDraw.Draw(img)
    # decor
    ring(d,980,330,150,16,BLUE_L); ring(d,980,330,110,6,YELLOW)
    dot(d,120,300,16,YELLOW); dot(d,180,240,9,RED); dot(d,90,380,9,GREEN)
    squiggle(d,700,300,300,26,YELLOW,8)
    confetti(d,7,YELLOW,(60,1850,1020,1900),10,14)
    d.rectangle([0,0,W,16],fill=YELLOW)
    tag(d,60,96,"CV TIPS",YELLOW,INK)
    # phone mockup bottom-right behind text
    mini_cv(d,600,1230,420,600,clean=True)
    f=font(ANTON,140)
    y=410
    y=hl_lines(d,[("3 KESALAHAN",False),("CV",False),("YANG BIKIN KAMU",False),("NGGAK DIPANGGIL",True)],
               y,f,180,RED,WHITE,WHITE)
    fs=font(POP_SB,52); s="swipe >> nomor 1 paling sering"
    d.text(((W-d.textlength(s,font=fs))/2,y+8),s,font=fs,fill=MUTED)
    d.rounded_rectangle([60,H-190,W-60,H-92],radius=50,fill=BLUE)
    a=font(POP_B,46); t="Follow buat tips CV tiap hari"
    d.text(((W-d.textlength(t,font=a))/2,H-158),t,font=a,fill=WHITE)
    return img

# ---------- 2. BEFORE/AFTER ----------
def before_after():
    img=vgrad((250,250,253),(226,233,248))
    img=glow(img,(250,500),520,RED,60); img=glow(img,(830,1400),520,GREEN,60)
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,16],fill=BLUE)
    ring(d,980,150,90,10,BLUE_L); dot(d,80,180,14,YELLOW)
    confetti(d,3,(120,150,220),(60,1780,1020,1830),10,12)
    tag(d,60,96,"SEBELUM vs SESUDAH",INK,WHITE)
    f=font(ANTON,94); t="BEDA FORMAT, BEDA NASIB"
    d.text(((W-d.textlength(t,font=f))/2,240),t,font=f,fill=INK)
    cw,ch=452,1120; gap=44; x1=(W-(cw*2+gap))/2; y1=430
    d.rounded_rectangle([x1-22,y1-22,x1+cw*2+gap+22,y1+ch+22],radius=30,fill=WHITE)
    mini_cv(d,x1,y1,cw,ch,clean=False); mini_cv(d,x1+cw+gap,y1,cw,ch,clean=True)
    fl=font(POP_B,40)
    def lbl(x,text,color):
        w=d.textlength(text,font=fl)
        d.rounded_rectangle([x,y1-72,x+cw,y1-6],radius=14,fill=color)
        d.text((x+(cw-w)/2,y1-64),text,font=fl,fill=WHITE)
    lbl(x1,"SEBELUM",RED); lbl(x1+cw+gap,"ATS FRIENDLY",GREEN)
    circle_badge(d,x1+cw-50,y1+ch-50,46,RED,"x")
    circle_badge(d,x1+cw+gap+cw-50,y1+ch-50,46,GREEN,"v")
    # VS badge center
    circle_badge(d,W/2,y1+ch/2,58,INK,"star")
    fb=font(POP_B,50); cap="Masih pakai tabel & 2 kolom?"
    d.text(((W-d.textlength(cap,font=fb))/2,y1+ch+66),cap,font=fb,fill=INK)
    fc=font(POP_B,52); br="link di bio"; w=d.textlength(br,font=fc)
    d.rounded_rectangle([(W-w)/2-42,H-176,(W+w)/2+42,H-78],radius=52,fill=BLUE)
    d.text(((W-w)/2,H-150),br,font=fc,fill=WHITE)
    return img

# ---------- 3. LISTICLE ----------
def listicle(num,text,sub,bg=CREAM,acc=RED):
    img=Image.new("RGB",(W,H),bg)
    img=glow(img,(880,300),480,acc,55)
    img=dots(img,(205,210,220),60,3,70,(40,1500,1040,1800))
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,16],fill=acc)
    ring(d,120,180,80,10,acc)
    confetti(d,hash(num)%100,acc,(60,1820,1020,1870),8,12)
    # number badge
    dot(d,W/2,420,150,acc); ring(d,W/2,420,178,10,acc)
    fn=font(ANTON,190); w=d.textlength(num,font=fn)
    d.text(((W-w)/2,330),num,font=fn,fill=WHITE)
    # small icon chip row
    chip=font(POP_SB,34); ct=f"KESALAHAN {num} DARI 3"
    cw=d.textlength(ct,font=chip); 
    d.rounded_rectangle([(W-cw)/2-30,640,(W+cw)/2+30,640+58],radius=29,fill=INK)
    d.text(((W-cw)/2,652),ct,font=chip,fill=WHITE)
    # headline
    f=font(POP_XB,86); y=790
    words=text.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f)<=920: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    for ln in lines:
        w=d.textlength(ln,font=f); d.text(((W-w)/2,y),ln,font=f,fill=INK); y+=104
    # sub with bar
    fs=font(POP_R,52); y+=24
    d.rectangle([(W-6)/2-160,y+18,(W-6)/2-100,y+26],fill=acc)
    sw=d.textlength(sub,font=fs)
    d.text(((W-sw)/2,y+40),sub,font=fs,fill=(110,116,128))
    fb=font(POP_B,46); br="link di bio"
    d.text(((W-d.textlength(br,font=fb))/2,H-130),br,font=fb,fill=acc)
    return img

# ---------- 6. ATS ROBOT ----------
def ats():
    img=vgrad((16,24,48),(10,14,30))
    img=glow(img,(850,1200),650,YELLOW,120)
    img=dots(img,YELLOW,58,4,36,(60,1500,1020,1840))
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,16],fill=YELLOW)
    ring(d,150,150,95,12,YELLOW); dot(d,980,220,16,RED)
    squiggle(d,120,320,320,24,YELLOW,8)
    # little robot
    rx,ry,rw,rh=740,360,230,250
    d.rounded_rectangle([rx,ry,rx+rw,ry+rh],radius=40,fill=YELLOW)
    d.rectangle([rx+rw/2-10,ry-46,rx+rw/2+10,ry],fill=YELLOW)
    dot(d,rx+rw/2,ry-60,22,RED)
    dot(d,rx+58,ry+70,34,INK); dot(d,rx+rw-58,ry+70,34,INK)
    d.rounded_rectangle([rx+70,ry+150,rx+rw-70,ry+185],radius=17,fill=INK)
    tag(d,60,96,"FUN FACT",YELLOW,INK)
    f=font(ANTON,128); y=760
    y=hl_lines(d,[("ATS = ROBOT.",False),("DIA BACA TEKS,",False),("BUKAN DESAIN.",True)],
               y,f,148,YELLOW,INK,WHITE)
    fs=font(POP_SB,50); s="Foto & 2 kolom = dibaca acak"
    d.text(((W-d.textlength(s,font=fs))/2,y+34),s,font=fs,fill=(180,190,210))
    fb=font(POP_B,46); br="link di bio"
    d.text(((W-d.textlength(br,font=fb))/2,H-130),br,font=fb,fill=YELLOW)
    return img

# ---------- 7. CTA ----------
def cta():
    img=vgrad(BLUE,(18,54,160))
    img=glow(img,(300,500),520,BLUE_L,130)
    img=dots(img,WHITE,58,4,28,(60,1550,1020,1860))
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,16],fill=YELLOW)
    ring(d,960,240,120,14,YELLOW); dot(d,120,260,15,YELLOW)
    confetti(d,11,WHITE,(60,1560,1020,1620),12,12)
    tag(d,60,96,"TEMPLATE SIAP PAKAI",YELLOW,INK)
    # mini cv top
    mini_cv(d,W/2-190,300,380,470,clean=True)
    f=font(ANTON,120); y=850
    y=hl_lines(d,[("CV ATS",True),("TINGGAL ISI",False),("DATA.",False)],y,f,140,YELLOW,INK,WHITE)
    fs=font(POP_SB,50)
    for i,s in enumerate(["ATS friendly & rapi","File Word bisa diedit","Bonus surat lamaran"]):
        yy=y+30+i*72
        dot(d,152,yy+22,20,GREEN)
        d.line([140,yy+22,152,yy+34],fill=WHITE,width=6); d.line([152,yy+34,168,yy+12],fill=WHITE,width=6)
        d.text((196,yy),s,font=fs,fill=WHITE)
    fd=font(POP_B,54); br="CHECKOUT - link di bio"; w=d.textlength(br,font=fd)
    d.rounded_rectangle([(W-w)/2-46,H-198,(W+w)/2+46,H-82],radius=58,fill=YELLOW)
    d.text(((W-w)/2,H-166),br,font=fd,fill=INK)
    return img

cover().save(f"{OUT}/01 - Cover 3 Kesalahan.png")
before_after().save(f"{OUT}/02 - Before After.png")
listicle("1","PAKAI TABEL & 2 KOLOM","ATS bingung baca urutannya").save(f"{OUT}/03 - Listicle 1 Tabel.png")
listicle("2","NGGAK ADA ANGKA PENCAPAIAN","Hasil tanpa angka = lemah").save(f"{OUT}/04 - Listicle 2 Angka.png")
listicle("3","NGGAK ADA KEYWORD LOWONGAN","HRD cari kata kunci spesifik").save(f"{OUT}/05 - Listicle 3 Keyword.png")
ats().save(f"{OUT}/06 - ATS Robot.png")
cta().save(f"{OUT}/07 - CTA Soft Sell.png")
print("DONE")
for fn in sorted(os.listdir(OUT)):
    if fn.endswith(".png"): print(fn, os.path.getsize(os.path.join(OUT,fn))//1024,"KB")
