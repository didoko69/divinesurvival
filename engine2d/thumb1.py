import sys; sys.path.insert(0,'.')
import ink, hero, scenes, scenes2, math, cv2, numpy as np
from ink import Pen, new_surface, to_np, hexc
import ep1
W,H=1600,900
s,c=new_surface(W,H)
c.set_source_surface(scenes.gap_view(),0,0); c.paint()
p=Pen(c,5)
c.rectangle(0,425,W,215); c.set_source_rgba(0.03,0.02,0.03,0.85); c.fill()
for ex in (560,760,990,1230,1450):
    for dx in (-16,16):
        p.glow(ex+dx,500,30,(1,0.1,0.05),0.9); c.set_source_rgba(1,0.2,0.1,1); c.arc(ex+dx,500,6,0,6.3); c.fill()
c.save(); c.translate(-300,-480); c.scale(1.9,1.9); ep1.hands(p,0.7); c.restore()
# dark interior wash on left
import cairocffi as cairo
g=cairo.LinearGradient(0,0,900,0); g.add_color_stop_rgba(0,0.02,0.03,0.06,0.92); g.add_color_stop_rgba(1,0.02,0.03,0.06,0.0)
c.rectangle(0,0,W,H); c.set_source(g); c.fill()
p.glow(330,420,380,(1,0.75,0.4),0.45)
hero.draw(p,330,1160,2.4,pose='scared',expr='fear',face=1,t=1)
p.text('THE SHUTTER',1080,150,120,col=hexc('#f2c230'),font='Anton',stroke=16)
p.text('JAMMED',1080,300,150,col=(1,1,1,1),font='Anton',stroke=16)
a=to_np(s)[...,:3]
a=cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA)
a=ep1.S.finish(a)
cv2.imwrite('ep1/thumbnail.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,90])
cv2.imwrite('ep1/thumb_small.jpg',cv2.resize(a,(320,180)))
