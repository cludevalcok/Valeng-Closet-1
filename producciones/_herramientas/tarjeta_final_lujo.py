import sys; sys.path.insert(0,'../build')
from engine import *
import subprocess
T=3.6; n=int(T*FPS)
cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','end.mp4']
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
lg=logo_trim(); lg=lg.resize((300,int(lg.size[1]*300/lg.size[0])),Image.LANCZOS)
def track(d,s,f,y,col):
    ws=[d.textlength(ch,font=f)+8 for ch in s]; x=(W-sum(ws)+8)/2
    for ch,w in zip(s,ws): d.text((x,y),ch,font=f,fill=col); x+=w
for i in range(n):
    t=i/FPS; c=Image.new('RGBA',(W,H),IVORY+(255,)); d=ImageDraw.Draw(c)
    def fade(t0,dur=.6): return max(0,min(1,(t-t0)/dur))
    a=fade(.1); L=lg.copy(); L.putalpha(L.split()[3].point(lambda v:int(v*a))); c.alpha_composite(L,((W-300)//2,560-int((1-ease_out(a))*20)))
    tl=layer_text(['Lujo silencioso.'],P400,96,NAVY,align='center',width=936); tl.putalpha(tl.split()[3].point(lambda v:int(v*fade(.5)))); c.alpha_composite(tl,(72,820))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); k=fade(.9)
    track(od,'CLOSET SALE  ·  DICIEMBRE',font(J400,32),980,NAVY+(int(255*k),))
    od.line(((W-80)/2,1050,(W+80)/2,1050),fill=NAVY+(int(255*k),),width=2)
    track(od,'ESCRÍBENOS POR DM',font(J700,36),1300,NAVY+(int(255*fade(1.3)),))
    track(od,'Visualización con IA',font(J400,26),1520,NAVY+(int(200*fade(1.3)),))
    c.alpha_composite(ov)
    p.stdin.write(c.convert('RGB').tobytes())
p.stdin.close(); p.wait()
