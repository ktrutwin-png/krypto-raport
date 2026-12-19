import sys; sys.path.insert(0,'/home/claude/krypto-raport/tools/napisy')
from realne import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
A='/home/claude/krypto-raport/tools/napisy/fonty/Anton-Regular.ttf'
IB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'; IR='/usr/share/fonts/opentype/inter/Inter-Regular.otf'
base=Image.open('scena_logo.jpg').convert('RGB').crop((0,240,864,1320)).resize((1080,1350),Image.LANCZOS)
W,H=base.size; mask=Image.open('maska.png').convert('L')
g=Image.new('L',(1,H)); [g.putpixel((0,y),int(max(0,170*(1-y/650)))) for y in range(H)]
dark=Image.composite(Image.new('RGB',(W,H),(8,7,18)),base,g.resize((W,H)))
tex=tekstura(base,(330,780,780,960),(W,H))
warm=kolor_sceny(base,(200,700,900,1000)); cool=kolor_sceny(base,(100,0,1000,400))
foot="Prices 19 Dec 10:00 CET · CoinMarketCap, Twelve Data · Not investment advice"
def footer(im):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(IM,22); tw=d.textlength(foot,font=f)
    return plaski(im,((W-tw)/2,H-50),foot,f,(240,230,210),cien=0.8)
# ---- C: OBA NARAZ (glebia + metal): metalowy tytul, wielka cena zlota za sztabkami
im=dark.convert('RGBA')
im=plaski(im,(72,64),"SAT 19 DEC · 10:00 CET",ImageFont.truetype(IB,28),(230,215,185),cien=0.7)
im=plaski(im,(68,100),"CRYPTO &",ImageFont.truetype(A,110),(255,250,242),glow=cool)
im=metal(im,(68,218),"GOLD REPORT",ImageFont.truetype(A,110),tex,glow=(255,160,50))
im=szklo(im,(72,368,520,452),swiatlo_kolor=warm,krawedz=(255,230,180))
d=ImageDraw.Draw(im)
d.text((96,384),"BTC $47,088",font=ImageFont.truetype(A,48),fill=(255,250,240)); d.text((372,394),"+5.7%",font=ImageFont.truetype(IB,30),fill=(80,230,130))
big=ImageFont.truetype(A,330); txt="$3,654"; tw=d.textlength(txt,font=big)
im=metal(im,((W-tw)/2,420),txt,big,tex,glow=(255,170,60))
im=plaski(im,(W-262,384),"−0.4% 24h",ImageFont.truetype(IB,32),(255,110,100),cien=0.8)
im=plaski(im,(W-262,424),"GOLD · XAU",ImageFont.truetype(IB,24),(235,225,205),cien=0.8)
im=za_przedmiotem(base,im,mask); im=footer(im)
ziarno(im).save('wariant_C_oba.jpg',quality=94)
# ---- slajd 2 w wariancie B (metal): TOP STORIES na rozmytym zdjeciu
bg=base.filter(ImageFilter.GaussianBlur(14)); bg=ImageEnhance.Brightness(bg).enhance(0.55)
im=bg.convert('RGBA')
im=plaski(im,(72,64),"TOP STORIES · 19 DEC",ImageFont.truetype(IB,28),(230,215,185),cien=0.7)
im=metal(im,(68,100),"WHAT MOVED TODAY",ImageFont.truetype(A,96),tex,glow=(255,160,50))
stories=[("MYTH vs FACT","One green day doesn't end the fear","BTC +5.7% to $47,088, yet Fear & Greed is still 8/100 (6 yesterday, 5 a week ago). On 7 days BTC is still −0.8%."),
("ALTCOINS","Ether led the bounce","ETH +10.3% to $1,576, ONDO +9.6%, SOL +9.2%. XRP +5.4% to $0.798."),
("GOLD & DOLLAR","Gold 2.0% below last Friday","Gold $3,654, flat in the weekend quote. EUR/USD 1.0667, right on its 52-week low.")]
y=330
for tag,head,body in stories:
    im=szklo(im,(72,y,1008,y+248),swiatlo_kolor=warm,krawedz=(255,230,180))
    d=ImageDraw.Draw(im)
    d.text((104,y+28),tag,font=ImageFont.truetype(IB,24),fill=(255,200,110))
    d.text((104,y+64),head,font=ImageFont.truetype(A,52),fill=(255,250,240))
    # wrap body
    f=ImageFont.truetype(IR,29); words=body.split(); lines=[];cur=""
    for w_ in words:
        t=(cur+" "+w_).strip()
        if d.textlength(t,font=f)>870: lines.append(cur); cur=w_
        else: cur=t
    lines.append(cur)
    for i,l in enumerate(lines): d.text((104,y+150+i*40),l,font=f,fill=(232,226,214))
    y+=275
im=footer(im)
ziarno(im).save('slajd2_metal.jpg',quality=94)
