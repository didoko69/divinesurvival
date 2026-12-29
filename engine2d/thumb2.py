import sys; sys.path.insert(0, '/home/claude/s3')
import math, cv2, numpy as np, cairocffi as cairo
import ink, hero, scenes, scenes3
from ink import Pen, new_surface, to_np, hexc
import ep2
W, H = 1600, 900
SS = scenes.SS
s, c = new_surface(int(W * SS), int(H * SS))
c.set_source_surface(scenes3.hatch_up(), 0, 0); c.paint()
c.scale(SS, SS)
p = Pen(c, 5)
# open hatch + Ada peeking, lit by her torch
ep2.lid_overlay(p, 3.0, 5, True)
p.glow(800, 330, 420, (1, 0.9, 0.6), 0.55)
# dark wash on the left + bottom so the hero and the text pop
g = cairo.LinearGradient(0, 0, 1000, 0)
g.add_color_stop_rgba(0, 0.02, 0.03, 0.06, 0.75); g.add_color_stop_rgba(1, 0.02, 0.03, 0.06, 0.0)
c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
# green watch glow = the light she saw
p.glow(612, 505, 230, (0.4, 1.0, 0.55), 0.6)
hero.draw(p, 420, 1180, 2.7, pose='scared', expr='fear', face=1, t=1)
p.ellipse(603, 498, 26, 26, fill=hexc('#0b1f10'), lw=6)
p.ellipse(603, 498, 18, 18, fill=hexc('#5dff8a'), lw=0)
p.text('SHE SAW', 1190, 560, 135, col=hexc('#f2c230'), font='Anton', stroke=16)
p.text('MY LIGHT', 1190, 735, 165, col=(1, 1, 1, 1), font='Anton', stroke=16)
a = to_np(s)[..., :3]
a = cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA)
a = ep2.S.finish(a)
cv2.imwrite('/home/claude/s3/ep2/thumbnail.jpg', a, [cv2.IMWRITE_JPEG_QUALITY, 92])
cv2.imwrite('/home/claude/s3/ep2/thumb_small.jpg', cv2.resize(a, (320, 180), interpolation=cv2.INTER_AREA))
