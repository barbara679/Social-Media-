#!/usr/bin/env python3
"""Agent branding graphics for the 9:16 Reel (the main walkthrough always stays unbranded).

Usage: python3 brand_reel.py plan.json      (run after graphics.py)
Needs plan["agent"]:
  {"name": "Antonio V. Mendoza", "brokerage": "AVM Real Estate Services", "license": "DRE #01867817",
   "phone": "323.605.4894", "headshot": "brand/headshot.jpg", "logo": "brand/logo.png",
   "headshot_box": [55, 40, 345, 330]}   # optional square crop (source px) around head and shoulders
Paths are relative to workdir. Writes into <workdir>/gfx_v/:
  pres.png   "PRESENTED BY <NAME>" under the opening title
  bug.png    small transparent logo (soft shadow, no box), top right (shown between the title and the end card)
  end_b.png  end card: address, city, stats, round headshot (no border), name, brokerage, license, phone, logo
build_reel.py uses these automatically when plan["agent"] is set.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

FD = '/usr/share/fonts/opentype/inter/'


def F(n, s):
    return ImageFont.truetype(FD + n, s)


def spaced(d, xy, t, f, sp, fill, center=True):
    w = sum(d.textlength(c, font=f) for c in t) + sp * (len(t) - 1)
    x = xy[0] - w / 2 if center else xy[0]
    for c in t:
        d.text((x, xy[1]), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp


def shadowed(size, draw_fn, blur=6, alpha=180):
    sh = Image.new('RGBA', size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(sh), (0, 0, 0, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    fg = Image.new('RGBA', size, (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(fg), (255, 255, 255, 255))
    sh.alpha_composite(fg); return sh


def main(plan_path):
    p = json.load(open(plan_path)); wd = p['workdir']; a = p['agent']
    v = os.path.join(wd, 'gfx_v'); os.makedirs(v, exist_ok=True)
    W, H = 1080, 1920
    NAME = a['name'].upper()

    logo = Image.open(os.path.join(wd, a['logo'])).convert('RGBA')
    logo = logo.crop(logo.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())  # trim transparent padding
    hs = ImageOps.exif_transpose(Image.open(os.path.join(wd, a['headshot']))).convert('RGB')

    def logo_chip(w, pad=18, alpha=None):
        # Transparent logo, no white box (Barbara's preference): soft dark shadow plus a faint light halo
        # so gray lettering stays readable on bright rooms and on the dimmed end card.
        lg = logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)
        c = Image.new('RGBA', (lg.width + 2 * pad, lg.height + 2 * pad), (0, 0, 0, 0))
        m = Image.new('L', c.size, 0); m.paste(lg.getchannel('A'), (pad, pad))
        sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * 0.6)))
        halo = Image.new('RGBA', c.size, (255, 255, 255, 0))
        halo.putalpha(m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.55)))
        c.alpha_composite(sh, (2, 3)); c.alpha_composite(halo); c.alpha_composite(lg, (pad, pad)); return c

    def round_head(d):  # plain circle, no white border (Barbara's preference)
        box = a.get('headshot_box')
        if not box:  # default: top-centered square
            s = min(hs.width, int(hs.height * 0.6)); x0 = (hs.width - s) // 2; box = (x0, int(hs.height * 0.05), x0 + s, int(hs.height * 0.05) + s)
        im = hs.crop(tuple(box)).resize((d, d), Image.LANCZOS).convert('RGBA')
        m = Image.new('L', (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
        im.putalpha(m.resize((d, d), Image.LANCZOS)); return im

    # corner logo
    bug = Image.new('RGBA', (W, H), (0, 0, 0, 0)); c = logo_chip(250)
    bug.alpha_composite(c, (W - c.width - 50, 120)); bug.save(f'{v}/bug.png')

    # presented-by line (sits under the stacked title from graphics.py)
    shadowed((W, H), lambda d, col: spaced(d, (W / 2, 735), 'PRESENTED BY ' + NAME,
                                            F('InterDisplay-Medium.otf', 30), 6, col)).save(f'{v}/pres.png')

    # end card
    addr = p['address'].upper(); num, street = addr.split(' ', 1); city = p['city'].upper()
    card = Image.new('RGBA', (W, H), (0, 0, 0, 97))
    Rg = lambda s: F('InterDisplay-Regular.otf', s)
    lines = [(230, num, F('InterDisplay-Light.otf', 120), 16), (380, street, F('InterDisplay-Light.otf', 76), 10),
             (520, city, Rg(34), 12), (640, f"{p['beds']} BEDS  •  {p['baths']} BATHS", Rg(48), 6),
             (715, f"{p['sqft']} SQ FT", Rg(48), 6)]
    card.alpha_composite(shadowed((W, H), lambda d, col: [spaced(d, (W / 2, y), t, f, sp, col) for y, t, f, sp in lines], 7, 190))
    ImageDraw.Draw(card).line((W / 2 - 120, 495, W / 2 + 120, 495), fill=(255, 255, 255, 235), width=3)
    y = 900; h = round_head(300); card.alpha_composite(h, (W // 2 - 150, y)); y += 340
    info = [(y, NAME, F('InterDisplay-Medium.otf', 50), 6), (y + 75, a['brokerage'], Rg(34), 2)]
    if a.get('license'):
        info.append((y + 125, a['license'], Rg(30), 3))
    info.append((y + 185, a['phone'], Rg(52), 5))
    card.alpha_composite(shadowed((W, H), lambda d, col: [spaced(d, (W / 2, yy), t, f, sp, col) for yy, t, f, sp in info], 5, 200))
    lg = logo_chip(400); card.alpha_composite(lg, (W // 2 - lg.width // 2, y + 270))
    card.save(f'{v}/end_b.png')
    print('branding ->', v)


if __name__ == '__main__':
    main(sys.argv[1])
