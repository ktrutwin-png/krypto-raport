from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
import math
W,H=1080,1350; F="/usr/share/fonts/opentype/inter/"
BI=lambda s: ImageFont.truetype(F+"InterDisplay-BlackItalic.otf",s)
BD=lambda s: ImageFont.truetype(F+"InterDisplay-Bold.otf",s)
SB=lambda s: ImageFont.truetype(F+"Inter-SemiBold.otf",s)
RG=lambda s: ImageFont.truetype(F+"Inter-Regular.otf",s)
GOLD=(232,196,104); WHITE=(246,242,232); DARK=(8,8,12); GREY=(170,166,156)
IK="/tmp/kr/marka/Enso_ikona.png"
def tlo(curve=True):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(6+10*t),int(8+8*t),int(16+12*(1-t))))
    g=Image.new("RGB",(W,H)); gd=ImageDraw.Draw(g)
    for x in range(0,W,90): gd.line([(x,0),(x,H)],fill=(22,22,30))
    for y in range(0,H,90): gd.line([(0,y),(W,y)],fill=(22,22,30))
    im=ImageChops.lighter(im,g)
    if curve:
        c=Image.new("RGB",(W,H)); cd=ImageDraw.Draw(c); pts=[]
        for i in range(201):
            x=60+i*(W-120)/200; v=math.exp(4.2*i/200)-1; pts.append((x,H-200-v*4.0))
        cd.line(pts,fill=(120,96,40),width=10); c=c.filter(ImageFilter.GaussianBlur(14))
        cd2=ImageDraw.Draw(c); cd2.line(pts,fill=GOLD,width=4)
        im=ImageChops.lighter(im,c)
    return im
def fit(dr,t,fn,maxw,s):
    while dr.textlength(t,font=fn(s))>maxw and s>24: s-=2
    return s
def pasek(img,y,t,s):
    dr=ImageDraw.Draw(img); fs=fit(dr,t,BI,W-160,s); w=dr.textlength(t,font=BI(fs))
    dr.rounded_rectangle([W/2-w/2-30,y-fs*0.62,W/2+w/2+30,y+fs*0.62],12,fill=GOLD)
    dr.text((W/2,y),t,font=BI(fs),fill=DARK,anchor="mm")
def srodek(img,y,t,fn,s,col=WHITE):
    dr=ImageDraw.Draw(img); fs=fit(dr,t,fn,W-140,s); dr.text((W/2,y),t,font=fn(fs),fill=col,anchor="mm")
def znak(img,nr):
    ic=Image.open(IK).convert("RGB").resize((70,70),Image.LANCZOS)
    r=img.crop((48,1240,118,1310)); img.paste(ImageChops.lighter(r,ic),(48,1240))
    dr=ImageDraw.Draw(img); dr.text((132,1275),"E R L . G R E Y 8 3",font=SB(24),fill=(200,196,186),anchor="lm")
    dr.text((W-60,1275),nr,font=SB(26),fill=(200,196,186),anchor="rm")
def lista(img,y0,rows,lh=150):
    dr=ImageDraw.Draw(img)
    for i,(a,b) in enumerate(rows):
        y=y0+i*lh
        dr.text((90,y),a,font=BD(fit(dr,a,BD,W-180,46)),fill=GOLD,anchor="lm")
        dr.text((90,y+52),b,font=RG(fit(dr,b,RG,W-180,34)),fill=WHITE,anchor="lm")
# 1
im=tlo(); srodek(im,200,"IN MEMORY",SB,34,GREY); srodek(im,330,"THANK YOU,",BI,120); srodek(im,460,"WARREN",BI,150,GOLD)
pasek(im,620,"WARREN BUFFETT  1930 – 2026",52); srodek(im,720,"The Oracle of Omaha",SB,40,WHITE); znak(im,"1/4"); im.save("slide1.jpg",quality=93)
# 2
im=tlo(False); pasek(im,150,"A LIFE OF COMPOUNDING",60)
lista(im,300,[("1930","Born in Omaha, Nebraska"),("Age 11","Buys his first stock"),("1956","Starts the Buffett Partnership"),("1965","Takes control of Berkshire Hathaway"),("1965–2025","19.7% a year vs 10.5% for the S&P 500")],165)
d=ImageDraw.Draw(im); d.text((W/2,1160),"Source: Berkshire Hathaway annual report 2025",font=RG(24),fill=GREY,anchor="mm"); znak(im,"2/4"); im.save("slide2.jpg",quality=93)
# 3
im=tlo(False); pasek(im,150,"WHAT HE TAUGHT US",62)
lista(im,300,[("Rule No. 1","Never lose money"),("Patience","Think in decades, not days"),("Quality","Wonderful businesses at fair prices"),("Courage","Fearful when others are greedy"),("Humility","Same Omaha house since 1958")],165)
znak(im,"3/4"); im.save("slide3.jpg",quality=93)
# 4
im=tlo(); pasek(im,170,"HIS GIFT TO THE WORLD",60)
srodek(im,330,"Pledged almost all of his fortune",BD,50); srodek(im,400,"to charity",BD,50)
srodek(im,500,"Co-founded The Giving Pledge in 2010",SB,38,GREY)
srodek(im,680,"Thank you for teaching",BI,64); srodek(im,760,"millions to think long-term.",BI,64,GOLD)
srodek(im,880,"Rest in peace, Warren.",SB,44); znak(im,"4/4"); im.save("slide4.jpg",quality=93)
print("ok")
