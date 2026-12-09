import math, random
from PIL import Image, ImageDraw
random.seed(7)
S=2  # supersample
INK=(31,30,28,255)
fr=Image.open('assets/img/drawings/freyja.png').convert('RGBA')
W,H=840,640
cv=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
fr2=fr.resize((fr.width*S,fr.height*S),Image.LANCZOS)
FX=270; cv.alpha_composite(fr2,(FX*S,20*S))
d=ImageDraw.Draw(cv)
def stroke(pts,w):
    pts=[(x*S,y*S) for x,y in pts]
    d.line(pts,fill=INK,width=int(w*S),joint='curve')
    r=w*S/2
    for x,y in (pts[0],pts[-1]): d.ellipse((x-r,y-r,x+r,y+r),fill=INK)
def wobbly(cx,cy,r,n=90,amp=3,start=0,sweep=360):
    ph=random.random()*6
    return [(cx+(r+amp*math.sin(3*t*math.pi/180+ph)+random.uniform(-.6,.6))*math.cos(math.radians(start+t)),
             cy+(r+amp*math.sin(3*t*math.pi/180+ph)+random.uniform(-.6,.6))*math.sin(math.radians(start+t))) for t in [sweep*i/n for i in range(n+1)]]
# ball, in front of her chest, nudged by the snout
cx,cy,R=238,440,145
ball=wobbly(cx,cy,R,amp=3)
d.polygon([(x*S,y*S) for x,y in ball],fill=INK)
stroke(ball+[ball[1]],15)
# answer window (cut out so the page shows through, like the rest of the drawing)
wx,wy,wr=cx+18,cy-22,74
win=wobbly(wx,wy,wr,amp=2)
mask=Image.new('L',cv.size,0); ImageDraw.Draw(mask).polygon([(x*S,y*S) for x,y in win],fill=255)
clear=Image.new('RGBA',cv.size,(0,0,0,0)); cv.paste(clear,(0,0),mask)
d=ImageDraw.Draw(cv)
# triangle die in the window, point down
tri=[(wx-50,wy-30),(wx+52,wy-32),(wx+2,wy+56)]
stroke(tri+[tri[0],tri[1]],8)
# YES, hand-lettered
def letters(x0,y0,h,w):
    s=h
    stroke([(x0,y0),(x0+s*.32,y0+s*.5),(x0+s*.64,y0-1)],w); stroke([(x0+s*.32,y0+s*.5),(x0+s*.31,y0+s)],w)
    x=x0+s*.82
    stroke([(x+s*.5,y0+1),(x,y0),(x+1,y0+s),(x+s*.52,y0+s-1)],w); stroke([(x,y0+s*.5),(x+s*.4,y0+s*.49)],w)
    x=x+s*.78
    pts=[]
    for i in range(31):
        t=i/30
        yy=y0+s*t
        xx=x+s*.27-s*.25*math.sin(2*math.pi*t+0.1)*(1 if t<0.5 else 1)
        pts.append((xx,yy))
    # S: top arc to bottom arc
    pts=[(x+s*.52,y0+s*.08),(x+s*.3,y0-1),(x+s*.06,y0+s*.12),(x+s*.08,y0+s*.38),(x+s*.3,y0+s*.5),(x+s*.5,y0+s*.64),(x+s*.48,y0+s*.9),(x+s*.25,y0+s+1),(x,y0+s*.9)]
    stroke(pts,w)
letters(wx-34,wy-20,30,6)
# shine
stroke(wobbly(cx-78,cy-88,22,n=14,amp=1,start=200,sweep=70),9) if False else None
d.arc(((cx-118)*S,(cy-118)*S,(cx-30)*S,(cy-30)*S),200,255,fill=(243,240,235,255),width=9*S)
# magic sparkle marks
for (x,y,a,l) in [(112,300,-135,32),(158,282,-108,28),(88,345,-162,28)]:
    stroke([(x,y),(x+l*math.cos(math.radians(a)),y+l*math.sin(math.radians(a)))],9)
out=cv.resize((W,H),Image.LANCZOS)
out=out.crop(out.getbbox())
out.thumbnail((640,640),Image.LANCZOS)
out.save('assets/img/drawings/freyja-8ball.png',optimize=True)
bg=Image.new('RGBA',out.size,(243,240,235,255)); bg.alpha_composite(out); bg.save('/tmp/f8.png'); print(out.size)
