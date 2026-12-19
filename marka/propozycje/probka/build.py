import sys; sys.path.insert(0,'/home/claude/krypto-raport/tools/napisy')
from realne import *
from PIL import Image, ImageDraw, ImageFont
A='/home/claude/krypto-raport/tools/napisy/fonty/Anton-Regular.ttf'
IB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; IM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
base=Image.open('scena_logo.jpg').convert('RGB').crop((0,240,864,1320)).resize((1080,1350),Image.LANCZOS)
W,H=base.size
mask=Image.open('maska.png').convert('L')
g=Image.new('L',(1,H)); [g.putpixel((0,y),int(max(0,170*(1-y/650)))) for y in range(H)]
dark=Image.composite(Image.new('RGB',(W,H),(8,7,18)),base,g.resize((W,H)))
gold_tex=tekstura(base,(330,780,780,960),(W,H))
warm=kolor_sceny(base,(200,700,900,1000)); cool=kolor_sceny(base,(100,0,1000,400))
def chips(im,y):
    for x,l,v,c,col in [(72,"GOLD · XAU","$3,654","−0.4%",(255,95,95)),(560,"BITCOIN · BTC","$47,088","+5.7%",(80,230,130))]:
        im=szklo(im,(x,y,x+448,y+150),swiatlo_kolor=warm,krawedz=(255,230,180))
        d=ImageDraw.Draw(im)
        d.text((x+26,y+18),l,font=ImageFont.truetype(IB,24),fill=(235,225,205))
        d.text((x+24,y+50),v,font=ImageFont.truetype(A,66),fill=(255,250,240))
        d.text((x+300,y+80),c,font=ImageFont.truetype(IB,30),fill=col)
    return im
foot="Prices 19 Dec 10:00 CET · CoinMarketCap, Twelve Data · Not investment advice"
def footer(im):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(IM,22); tw=d.textlength(foot,font=f)
    return plaski(im,((W-tw)/2,H-50),foot,f,(240,230,210),cien=0.8)
im=dark.convert('RGBA')
im=plaski(im,(72,64),"SAT 19 DEC · 10:00 CET",ImageFont.truetype(IB,28),(230,215,185),cien=0.7)
im=plaski(im,(70,100),"CRYPTO & GOLD REPORT",ImageFont.truetype(A,78),(255,248,235),glow=warm)
im=chips(im,210)
big=ImageFont.truetype(A,470); d=ImageDraw.Draw(im); tw=d.textlength("GOLD",font=big)
im=metal(im,((W-tw)/2,330),"GOLD",big,gold_tex,glow=(255,170,60))
im=za_przedmiotem(base,im,mask); im=footer(im)
ziarno(im).save('wariant_A_glebia.jpg',quality=94)
im=dark.convert('RGBA')
im=plaski(im,(72,70),"SAT 19 DEC · 10:00 CET",ImageFont.truetype(IB,28),(230,215,185),cien=0.7)
im=plaski(im,(68,108),"CRYPTO &",ImageFont.truetype(A,124),(255,250,242),glow=cool)
im=metal(im,(68,240),"GOLD REPORT",ImageFont.truetype(A,124),gold_tex,glow=(255,160,50))
im=chips(im,420); im=footer(im)
ziarno(im).save('wariant_B_metal.jpg',quality=94)
