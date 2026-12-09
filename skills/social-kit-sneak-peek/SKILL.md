---
name: "social-kit-sneak-peek"
description: "Build a listing social media sneak peek (2 posts, carousel, reel in the agent's branding) and publish its FHM-branded preview page to social.foreverhomesmedia.com with noindex/nofollow."
---

# Social Media Package Sneak Peek

Turn one listing's media folder into a ready-to-post social kit in the **agent's** branding, plus a preview and download page in **Forever Homes Media** branding, then publish the page to here.now at `https://social.foreverhomesmedia.com/<slug>/`, hidden from search engines.

Deliverables:
- Post 1, the status post (default "JUST LISTED"): hero photo, 1080 × 1350
- Post 2, "Take a Look Inside": a 2 × 2 grid of interiors, 1080 × 1350
- Carousel: cover, 6 to 8 room slides, and a closing floor plan + contact slide, 1080 × 1350 each
- Reel: about 30 s, 1080 × 1920, drone clips + photo pans + an end card, silent (the agent adds music in the app)
- Captions for all four
- The preview page on here.now, plus the files saved in a `Social Media Kit` folder beside the listing media

## 0. Gather inputs

Needed from the user, usually in one message: the listing media folder (connected folder or upload) and the agent's website URL. Ask with AskUserQuestion only for what you cannot find yourself.

- **Agent branding** comes from the agent's site (WebFetch): name, brokerage, license number, phone, the main dark and accent colors (meta theme-color, buttons, the brokerage's known colors), and the tone of the copy. Many agent sites are brokerage templates. Use the brokerage's colors and a close Google font. Poppins is installed in the cloud workspace at `/usr/share/fonts/truetype/google-fonts/`; check `fc-list` for others. Logo and headshot CDNs are often blocked by the proxy. If a download fails, set the name and brokerage in type, and say so at the end. Never redraw a brokerage logo.
- **Listing facts:** the address comes from the folder name or the floor plan file name. Beds, baths and square footage come from the floor plan image (Read it). Price: use it only if the user gives it, never guess. Confirm anything uncertain, such as the street suffix, in the final reply.
- **Agent logo (when used anywhere: graphics, reel, page):** always on a transparent background, never on a white or colored box (Barbara: it's seamless). Find a transparent PNG/WebP first (the agent's FHM page `social.foreverhomesmedia.com/<first>-<last>-listings/media/logo.png`, the listing folder, the agent's site). If only a solid-background file exists, knock the background out (make pixels near the corner color transparent, then trim) and check the lettering survived; add a soft shadow so it reads on photos. Never redraw a logo.
- **California ads** carry the agent's name, brokerage and license number. Every piece here does (the brand bar).
- **Fair housing:** describe the property, not the people (no "perfect for families", "great for retirees", and so on).

## 1. Look at the media (on the user's computer)

Folders usually hold `HDR FINAL` (edited JPG/PNG), `HDR RAW`/`DRONE` (CR3/DNG: ignore), `FLOOR PLAN`, `ITWILIGHT`, `Video` (4K HEVC drone MP4, often over 1 GB). Skip `._*` and `.DS_Store`.

With `device_bash`, write a contact sheet of every image in the edited folder into `<listing>/Social Media Kit/photo-index.jpg` (PIL, `im.draft('RGB',(720,480))` for speed, 360 × 240 tiles, numbered labels), stage it, and Read it. Prefer edited variants: `-2`, `-3`, `-Edit`, `decluttered_*`, `*_replaced_*`, `twilight*`. Pick:
- a hero (twilight exterior or aerial first, otherwise the best front exterior)
- a carousel cover (a different exterior or aerial)
- 4 grid interiors (living, kitchen, primary bedroom, plus a bath, porch or yard)
- 6 to 8 carousel rooms in walk-through order, each with a short factual line (use floor plan dimensions where they help)
- 5 to 7 reel photos

Then on the device, resize the picks to 2400 px on the long side, JPEG q88, named `NN-room.jpg`, into `<listing>/Social Media Kit/web-photos/`. Also copy the floor plan there as `floorplan.jpg`.

**Drone video:** background jobs are killed when a `device_bash` call ends, so transcode in the foreground in 12-second chunks (about 25 s of work each, three chunks per call, then concat):
```bash
ffmpeg -y -v error -ss $((i*12)) -t 12 -i "<video>" -map 0:v:0 -vf "fps=30,scale=1920:-2" -c:v libx264 -preset veryfast -crf 24 -an $HOME/work/c$i.mp4
# after all chunks: printf "file c%d.mp4\n" 0 1 2 ... > l.txt; ffmpeg -f concat -i l.txt -c copy "<listing>/Social Media Kit/web-photos/drone-1080p.mp4"
```
Stage `web-photos/*` into the cloud workspace. Make a 1-frame-per-5-seconds tile sheet of the drone video (`fps=1/5,scale=480:-2,tile=4x4`) and Read it to choose 1 or 2 clip start times (reveals with mountains, sky or the home in frame work best).

## 2. Write kit.json and render (cloud workspace)

Work in `<scratchpad>/sneak-peek/<slug>/`: copy the staged files into `src/`, save the three scripts below, and write `kit.json` (the example shape is below). `slug` is `<agent-first>-<agent-last>-<street-number>-<street-name>` in kebab case, for example `marlene-frausto-3500-buchanan`.

```bash
python3 render_kit.py kit.json && python3 build_reel.py kit.json
```
Tile the outputs into one contact image, Read it once, and fix crops (`anchor`) or text that runs too long. Check that no headline overflows and that text over light rooms stays readable. Rerun if needed.

## 3. Captions

Write four captions in the agent's voice: a hook line, address, specs, 2 or 3 concrete features, the call to action with the agent's phone, the signature line `Name | Brokerage | Lic# ...`, and 6 or 7 hashtags (#JustListed, #<City>CA, #<City>RealEstate, a region tag, #HomeTour, the brokerage tag). Light emoji are fine in captions, since they're the agent's posts. Facts only from the photos, floor plan or the user. Put them in `kit.json` → `captions` (`post1`, `post2`, `carousel`, `reel`).

## 4. Build the preview page

The page is Forever Homes Media branded: Linen page, white cards, Crimson Pro + Lato, Deep Lagoon buttons, one Sunset Clay "Book a Shoot" with a Charcoal label, no white text on Teal or Clay, no emoji or em dashes in page copy. Logos: look for `FHM-Logo-Horizontal-Light.svg` (header) and `FHM-Logo-Stacked-Dark.svg` (footer) in the project docs under `brand/`, then in Google Drive (the brand kit folder), and copy them into `src/`. If neither has them, the page falls back to a Crimson Pro wordmark; tell the user. Never redraw the logo.

```bash
python3 build_page.py kit.json   # writes site/ : index.html, robots.txt, media/
```

**No-follow / no-index (required on every sneak peek):** `build_page.py` already writes all of these. Check that they are in `site/` before publishing:
- `<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">` and `<meta name="googlebot" content="noindex, nofollow">` in the head
- `<meta name="referrer" content="no-referrer">`
- `rel="nofollow"` on every link (download links and the Book a Shoot button, which also has `noopener noreferrer`)
- `robots.txt` at the site root with `User-agent: *` / `Disallow: /`

Note: robots.txt only applies at a domain root. Under a mounted path, the meta tags do the work. Keep both.

Render the page once in Playwright at 1200 px and 390 px (`NODE_PATH=$(npm root -g)`, Chromium at `/opt/pw-browsers`) and confirm there's no sideways scroll at 390 px.

## 5. Publish to here.now

Follow the **herenow-publish** skill (install → sign in through the Gmail code → path check → publish → mount → verify). Use these values:
- Folder: `site/`. Path: the kit `slug`. If the path is already taken by the same client's page, republish with `--slug`. If it's taken by something unrelated, ask first.
- After it returns 200, also confirm the no-follow setup is live:
  ```bash
  curl -s https://social.foreverhomesmedia.com/<slug>/ | grep -c 'noindex, nofollow'   # expect 1 or more
  ```
  If here.now's API supports response headers for a site (check https://here.now/openapi.json for a headers or `_headers` option), also set `X-Robots-Tag: noindex, nofollow`; skip it if not supported.

## 6. Save and report

- Commit the finished files to `<listing>/Social Media Kit/`: post JPGs, `reel.mp4`, and the carousel slides in `carousel/`. `web-photos/` and `photo-index.jpg` can stay; mention them.
- Write a short project doc `kits/<slug>.md`: agent, listing facts, live link, the branding used (colors, font), and open items.
- Reply with the live link on its own line, then at most three short lines: anything assumed (street suffix, no price), whether the logo or headshot was missing, and that the reel has no music.

## kit.json example

```json
{
 "src_dir": "src",
 "fonts": {"dir": "/usr/share/fonts/truetype/google-fonts", "prefix": "Poppins-"},
 "colors": {"ink": "#191919", "accent": "#F5B921", "on_accent": "#191919", "muted": "#BEBEBE"},
 "agent": {"name": "Marlene Frausto", "brokerage": "Realty ONE Group Roads", "phone": "(562) 299-7162", "license": "Lic# 02207701"},
 "listing": {"status": "JUST LISTED", "address": "3500 Buchanan St #131", "address_two_line": "3500 Buchanan St\n#131",
   "city": "Riverside, CA", "stats": ["2 BEDS", "2 BATHS", "1,463 SQ FT"], "features": ["Screened porch", "Koi pond", "Mountain views"]},
 "posts": {
   "hero": {"photo": "01-twilight-aerial.jpg"},
   "grid": {"headline": "Bright, open & move-in ready", "tiles": [
     {"photo": "04-living-room.jpg", "label": "Living room"}, {"photo": "05-kitchen.jpg", "label": "Kitchen"},
     {"photo": "08-primary-bedroom.jpg", "label": "Primary suite"}, {"photo": "10-porch.jpg", "label": "Covered porch"}]}},
 "carousel": {
   "cover": {"photo": "03-front-aerial.jpg", "headline": "Your next\nchapter starts here"},
   "slides": [{"photo": "04-living-room.jpg", "kicker": "Living room", "line": "20'10\" x 23'4\" of light\nand open space", "anchor": [0.5, 0.5]}],
   "floorplan": {"file": "floorplan.jpg", "crop": [200, 60, 3800, 2420], "headline": "1,463 sq ft, all on one level"}},
 "reel": {"video": "drone-1080p.mp4", "segments": [
   {"type": "video", "start": 0.5, "dur": 4, "overlay": "o1", "kicker": "Riverside, CA", "title": "3500 Buchanan St\n#131", "opening": true},
   {"type": "photo", "photo": "01-twilight-aerial.jpg", "dur": 3, "overlay": "plain", "dir": 1},
   {"type": "photo", "photo": "04-living-room.jpg", "dur": 3, "overlay": "o3", "kicker": "Living room", "title": "Open & full\nof light", "dir": -1},
   {"type": "video", "start": 25, "dur": 3, "overlay": "plain"}]},
 "captions": {"post1": "...", "post2": "...", "carousel": "...", "reel": "..."},
 "page": {"slug": "marlene-frausto-3500-buchanan", "logo_header": "FHM-Logo-Horizontal-Light.svg", "logo_footer": "FHM-Logo-Stacked-Dark.svg"}
}
```
Notes: keep slide `line`s to 2 lines of about 28 characters. If there's no floor plan, drop `floorplan` and set `carousel.contact_photo`. If there's no drone video, use only `photo` segments. Overlay names must be unique per titled segment; `plain` shows only the agent tag. A reel of about 9 segments plus the 4 s end card runs about 30 s.

## Script: render_kit.py

```python
#!/usr/bin/env python3
"""Render feed posts, carousel and reel overlays from kit.json.
Usage: python3 render_kit.py kit.json   (paths in kit.json are relative to its folder)"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

cfg = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
S = os.path.join(base, cfg.get("src_dir", "src")); O = os.path.join(base, "out"); OV = os.path.join(base, "ov")
os.makedirs(O, exist_ok=True); os.makedirs(OV, exist_ok=True)
FD = cfg["fonts"]["dir"]; FP = cfg["fonts"]["prefix"]
def f(w, s):
    for cand in (w, {"SemiBold": "Bold", "ExtraBold": "Bold"}.get(w, w), "Regular"):
        p = os.path.join(FD, f"{FP}{cand}.ttf")
        if os.path.exists(p): return ImageFont.truetype(p, s)
    raise SystemExit(f"font not found: {FP}{w}")
hx = lambda h: tuple(int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
C = cfg["colors"]; INK = hx(C["ink"]); ACC = hx(C["accent"]); ON_ACC = hx(C.get("on_accent", C["ink"]))
WHITE = (255, 255, 255); MUTE = hx(C.get("muted", "#BEBEBE"))
A = cfg["agent"]; L = cfg["listing"]
AGENT = A["name"].upper(); BRK = A["brokerage"].upper(); PHONE = A["phone"]; LIC = A["license"]
ADDR = L["address"]; CITY = L["city"]; STATS = L["stats"]

def fit(p, w, h, anc=(0.5, 0.5)):
    return ImageOps.fit(Image.open(os.path.join(S, p)).convert("RGB"), (w, h), Image.LANCZOS, centering=tuple(anc))
def tw(d, t, fn): b = d.textbbox((0, 0), t, font=fn); return b[2] - b[0]
def spaced(d, xy, t, fn, fill, sp=4, anchor="l"):
    x, y = xy; total = sum(tw(d, c, fn) for c in t) + sp * (len(t) - 1)
    if anchor == "c": x -= total / 2
    for c in t: d.text((x, y), c, font=fn, fill=fill); x += tw(d, c, fn) + sp
def gradient(w, h, top=0, bottom=230, start=0.0):
    g = Image.new("L", (1, h))
    for y in range(h):
        t = max(0, (y / h - start) / (1 - start)); g.putpixel((0, y), int(top + (bottom - top) * (t ** 1.4)))
    blk = Image.new("RGBA", (w, h), INK + (0,)); blk.putalpha(g.resize((w, h))); return blk
def badge(d, x, y, text, size=30):
    fn = f("Bold", size); w = sum(tw(d, c, fn) for c in text) + 4 * (len(text) - 1) + 64
    d.rectangle([x, y, x + w, y + size + 34], fill=ACC); spaced(d, (x + w / 2, y + 12), text, fn, ON_ACC, 4, "c")
def brand_bar(im, y, h=120):
    d = ImageDraw.Draw(im); d.rectangle([0, y, im.width, y + h], fill=INK); d.rectangle([0, y, im.width, y + 6], fill=ACC)
    spaced(d, (60, y + 26), AGENT, f("Bold", 30), WHITE, 3)
    d.text((60, y + 64), f"{BRK}  ·  {LIC}", font=f("Regular", 20), fill=MUTE)
    d.text((im.width - 60, y + 36), PHONE, font=f("Bold", 32), fill=ACC, anchor="ra")
def stats_row(d, x, y, fn, color=WHITE, gap=26, anchor="l"):
    ws = [tw(d, p, fn) for p in STATS]; total = sum(ws) + gap * 2 * (len(STATS) - 1)
    if anchor == "c": x -= total / 2
    for i, p in enumerate(STATS):
        d.text((x, y), p, font=fn, fill=color); x += ws[i]
        if i < len(STATS) - 1:
            d.ellipse([x + gap - 5, y + fn.size * .55, x + gap + 5, y + fn.size * .55 + 10], fill=ACC); x += gap * 2

W, H = 1080, 1350; P = cfg["posts"]; status = L.get("status", "JUST LISTED")

# Post 1: hero
p1 = P["hero"]; im = fit(p1["photo"], W, H, p1.get("anchor", (.5, .5))).convert("RGBA")
im.alpha_composite(gradient(W, H, 0, 245, 0.35)); d = ImageDraw.Draw(im); badge(d, 60, 70, status)
d.text((60, 840), ADDR, font=f("Bold", 66 if len(ADDR) < 24 else 54), fill=WHITE)
d.text((60, 922), CITY, font=f("Light", 42), fill=WHITE); d.rectangle([60, 1000, 160, 1006], fill=ACC)
stats_row(d, 60, 1030, f("Medium", 34))
if L.get("features"): d.text((60, 1092), "  ·  ".join(L["features"][:3]), font=f("Regular", 28), fill=MUTE)
im = im.convert("RGB"); brand_bar(im, H - 120); im.save(f"{O}/post-1-{status.lower().replace(' ', '-')}.jpg", quality=92)

# Post 2: 2x2 grid
p2 = P["grid"]; im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
spaced(d, (60, 60), p2.get("kicker", "TAKE A LOOK INSIDE"), f("Bold", 26), ACC, 6)
d.text((60, 100), p2["headline"], font=f("Bold", 54), fill=WHITE)
g = 12; top = 200; gw = (W - 120 - g) // 2; gh = 430
for i, t in enumerate(p2["tiles"][:4]):
    x = 60 + (i % 2) * (gw + g); y = top + (i // 2) * (gh + g)
    ti = fit(t["photo"], gw, gh, t.get("anchor", (.5, .5))).convert("RGBA"); ti.alpha_composite(gradient(gw, gh, 0, 200, 0.6))
    ImageDraw.Draw(ti).text((22, gh - 58), t["label"], font=f("Medium", 28), fill=WHITE); im.paste(ti.convert("RGB"), (x, y))
y = top + 2 * gh + g + 34; stats_row(d, W // 2, y, f("Medium", 34), anchor="c")
d.text((W // 2, y + 58), f"{ADDR}  ·  {CITY}", font=f("Regular", 26), fill=MUTE, anchor="ma")
brand_bar(im, H - 120); im.save(f"{O}/post-2-inside.jpg", quality=92)

# Carousel
car = cfg["carousel"]; slides = car["slides"]; N = len(slides) + 2
def dots(d, i, y):
    x0 = W // 2 - (N * 22) // 2
    for k in range(N): d.ellipse([x0 + k * 22, y, x0 + k * 22 + 10, y + 10], fill=ACC if k == i else (110, 110, 110))
cv = car["cover"]; im = fit(cv["photo"], W, H, cv.get("anchor", (.5, .5))).convert("RGBA")
im.alpha_composite(gradient(W, H, 40, 245, 0.25)); d = ImageDraw.Draw(im); badge(d, 60, 70, status)
d.text((60, 820), cv.get("headline", "Your next\nchapter starts here"), font=f("Bold", 72), fill=WHITE, spacing=4)
d.text((60, 1010), f"{ADDR}  ·  {CITY}", font=f("Regular", 30), fill=MUTE); stats_row(d, 60, 1060, f("Medium", 32))
d.text((W - 60, 1150), "SWIPE  >>", font=f("Medium", 28), fill=ACC, anchor="ra")
im = im.convert("RGB"); brand_bar(im, H - 120); im.save(f"{O}/carousel-01.jpg", quality=92)
for i, s in enumerate(slides):
    im = Image.new("RGB", (W, H), INK); im.paste(fit(s["photo"], W, 900, s.get("anchor", (.5, .5))), (0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 900, W, 906], fill=ACC); spaced(d, (60, 950), s["kicker"].upper(), f("Bold", 26), ACC, 6)
    d.text((60, 995), s["line"], font=f("Medium", 48), fill=WHITE, spacing=6)
    d.text((W - 60, 66), f"{i + 2:02d} / {N:02d}", font=f("Medium", 24), fill=WHITE, anchor="ra", stroke_width=2, stroke_fill=INK)
    d.text((60, H - 70), f"{A['name']}  ·  {A['brokerage']}  ·  {PHONE}", font=f("Regular", 20), fill=MUTE)
    dots(d, i + 1, H - 110); im.save(f"{O}/carousel-{i + 2:02d}.jpg", quality=92)
# last slide: floor plan (if any) + contact
im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im)
fpc = car.get("floorplan")
if fpc:
    fp = Image.open(os.path.join(S, fpc["file"])).convert("RGB")
    if fpc.get("crop"): fp = fp.crop(tuple(fpc["crop"]))
    fp.thumbnail((W - 80, 760), Image.LANCZOS); im.paste(fp, ((W - fp.width) // 2, 230))
    spaced(d, (60, 70), "THE FLOOR PLAN", f("Bold", 26), INK, 6)
    d.text((60, 110), fpc.get("headline", ""), font=f("Bold", 50), fill=INK)
else:
    im.paste(fit(car["contact_photo"], W, 1020), (0, 0))
d.rectangle([0, 1020, W, H], fill=INK); d.rectangle([0, 1020, W, 1026], fill=ACC)
d.text((60, 1060), "Ready to see it in person?", font=f("Bold", 44), fill=WHITE)
d.text((60, 1125), "Call or text for a private showing", font=f("Regular", 28), fill=MUTE)
spaced(d, (60, 1190), AGENT, f("Bold", 28), WHITE, 3); d.text((60, 1230), f"{BRK}  ·  {LIC}", font=f("Regular", 20), fill=MUTE)
d.text((W - 60, 1196), PHONE, font=f("Bold", 40), fill=ACC, anchor="ra"); dots(d, N - 1, 1290)
im.save(f"{O}/carousel-{N:02d}.jpg", quality=92)

# Reel overlays (1080x1920). Text stays above y=1680 (Instagram UI safe zone).
RW, RH = 1080, 1920
def ov(name, kicker=None, title=None, opening=False):
    o = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); o.alpha_composite(gradient(RW, RH, 0, 210, 0.5)); d = ImageDraw.Draw(o)
    if opening: badge(d, 70, 250, status, 32)
    if kicker: spaced(d, (70, 1300), kicker.upper(), f("Bold", 30), ACC, 6)
    if title: d.text((70, 1348), title, font=f("Bold", 68), fill=WHITE, spacing=6)
    d.text((70, 1640), f"{A['name']}  ·  {PHONE}", font=f("Medium", 28), fill=WHITE, stroke_width=1, stroke_fill=INK)
    o.save(f"{OV}/{name}.png")
ov("plain")
for seg in cfg["reel"]["segments"]:
    if seg.get("overlay") and seg["overlay"] != "plain":
        ov(seg["overlay"], seg.get("kicker"), seg.get("title"), seg.get("opening", False))
o = Image.new("RGBA", (RW, RH), INK + (255,)); d = ImageDraw.Draw(o)
d.rectangle([70, 560, 190, 568], fill=ACC); spaced(d, (70, 610), status, f("Bold", 32), ACC, 6)
d.text((70, 670), L.get("address_two_line", ADDR), font=f("Bold", 78), fill=WHITE, spacing=6)
d.text((70, 880), CITY, font=f("Light", 44), fill=WHITE); stats_row(d, 70, 970, f("Medium", 36))
d.line([70, 1080, RW - 70, 1080], fill=(70, 70, 70), width=2)
d.text((70, 1130), "Call or text for a private showing", font=f("Regular", 34), fill=MUTE)
d.text((70, 1190), PHONE, font=f("Bold", 76), fill=ACC); spaced(d, (70, 1320), AGENT, f("Bold", 36), WHITE, 4)
d.text((70, 1374), f"{BRK}  ·  {LIC}", font=f("Regular", 26), fill=MUTE); o.convert("RGB").save(f"{OV}/end.png")
print("rendered:", sorted(os.listdir(O)))
```

## Script: build_reel.py

```python
#!/usr/bin/env python3
"""Build out/reel.mp4 (1080x1920, 30fps, silent AAC track) from kit.json reel.segments + ov/*.png.
Segment types: {"type":"video","start":0.5,"dur":4,"overlay":"o1"} uses reel.video;
{"type":"photo","photo":"04-living-room.jpg","dur":3,"overlay":"o3","dir":1}; the end card is added automatically."""
import json, os, subprocess, sys
cfg = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
S = os.path.join(base, cfg.get("src_dir", "src")); OV = os.path.join(base, "ov"); T = os.path.join(base, "reel"); O = os.path.join(base, "out")
os.makedirs(T, exist_ok=True)
V = ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-an"]
def run(a): subprocess.run(["ffmpeg", "-y", "-v", "error"] + a, check=True)
parts = []
for i, s in enumerate(cfg["reel"]["segments"]):
    out = os.path.join(T, f"s{i:02d}.mp4"); dur = s["dur"]; fade = f"fade=t=in:st=0:d=0.3,fade=t=out:st={dur - 0.3}:d=0.3"
    ovp = os.path.join(OV, (s.get("overlay") or "plain") + ".png")
    if s["type"] == "video":
        run(["-ss", str(s["start"]), "-t", str(dur), "-i", os.path.join(S, cfg["reel"]["video"]), "-i", ovp, "-filter_complex",
             f"[0:v]scale=-2:1920,crop=1080:1920:(iw-1080)/2:0,setsar=1[b];[b][1:v]overlay,{fade}"] + V + [out])
    else:
        x = f"(iw-1080)*t/{dur}" if s.get("dir", 1) == 1 else f"(iw-1080)*(1-t/{dur})"
        run(["-loop", "1", "-framerate", "30", "-t", str(dur), "-i", os.path.join(S, s["photo"]), "-i", ovp, "-filter_complex",
             f"[0:v]scale=-2:2016,crop=1080:1920:'{x}':48,setsar=1[b];[b][1:v]overlay,{fade}"] + V + [out])
    parts.append(out)
end = os.path.join(T, "zz-end.mp4")
run(["-loop", "1", "-framerate", "30", "-t", "4", "-i", os.path.join(OV, "end.png"), "-vf", "fade=t=in:st=0:d=0.4"] + V + [end]); parts.append(end)
lst = os.path.join(T, "list.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
run(["-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "copy", "-c:a", "aac",
     "-shortest", "-movflags", "+faststart", os.path.join(O, "reel.mp4")])
run(["-ss", "1.5", "-i", os.path.join(O, "reel.mp4"), "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "4", os.path.join(O, "reel-poster.jpg")])
print("reel ok")
```

## Script: build_page.py

```python
#!/usr/bin/env python3
"""Build site/ (index.html + media + robots.txt) for here.now from kit.json and out/.
kit.json needs: agent, listing, captions {post1, post2, carousel, reel}, page {slug, logo_header, logo_footer}.
Logos are optional file names inside src_dir (SVG or PNG); missing logos fall back to a type wordmark."""
import json, os, shutil, sys, html
from PIL import Image
cfg = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
S = os.path.join(base, cfg.get("src_dir", "src")); O = os.path.join(base, "out"); SITE = os.path.join(base, "site")
shutil.rmtree(SITE, ignore_errors=True); os.makedirs(f"{SITE}/media/prev")
A, L, CAP, PG = cfg["agent"], cfg["listing"], cfg["captions"], cfg.get("page", {})
e = html.escape
slug = PG["slug"]; status = L.get("status", "JUST LISTED"); post1 = f"post-1-{status.lower().replace(' ', '-')}.jpg"
car = sorted(f for f in os.listdir(O) if f.startswith("carousel-") and f.endswith(".jpg"))
dl = lambda f: f"{slug}-{f}"            # download filenames carry the listing slug
for f in [post1, "post-2-inside.jpg", "reel.mp4", "reel-poster.jpg"] + car:
    shutil.copy(os.path.join(O, f), f"{SITE}/media/{f}")
for f in [post1, "post-2-inside.jpg"] + car:
    im = Image.open(os.path.join(O, f)); im.thumbnail((720, 900)); im.save(f"{SITE}/media/prev/{f}", quality=82)
def logo(key, cls):
    fn = PG.get(key)
    if fn and os.path.exists(os.path.join(S, fn)):
        shutil.copy(os.path.join(S, fn), f"{SITE}/media/{fn}"); return f'<img class="{cls}" src="media/{e(fn)}" alt="Forever Homes Media">'
    return f'<span class="{cls} wordmark">Forever Homes Media</span>'
open(f"{SITE}/robots.txt", "w").write("User-agent: *\nDisallow: /\n")

def card(eyebrow, title, meta, img, capkey, btns, extra_cls=""):
    return f'''<article class="card {extra_cls}">
  <div>{img}</div>
  <div class="info"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2><p class="meta">{meta}</p>
    <p class="cap-label">Caption</p><div class="cap" id="{capkey}">{e(CAP[capkey])}</div>
    <div class="btns">{btns}<button class="btn btn--dark" type="button" data-copy="{capkey}">Copy Caption</button></div>
    <p class="status" aria-live="polite"></p></div></article>'''
a = lambda f, label, cls="btn": f'<a class="{cls}" href="media/{f}" download="{dl(f)}" rel="nofollow">{label}</a>'
specs = " · ".join(L["stats"] + [x.upper() for x in L.get("features", [])[:2]])
n = len(car)
thumbs = "".join(f'<button type="button" aria-label="Slide {i+1}"><img src="media/prev/{c}" alt=""></button>' for i, c in enumerate(car))
cards = [
  card("Post 1", e(status.title()), "Single image · 1080 × 1350 JPG",
       f'<div class="media"><img src="media/prev/{post1}" alt="{e(status.title())} post"></div>', "post1", a(post1, "Download Image")),
  card("Post 2", "Take a Look Inside", "Single image · 1080 × 1350 JPG",
       '<div class="media"><img src="media/prev/post-2-inside.jpg" alt="Grid of four interior photos"></div>', "post2", a("post-2-inside.jpg", "Download Image")),
  card("Carousel", "Room-by-Room Tour", f"{n} slides · 1080 × 1350 JPG · upload in order, 01 to {n:02d}",
       f'''<div class="media"><img id="carImg" src="media/prev/{car[0]}" alt="Carousel slide 1 of {n}">
       <div class="car-nav"><button type="button" id="prev">‹ Prev</button><span id="count">1 / {n}</span><button type="button" id="next">Next ›</button></div></div>
       <div class="thumbs" id="thumbs">{thumbs}</div>''', "carousel",
       f'<a class="btn" id="dlSlide" href="media/{car[0]}" download="{dl(car[0])}" rel="nofollow">Download This Slide</a>'),
  card("Reel", f"{e(status.title())} Video Reel", "1080 × 1920 MP4 · drone footage and photo tour · no music track",
       '<div class="media"><video src="media/reel.mp4" poster="media/reel-poster.jpg" controls playsinline muted preload="metadata"></video></div>',
       "reel", a("reel.mp4", "Download Video"), "reel"),
]
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="googlebot" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<title>{e(L["address"])} Social Media Sneak Peek</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,500;0,600;0,700;1,500&family=Lato:wght@300;400;700&display=swap">
<style>
:root{{--charcoal:#231F20;--white:#FFFFFF;--linen:#F6F1EA;--mist:#E3F4F7;--teal:#28ACC3;--lagoon:#13707F;--clay:#D9734E;--clay-aa:#B74E27;--stone:#6F6A67;
--overlay:rgba(35,31,32,.65);--display:"Crimson Pro",Georgia,serif;--body:Lato,Arial,sans-serif}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--linen);color:var(--charcoal);font:16px/1.65 var(--body)}}
.in{{max-width:1200px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
:focus-visible{{outline:2px solid var(--lagoon);outline-offset:2px}}
.head{{background:var(--white);box-shadow:0 0 20px 0 rgba(0,0,0,.1)}}.head .in{{display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap;padding-block:14px}}
.logo-h{{width:220px;height:auto;display:block}}.logo-f{{width:150px;height:auto;display:block}}
.wordmark{{font-family:var(--display);font-weight:600;font-size:26px;width:auto}}.logo-f.wordmark{{color:var(--white)}}
.prep{{text-align:right;font-size:14px;line-height:1.3;color:var(--stone)}}.prep strong{{display:block;font-family:var(--display);font-size:20px;font-weight:600;color:var(--charcoal)}}
.eyebrow{{font-size:13px;line-height:1.2;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--lagoon);margin:0}}
h1,h2{{font-family:var(--display);margin:0;text-wrap:balance}}h1{{font-size:clamp(34px,5vw,44px);line-height:1.1;font-weight:600}}h2{{font-size:28px;line-height:1.2;font-weight:500}}
.rule{{width:60px;height:2px;background:var(--teal);border:0;margin:0}}
.intro .in{{display:grid;gap:15px;padding-block:60px 40px}}.specs{{font-size:15px;letter-spacing:.04em;color:var(--stone);margin:0}}
.lead{{font-size:18px;line-height:1.6;max-width:680px;margin:0}}
main .in{{display:grid;gap:30px;padding-block:0 100px}}
.card{{background:var(--white);border-radius:5px;padding:30px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;align-items:start}}
.card.reel{{grid-template-columns:minmax(0,340px) minmax(0,1fr)}}@media(max-width:780px){{.card,.card.reel{{grid-template-columns:minmax(0,1fr);padding:15px}}}}
.media{{position:relative;border-radius:3px;overflow:hidden;background:var(--charcoal)}}.media img,.media video{{display:block;width:100%;height:auto}}
.info{{display:grid;gap:15px;min-width:0}}.meta{{font-size:13px;color:var(--stone);margin:0}}
.cap-label{{font-size:12px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--stone);margin:0 0 -8px}}
.cap{{background:var(--mist);border-radius:3px;padding:15px;white-space:pre-wrap;font-size:14px;line-height:1.6;overflow-wrap:anywhere}}
.btns{{display:flex;flex-wrap:wrap;gap:10px}}
.btn{{display:inline-flex;align-items:center;font:700 15px/1 var(--body);letter-spacing:.02em;padding:12px 15px;border-radius:3px;border:1px solid var(--lagoon);background:var(--lagoon);color:var(--white);text-decoration:none;cursor:pointer;transition:background-color .3s}}
.btn:hover{{background:var(--charcoal);border-color:var(--charcoal)}}.btn--dark{{background:var(--charcoal);border-color:var(--charcoal)}}.btn--dark:hover{{background:var(--lagoon);border-color:var(--lagoon)}}
.btn--cta{{background:var(--clay);border-color:var(--clay);color:var(--charcoal);padding:15px 20px;font-size:16px}}.btn--cta:hover{{background:var(--clay-aa);border-color:var(--clay-aa);color:var(--white)}}
.status{{font-size:13px;color:var(--stone);min-height:1.3em;margin:0}}
.car-nav{{position:absolute;inset:auto 0 0 0;display:flex;justify-content:space-between;align-items:center;padding:10px;background:var(--overlay);color:var(--white);font-size:14px}}
.car-nav button{{font:700 14px var(--body);padding:8px 12px;border-radius:3px;background:transparent;color:var(--white);border:1px solid var(--white);cursor:pointer}}
.thumbs{{display:grid;grid-template-columns:repeat({min(n,10)},minmax(0,1fr));gap:5px;margin-top:10px}}.thumbs button{{padding:0;border:2px solid transparent;border-radius:3px;overflow:hidden;background:none;cursor:pointer}}
.thumbs button[aria-current=true]{{border-color:var(--teal)}}.thumbs img{{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}}
.foot{{background:var(--charcoal);color:var(--white)}}.foot .in{{display:flex;flex-wrap:wrap;gap:30px;align-items:center;justify-content:space-between;padding-block:50px}}
.foot p{{margin:0;font-size:14px;color:var(--mist)}}.foot .h{{font-family:var(--display);font-size:24px;font-weight:600;color:var(--white)}}.foot-copy{{display:grid;gap:10px;max-width:520px}}
.copy{{background:var(--charcoal);color:var(--mist);border-top:1px solid #4A4445;text-align:center;font-size:13px;padding:15px}}
@media(prefers-reduced-motion:reduce){{.btn{{transition:none}}}}
</style></head><body>
<header class="head"><div class="in">{logo("logo_header","logo-h")}
<div class="prep">Prepared for<strong>{e(A["name"])}</strong>{e(A["brokerage"])}</div></div></header>
<section class="intro"><div class="in">
<p class="eyebrow">Social Media Package Sneak Peek</p><h1>{e(L["address"])}</h1><hr class="rule">
<p class="specs">{e(specs)} · {e(L["city"].upper())}</p>
<p class="lead">{e(PG.get("lead", "Here's a look at the social media package we built from your listing media. Preview each piece, copy the caption and download the files for Instagram and Facebook. Every post carries your branding and contact details, so they're ready to share."))}</p>
</div></section>
<main><div class="in">{"".join(cards)}</div></main>
<footer><div class="foot"><div class="in">{logo("logo_footer","logo-f")}
<div class="foot-copy"><p class="h">Give Your Next Listing More to Show</p>
<p>{e(PG.get("credit", "HDR photography, drone video and floor plan for this listing by Forever Homes Media."))}</p>
<p>(760) 275-0839 · barbara@foreverhomesmedia.com · Mon - Sat: 8AM - 7PM</p></div>
<a class="btn btn--cta" href="https://foreverhomesmedia.com" target="_blank" rel="nofollow noopener noreferrer">Book a Shoot</a></div></div>
<div class="copy">Forever Homes Media © All Rights Reserved - 2026</div></footer>
<script>
const slides={json.dumps(car)},slug={json.dumps(slug)};let i=0;
const img=document.getElementById('carImg'),cnt=document.getElementById('count'),th=[...document.querySelectorAll('#thumbs button')],dls=document.getElementById('dlSlide');
function show(k){{i=(k+slides.length)%slides.length;img.src='media/prev/'+slides[i];img.alt='Carousel slide '+(i+1)+' of '+slides.length;cnt.textContent=(i+1)+' / '+slides.length;
th.forEach((b,j)=>b.setAttribute('aria-current',j===i));dls.href='media/'+slides[i];dls.setAttribute('download',slug+'-'+slides[i]);}}
th.forEach((b,j)=>b.onclick=()=>show(j));document.getElementById('prev').onclick=()=>show(i-1);document.getElementById('next').onclick=()=>show(i+1);show(0);
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{{const el=document.getElementById(b.dataset.copy),st=b.closest('.info').querySelector('.status');
const sel=()=>{{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);st.textContent='Caption selected. Press Ctrl/Cmd + C to copy.';}};
try{{navigator.clipboard.writeText(el.textContent).then(()=>st.textContent='Caption copied.',sel);}}catch(_){{sel();}}}}));
</script></body></html>'''
open(f"{SITE}/index.html", "w").write(page)
print("site ok:", sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(SITE) for f in fs) // 1024, "KB")
```