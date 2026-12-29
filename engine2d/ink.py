"""Hand-drawn comic look in code (cairo): wobbly ink lines, flat muted fills,
soft shading, hatching, paper grain. Divine survival Season 3 style."""
import math, random
import cairocffi as cairo
import numpy as np

INK = (0.10, 0.09, 0.10)


def hexc(h, a=1.0):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(ch * 2 for ch in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


class Pen:
    def __init__(self, ctx, seed=1):
        self.c = ctx
        self.r = random.Random(seed)

    # ---- geometry helpers -------------------------------------------------
    def _wob(self, pts, amp):
        out = []
        for i, (x, y) in enumerate(pts):
            out.append((x + self.r.uniform(-amp, amp), y + self.r.uniform(-amp, amp)))
        return out

    def _densify(self, pts, step=18, closed=False):
        P = list(pts) + ([pts[0]] if closed else [])
        out = []
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            d = math.hypot(x1 - x0, y1 - y0)
            n = max(1, int(d / step))
            for k in range(n):
                t = k / n
                out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
        out.append(P[-1])
        return out

    def _path(self, pts, closed=False):
        c = self.c
        c.move_to(*pts[0])
        if len(pts) < 3:
            for p in pts[1:]:
                c.line_to(*p)
        else:
            for i in range(1, len(pts) - 1):
                mx = (pts[i][0] + pts[i + 1][0]) / 2
                my = (pts[i][1] + pts[i + 1][1]) / 2
                c.curve_to(pts[i][0], pts[i][1], pts[i][0], pts[i][1], mx, my)
            c.line_to(*pts[-1])
        if closed:
            c.close_path()

    # ---- drawing ----------------------------------------------------------
    def poly(self, pts, fill=None, lw=4.0, ink=INK, wob=1.6, closed=True, grad=None):
        P = self._wob(self._densify(pts, 22, closed), wob)
        if fill is not None or grad is not None:
            self._path(P, closed=True)
            if grad is not None:
                self.c.set_source(grad)
            else:
                self.c.set_source_rgba(*fill)
            self.c.fill()
        if lw:
            self.c.set_line_width(lw)
            self.c.set_line_join(cairo.LINE_JOIN_ROUND)
            self.c.set_line_cap(cairo.LINE_CAP_ROUND)
            self.c.set_source_rgba(*ink) if len(ink) == 4 else self.c.set_source_rgb(*ink)
            self._path(P, closed=closed)
            self.c.stroke()

    def rect(self, x, y, w, h, fill=None, lw=4.0, wob=1.4, **k):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, lw=lw, wob=wob, **k)

    def line(self, x0, y0, x1, y1, lw=3.5, ink=INK, wob=1.2):
        self.poly([(x0, y0), (x1, y1)], fill=None, lw=lw, ink=ink, wob=wob, closed=False)

    def ellipse(self, cx, cy, rx, ry, fill=None, lw=4.0, wob=1.0, n=28, ink=INK):
        pts = [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
        self.poly(pts, fill=fill, lw=lw, wob=wob, ink=ink)

    def hatch(self, x, y, w, h, gap=9, ang=0.9, lw=1.4, a=0.22):
        c = self.c
        c.save()
        c.rectangle(x, y, w, h)
        c.clip()
        c.set_source_rgba(INK[0], INK[1], INK[2], a)
        c.set_line_width(lw)
        L = w + h
        dx, dy = math.cos(ang), math.sin(ang)
        k = -L
        while k < L:
            x0 = x + k
            c.move_to(x0 + self.r.uniform(-1, 1), y)
            c.line_to(x0 + dx / dy * h + self.r.uniform(-2, 2), y + h)
            k += gap
        c.stroke()
        c.restore()

    def shade(self, x, y, w, h, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.25)):
        g = cairo.LinearGradient(x, y, x, y + h)
        g.add_color_stop_rgba(0, *top)
        g.add_color_stop_rgba(1, *bot)
        self.c.rectangle(x, y, w, h)
        self.c.set_source(g)
        self.c.fill()

    def glow(self, cx, cy, r, col, a=0.5):
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], a)
        g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
        self.c.save()
        self.c.set_operator(cairo.OPERATOR_SCREEN)
        self.c.arc(cx, cy, r, 0, 2 * math.pi)
        self.c.set_source(g)
        self.c.fill()
        self.c.restore()

    def text(self, s, x, y, size, col=(1, 1, 1, 1), font='Anton', anchor='c', stroke=0, scol=INK):
        c = self.c
        c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size)
        e = c.text_extents(s)
        tx = x - (e[2] / 2 + e[0]) if anchor == 'c' else (x if anchor == 'l' else x - e[2] - e[0])
        ty = y + e[3] / 2 if anchor != 'top' else y + e[3]
        c.move_to(tx, ty)
        c.text_path(s)
        if stroke:
            c.set_source_rgba(*scol, 1) if len(scol) == 3 else c.set_source_rgba(*scol)
            c.set_line_width(stroke)
            c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.stroke_preserve()
        c.set_source_rgba(*col)
        c.fill()
        return e[2]


def new_surface(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def to_np(surf):
    w, h = surf.get_width(), surf.get_height()
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)[:, :w]
    return a.copy()  # BGRA


_GRAIN = {}


def paper_grain(h, w, seed=3):
    k = (h, w)
    if k not in _GRAIN:
        rng = np.random.default_rng(seed)
        n = rng.normal(0, 7, (h // 2, w // 2)).astype(np.float32)
        import cv2
        n = cv2.resize(n, (w, h))
        _GRAIN[k] = n
    return _GRAIN[k]
