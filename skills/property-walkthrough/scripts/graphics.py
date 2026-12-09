#!/usr/bin/env python3
"""Render every text graphic for a property walkthrough from plan.json.

Usage: python3 graphics.py plan.json
Writes into <workdir>/gfx/ (16:9 walkthrough) and <workdir>/gfx_v/ (9:16 Reel):
  title.png, stat1-3.png, endcard.png, lbl_<LABEL>.png, thumbnail.jpg
Font: Inter / Inter Display (installed at /usr/share/fonts/opentype/inter/).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

FONT_DIR = '/usr/share/fonts/opentype/inter/'


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


def spaced(d, xy, text, f, sp, fill, center=True):
    widths = [d.textlength(c, font=f) for c in text]
    total = sum(widths) + sp * (len(text) - 1)
    x = xy[0] - total / 2 if center else xy[0]
    for c, w in zip(text, widths):
        d.text((x, xy[1]), c, font=f, fill=fill)
        x += w + sp


def make(W, H, draw_fn, path, band=None, band_alpha=120, dim=0.0, blur=55):
    """White text with a soft drop shadow; optional dark band or full dim for readability."""
    out = Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dim)))
    if band:
        g = Image.new('L', (W, H), 0)
        ImageDraw.Draw(g).rounded_rectangle(band, radius=60, fill=band_alpha)
        g = g.filter(ImageFilter.GaussianBlur(blur))
        out = Image.alpha_composite(out, Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [g]))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(sh), (0, 0, 0, 200))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    tx = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(tx), (255, 255, 255, 255))
    Image.alpha_composite(Image.alpha_composite(out, sh), tx).save(path)


def label_file(label):
    return 'lbl_' + label.upper().replace(' ', '_').replace('&', 'and').replace('-', '_') + '.png'


def main(plan_path):
    p = json.load(open(plan_path))
    wd = p['workdir']
    addr = p['address'].upper()            # e.g. 28468 RIPPLE BROOK LANE
    num, street = addr.split(' ', 1)
    city = p['city'].upper()               # e.g. MENIFEE, CALIFORNIA
    stats = [f"{p['beds']} BEDROOMS", f"{p['baths']} BATHS", f"{p['sqft']} SQ FT"]
    statline = f"{p['beds']} BEDS   •   {p['baths']} BATHS   •   {p['sqft']} SQ FT"
    labels = sorted({s['label'] for s in p.get('shots', []) + p.get('reel_shots', []) if s.get('label')})

    # ---------- 16:9 walkthrough ----------
    g = os.path.join(wd, 'gfx'); os.makedirs(g, exist_ok=True)
    W, H = 1920, 1080

    def title(d, c):  # sits in the sky of the opening drone shot
        spaced(d, (W / 2, 150), addr, font('InterDisplay-Light.otf', 92), 14, c)
        d.rectangle([W / 2 - 150, 285, W / 2 + 150, 287], fill=c)
        spaced(d, (W / 2, 315), city, font('InterDisplay-Regular.otf', 38), 16, c)
    make(W, H, title, f'{g}/title.png', band=(150, 110, 1770, 390), band_alpha=110, blur=70)

    for i, t in enumerate(stats):
        def st(d, c, t=t):
            spaced(d, (W / 2, 470), t, font('InterDisplay-Light.otf', 92), 16, c)
        make(W, H, st, f'{g}/stat{i+1}.png', band=(520, 420, 1400, 640), band_alpha=175, blur=45)

    def endcard(d, c):
        spaced(d, (W / 2, 360), addr, font('InterDisplay-Light.otf', 88), 12, c)
        d.rectangle([W / 2 - 150, 490, W / 2 + 150, 492], fill=c)
        spaced(d, (W / 2, 520), city, font('InterDisplay-Regular.otf', 36), 14, c)
        spaced(d, (W / 2, 660), statline, font('InterDisplay-Regular.otf', 44), 6, c)
    make(W, H, endcard, f'{g}/endcard.png', dim=0.38)

    for l in labels:
        def lb(d, c, l=l):
            d.rectangle([90, 958, 94, 1006], fill=c)
            spaced(d, (115, 960), l.upper(), font('InterDisplay-Medium.otf', 34), 8, c, center=False)
        make(W, H, lb, f'{g}/{label_file(l)}')

    # ---------- 9:16 Reel ----------
    v = os.path.join(wd, 'gfx_v'); os.makedirs(v, exist_ok=True)
    W, H = 1080, 1920

    def vtitle(d, c, y0=330):
        spaced(d, (W / 2, y0), num, font('InterDisplay-Light.otf', 120), 16, c)
        spaced(d, (W / 2, y0 + 150), street, font('InterDisplay-Light.otf', 78), 10, c)
        d.rectangle([W / 2 - 120, y0 + 270, W / 2 + 120, y0 + 272], fill=c)
        spaced(d, (W / 2, y0 + 295), city, font('InterDisplay-Regular.otf', 36), 12, c)
    make(W, H, vtitle, f'{v}/title.png', band=(60, 280, 1020, 700), band_alpha=130)

    def vend(d, c):
        vtitle(d, c, 560)
        spaced(d, (W / 2, 1010), f"{p['beds']} BEDS  •  {p['baths']} BATHS", font('InterDisplay-Regular.otf', 50), 6, c)
        spaced(d, (W / 2, 1085), f"{p['sqft']} SQ FT", font('InterDisplay-Regular.otf', 50), 6, c)
    make(W, H, vend, f'{v}/end.png', dim=0.42)

    for l in labels:  # above Instagram's caption/button area
        def lb(d, c, l=l):
            d.rectangle([70, 1338, 75, 1392], fill=c)
            spaced(d, (98, 1340), l.upper(), font('InterDisplay-SemiBold.otf', 44), 8, c, center=False)
        make(W, H, lb, f'{v}/{label_file(l)}')

    # ---------- YouTube thumbnail ----------
    thumb_photo = p.get('thumbnail_photo')
    if thumb_photo:
        W, H = 1280, 720
        im = ImageOps.exif_transpose(Image.open(thumb_photo)).convert('RGB')
        w, h = im.size
        tw = int(h * 16 / 9)
        if tw <= w:
            im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
        else:
            th = int(w * 9 / 16); im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
        im = im.resize((W, H), Image.LANCZOS)
        im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.06)).enhance(1.1)
        base = im.convert('RGBA')
        grad = Image.new('L', (1, H))
        for y in range(H):
            a = int(170 * (1 - y / 300) ** 1.3) if y < 300 else 0
            if y > 470:
                a = max(a, int(215 * ((y - 470) / 250) ** 1.2))
            grad.putpixel((0, y), min(255, a))
        shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); shade.putalpha(grad.resize((W, H)))
        base = Image.alpha_composite(base, shade)
        d = ImageDraw.Draw(base)

        def ctext(y, text, f, fill, sp=0, shadow=True):
            widths = [d.textlength(c, font=f) for c in text]
            x = (W - (sum(widths) + sp * (len(text) - 1))) / 2
            if shadow:
                sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); xx = x
                for c, wd_ in zip(text, widths):
                    sd.text((xx, y + 3), c, font=f, fill=(0, 0, 0, 200)); xx += wd_ + sp
                base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
            dd = ImageDraw.Draw(base); xx = x
            for c, wd_ in zip(text, widths):
                dd.text((xx, y), c, font=f, fill=fill); xx += wd_ + sp

        pf = font('InterDisplay-Bold.otf', 30)
        pw = d.textlength('HOME TOUR', font=pf) + 6 * 8 + 56
        d.rounded_rectangle(((W - pw) / 2, 28, (W + pw) / 2, 78), radius=25, fill=(255, 210, 63, 255))
        ctext(36, 'HOME TOUR', pf, (15, 40, 60, 255), sp=6, shadow=False)
        short = p.get('thumb_address', addr.replace(' LANE', ' LN').replace(' STREET', ' ST').replace(' DRIVE', ' DR')
                      .replace(' AVENUE', ' AVE').replace(' ROAD', ' RD').replace(' COURT', ' CT').replace(' WAY', ' WAY'))
        size = 84 if len(short) <= 22 else int(84 * 22 / len(short))
        ctext(92, short, font('InterDisplay-ExtraBold.otf', size), (255, 255, 255, 255), sp=2)
        ctext(192, p.get('thumb_city', city.split(',')[0] + ', CA'), font('InterDisplay-SemiBold.otf', 40), (255, 255, 255, 255), sp=10)
        ctext(600, p.get('thumb_tagline', f"{p['beds']} BEDS  •  {p['baths']} BATHS"), font('InterDisplay-Bold.otf', 50), (255, 255, 255, 255), sp=2)
        base.convert('RGB').save(os.path.join(wd, 'thumbnail.jpg'), quality=92)
    print('graphics done:', g, v)


if __name__ == '__main__':
    main(sys.argv[1])
