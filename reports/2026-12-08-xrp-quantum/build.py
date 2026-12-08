# XRP quantum Reel 8.12.2026 - build on server (Claude)
import os, json, subprocess, asyncio, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import edge_tts
D = r'C:\Hexa\filmy\xrp_quantum'; os.chdir(D)
REPO = r'C:\Hexa\krypto-raport'
FD = r'C:\Hexa\fonts\inter\extras\otf' + '\\'
W, H = 1080, 1920
def run(a): subprocess.check_call(a)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f]))
IMG = ['photo-1782330298761-3e41cd894295','photo-1794135334937-f78cda8918af','photo-1579567761406-4684ee0c75b6','photo-1730578726760-bd351ae7070d','photo-1782330299299-1b79301fbb5f','photo-1653549893012-b8b4fbe97630','photo-1777672669506-d30766c1803c','photo-1643834004015-243c2f98e490']
for i, p in enumerate(IMG, 1):
    if not os.path.exists(f'img{i}.jpg'):
        urllib.request.urlretrieve(f'https://images.unsplash.com/{p}?ixlib=rb-4.1.0&q=85&fm=jpg&w=1400', f'img{i}.jpg')
LINES = ["Breaking. The XRP Ledger just switched to its third quantum-resistant signature system in only five days.",
"On Monday, the XRP Ledger Foundation moved all six validators on its AlphaNet test network to Falcon, a signature scheme built to withstand quantum computers.",
"The switch took about one hour and forty minutes, and payments never stopped.",
"Thursday, M L D S A forty-four. Saturday, U O V. Monday, Falcon. Three systems in five days.",
"Why it matters: a powerful enough quantum computer could break the cryptography that protects today's crypto wallets.",
"Falcon's public keys are fifty-two times smaller than U O V's, though its signatures are larger.",
"The live XRP Ledger is unchanged for now. Validators still have to approve any switch on mainnet. Ripple's C E O, Brad Garlinghouse, calls quantum defense a priority for twenty twenty-seven.",
"Follow erl dot grey eighty-three for the moves that matter."]
async def tts():
    for i, l in enumerate(LINES, 1):
        await edge_tts.Communicate(l, 'en-US-ChristopherNeural', rate='-6%', pitch='-8Hz').save(f'c{i}.mp3')
asyncio.run(tts())
for i in range(1, 9): run(['ffmpeg','-y','-v','error','-i',f'c{i}.mp3','-ar','44100','-ac','1',f'a{i}.wav'])
durs = [round(dur(f'a{i}.wav') + 0.9 + (0.8 if i == 8 else 0), 2) for i in range(1, 9)]
print('durs', durs, sum(durs))
def F(n, s): return ImageFont.truetype(FD + n, s)
CY=(56,225,255); AM=(255,181,71); WH=(255,255,255); MU=(200,207,218)
SUB=["Breaking: the XRP Ledger just switched to its 3rd quantum-resistant signature system in only 5 days.",
"On Monday, the XRP Ledger Foundation moved all 6 validators on its AlphaNet testnet to Falcon – built to withstand quantum computers.",
"The switch took about 1 h 40 min – and payments never stopped.",
"Thursday: ML-DSA-44. Saturday: UOV. Monday: Falcon. Three systems in five days.",
"A powerful enough quantum computer could break the cryptography that protects today’s crypto wallets.",
"Falcon’s public keys are 52× smaller than UOV’s – though its signatures are larger.",
"The live XRP Ledger is unchanged for now. Validators must approve any switch on mainnet. Ripple CEO Brad Garlinghouse calls quantum defense a 2027 priority.",
"Follow @erl.grey83 for the moves that matter."]
def bg(i):
    im=Image.open(f'img{i}.jpg').convert('RGB'); BW,BH=1240,2204
    s=max(BW/im.width,BH/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-BW)//2 if i not in (1,5) else im.width-BW-int(im.width*0.02)
    x=max(0,x); y0=(im.height-BH)//2
    im=im.crop((x,y0,x+BW,y0+BH)); im=ImageEnhance.Brightness(im).enhance(0.48)
    g=Image.new('L',(1,BH))
    for y in range(BH):
        t=y/BH; a=int(150*max(0,1-t/0.18)) if t<0.18 else int(210*max(0,(t-0.6)/0.4))
        g.putpixel((0,y),a)
    g=g.resize((BW,BH)); im=Image.composite(Image.new('RGB',(BW,BH),(4,6,10)),im,g); im.save(f'bg{i}.png')
def wrap(d,t,f,mw):
    L=[]; c=''
    for w in t.split():
        n=(c+' '+w).strip()
        if d.textlength(n,font=f)<=mw: c=n
        else: L.append(c); c=w
    L.append(c); return L
def glowtext(base,xy,t,f,col,glow=True):
    if glow:
        g=Image.new('RGBA',base.size,(0,0,0,0)); ImageDraw.Draw(g).text(xy,t,font=f,fill=col+(200,))
        base.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    ImageDraw.Draw(base).text(xy,t,font=f,fill=col+(255,))
def overlay(i,blocks):
    o=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(o)
    d.text((72,120),'ERL.GREY83',font=F('InterDisplay-ExtraBold.otf',36),fill=CY+(255,))
    d.line((72,180,W-230,180),fill=(255,255,255,60),width=2)
    y=blocks.pop(0)
    for b in blocks:
        k=b[0]
        if k=='tag':
            f=F('InterDisplay-Black.otf',34); tw=d.textlength(b[1],font=f)
            d.rounded_rectangle((72,y,72+tw+40,y+62),8,fill=b[2]+(255,)); d.text((92,y+12),b[1],font=f,fill=(8,10,14,255)); y+=100
        elif k=='h':
            f=F('InterDisplay-Black.otf',b[2])
            for ln in wrap(d,b[1],f,W-144):
                glowtext(o,(72,y),ln,f,b[3],glow=b[4] if len(b)>4 else False); y+=int(b[2]*1.02)
            y+=36
        elif k=='p':
            f=F('Inter-SemiBold.otf',b[2])
            for ln in wrap(d,b[1],f,W-160):
                d.text((72,y),ln,font=f,fill=b[3]+(255,)); y+=int(b[2]*1.3)
            y+=20
        elif k=='row':
            day,name,hi=b[1],b[2],b[3]
            d.rounded_rectangle((72,y,W-72,y+150),18,fill=(10,14,22,215),outline=(CY if hi else (60,68,82))+(255,),width=4 if hi else 2)
            d.text((112,y+28),day,font=F('Inter-Bold.otf',30),fill=(CY if hi else AM)+(255,))
            d.text((112,y+68),name,font=F('InterDisplay-Black.otf',58),fill=WH+(255,))
            if hi:
                cx,cy=W-150,y+75; d.ellipse((cx-40,cy-40,cx+40,cy+40),outline=CY+(255,),width=5)
                d.line((cx-18,cy,cx-4,cy+16,cx+20,cy-14),fill=CY+(255,),width=7,joint='curve')
            y+=176
    f=F('Inter-SemiBold.otf',38); L=wrap(d,SUB[i-1],f,W-200); lh=52; top=1560-len(L)*lh
    d.rounded_rectangle((60,top-26,W-60,top+len(L)*lh+18),20,fill=(0,0,0,165))
    for n,ln in enumerate(L): d.text((W//2,top+n*lh),ln,font=f,fill=WH+(255,),anchor='ma')
    o.save(f'ov{i}.png')
S={1:[430,('tag','BREAKING',(255,77,77)),('h','XRP LEDGER',150,CY,True),('h','3rd quantum-resistant signature in just 5 days',76,WH)],
2:[430,('tag','ALPHANET TESTNET',AM),('h','6 / 6',190,CY,True),('h','validators switched to FALCON',80,WH)],
3:[480,('h','1h 40m',190,CY,True),('h','zero payment interruptions',80,WH)],
4:[330,('tag','3 SYSTEMS · 5 DAYS',AM),('row','THURSDAY','ML-DSA-44',False),('row','SATURDAY','UOV',False),('row','MONDAY','FALCON',True)],
5:[430,('tag','WHY IT MATTERS',AM),('h','Quantum computers could crack today’s wallet keys',96,WH),('p','XRPL is preparing before that day comes.',40,CY)],
6:[430,('h','52×',220,CY,True),('h','smaller public keys than UOV',80,WH),('p','897 bytes vs 46,591 bytes',42,AM)],
7:[400,('tag','WHAT’S NEXT',AM),('h','MAINNET: UNCHANGED',100,WH),('p','Validators still have to approve the switch.',42,MU),('h','2027',150,CY,True),('p','Garlinghouse: quantum defense is a priority',40,WH)],
8:[520,('h','XRP',260,CY,True),('h','is getting quantum-ready',84,WH),('p','Follow @erl.grey83 for the moves that matter',40,AM),('p','Source: CoinDesk, Dec 8, 2026',30,MU)]}
for i in range(1,9): bg(i); overlay(i,list(S[i]))
print('frames ok')
for i in range(1,9):
    d=durs[i-1]
    fc=(f"[0:v]loop=-1:1,trim=duration={d},setpts=N/30/TB,scale=w='trunc(1240*(1+0.05*t/{d})/2)*2':h='trunc(2204*(1+0.05*t/{d})/2)*2':eval=frame,crop=1080:1920,setsar=1[b];"
        f"[1:v]format=rgba,loop=-1:1,trim=duration={d},setpts=N/30/TB,fade=in:st=0.15:d=0.45:alpha=1[o];"
        f"[b][o]overlay=0:0,fade=in:st=0:d=0.25,fade=out:st={d-0.3:.2f}:d=0.3,format=yuv420p")
    run(['ffmpeg','-y','-v','error','-framerate','30','-i',f'bg{i}.png','-framerate','30','-i',f'ov{i}.png','-filter_complex',fc,'-r','30','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',f'tmp{i}.mp4'])
    os.replace(f'tmp{i}.mp4',f's{i}.mp4')
open('list.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(1,9)))
run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','list.txt','-c','copy','video.mp4'])
TOT=round(sum(durs),2); st=0; args=[]; fl=[]
for i,d in enumerate(durs):
    args+=['-i',f'a{i+1}.wav']; ms=int((st+0.35)*1000)
    fl.append(f'[{i}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo:sample_rates=44100[a{i}]'); st+=d
fl.append(''.join(f'[a{i}]' for i in range(8))+f'amix=inputs=8:normalize=0,apad,atrim=0:{TOT}[v]')
run(['ffmpeg','-y','-v','error']+args+['-filter_complex',';'.join(fl),'-map','[v]','voice.wav'])
# music: original soft pad Am-F-C-G
sr=44100; T=TOT+4; t=np.arange(int(sr*T))/sr; out=np.zeros_like(t)
def nf(m): return 440*2**((m-69)/12)
ch=[[57,60,64,69],[53,57,60,65],[48,52,55,60],[55,59,62,67]]; seg=8.0
for k in range(int(T/seg)+1):
    c=ch[k%4]; s0=k*seg; env=np.clip((t-s0)/2.5,0,1)*np.clip((s0+seg+2.5-t)/2.5,0,1)
    for m in c:
        for det in (-0.12,0.12):
            ph=2*np.pi*nf(m)*(1+det/100)*t; out+=env*(np.sin(ph)+0.25*np.sin(2*ph)+0.08*np.sin(3*ph))*0.06
    e2=np.exp(-np.clip(t-s0-1,0,None)/2.5)*(t>=s0+1)*(t<s0+seg); out+=e2*np.sin(2*np.pi*nf(c[-1]+12)*t)*0.03
out*=0.9/np.max(np.abs(out)); out*=np.clip(t/3,0,1)*np.clip((T-t)/4,0,1)
stv=np.stack([out,np.roll(out,int(0.013*sr))],1)
w=wave.open('music_raw.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((stv*32767).astype(np.int16).tobytes()); w.close()
run(['ffmpeg','-y','-v','error','-i','music_raw.wav','-af','lowpass=f=1600,lowpass=f=1600,volume=1.6,alimiter=limit=0.9','music.wav'])
fc=(f"[0:a]loudnorm=I=-16:TP=-1.5,aresample=44100,asplit=2[vo][sc];[1:a]atrim=0:{TOT},volume=0.13[m];"
    f"[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=500[md];"
    f"[vo][md]amix=inputs=2:normalize=0:duration=longest,apad,atrim=0:{TOT},afade=t=out:st={TOT-1.5:.2f}:d=1.5[a]")
run(['ffmpeg','-y','-v','error','-i','voice.wav','-i','music.wav','-filter_complex',fc,'-map','[a]','mix.wav'])
run(['ffmpeg','-y','-v','error','-i','video.mp4','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','pre.mp4'])
run(['python',os.path.join(REPO,'tools','znak','enso_znak.py'),'pre.mp4','XRP_quantum_reel.mp4'])
run(['ffmpeg','-y','-v','error','-ss','3','-i','XRP_quantum_reel.mp4','-frames:v','1','-q:v','3','cover.jpg'])
print('VIDEO OK', dur('XRP_quantum_reel.mp4'), os.path.getsize('XRP_quantum_reel.mp4'))
