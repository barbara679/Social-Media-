---
name: "social-kit-full-package"
description: "Full version social media kit: build the full listing social media package (5 posts, 2 carousels, 3 cinematic Higgsfield reels with Epidemic Sound music cut on the beat, in the agent's branding) and publish its FHM-branded page to social.foreverhomesmedia.com with noindex/nofollow."
---

# Social Media Full Version (full package)

This is the **full version** of the listing social media kit (the complete package). Turn one listing's media folder into a full social kit in the **agent's** branding, plus a preview and download page in **Forever Homes Media** branding, then publish the page to here.now at `https://social.foreverhomesmedia.com/<slug>/`, hidden from search engines. Use the `social-kit-sneak-peek` skill instead when the user wants only the short sample (2 posts, 1 carousel, 1 reel).

Deliverables (posts and slides 1080 × 1350, reels 1080 × 1920 with music):
- **Post 1, Status** (default "JUST LISTED"): hero photo, address, specs
- **Post 2, Take a Look Inside**: 2 × 2 grid of interiors
- **Post 3, Feature Spotlight**: one standout room, full bleed
- **Post 4, The Details**: photo on top, 4 highlight bullets
- **Post 5, Showing call to action**: "PRIVATE SHOWINGS", or "OPEN HOUSE" when a date and time are known
- **Carousel 1, Room-by-Room Tour** (`rooms` style): cover, 6 to 8 rooms in walk-through order, floor plan + contact slide
- **Carousel 2, Top Features** (`numbered` style): cover, 4 to 6 numbered features, contact slide
- **Reel 1, Cinematic Tour** (about 25 to 30 s), **Reel 2, Quick Teaser** (10 to 12 s), **Reel 3, Top Features** (about 18 to 22 s): Higgsfield image-to-video shots, Epidemic Sound music, every cut on the beat, varied cinematic transitions, agent logo and headshot fixed on screen
- 10 captions, the preview page with a "Download the Full Kit" zip, and the files saved in a `Social Media Kit` folder beside the listing media

Every piece carries the agent's headshot and logo when they're in the property folder: the brand bar on posts and carousel covers, a small logo on inner slides, headshot + logo on contact slides, and in the reels a fixed logo (top right), a headshot + name/phone tag (bottom left), and a large headshot + logo on the end card.

## 0. Start: ask, then check what's missing

1. **Ask which property** with AskUserQuestion, unless the user already named it. The listing folders are on the Extreme SSD (`/Volumes/Extreme SSD/<street number> <street name>`; request folder access if it isn't connected). Offer the 3 most recently changed folders that don't have a `Social Media Kit` folder yet; the user can type any other.
2. **Ask whether to add the agent's website for branding** (same AskUserQuestion call): "Yes, I'll paste the link" / "No, use the headshot and logo only". Skip the question if the user already gave a URL.
3. **Check the folder and remind the user of anything missing**, in one short message, before any paid generation. Look for:
   - Agent **headshot** and **logo** (the user drops them in the property folder root, often with generic names like `pp_123.jpg.png` or `123.jpg.png`: stage them and Read them to tell which is which, then copy them as `headshot.png` and `logo.png` into `src/`)
   - Edited photos in `HDR FINAL` (at least about 15), the floor plan in `FLOOR PLAN`, a twilight in `ITWILIGHT` (an empty folder is common: say the hero will be a daytime or aerial shot), drone video in `VIDEO RAW`/`Video`
   - Price, open house date and time, beds, baths and square footage (Spiro usually has these, step 1)
   Keep going with what's there. Never block on a missing price or open house; state the fallback (no price, Post 5 = Private Showings). If the headshot or logo is missing, ask whether to wait for it or set the name in type.

## 1. Property info from Spiro

Open `https://admin.spiro.media/dashboard` in the built-in browser (Claude in Chrome if the built-in browser is unavailable). It's normally already signed in; if it shows a sign-in page, ask the user to sign in in the browser pane, and never type a password. Go to **Listings** (`/listing/filters/...`), clear the filter chip if the count looks too small (the default filter can hide older listings), search the street number or name, and open the listing. Read with `get_page_text`: full address with suffix, city and ZIP, beds, baths, square footage, price, open house, and the agent's name, phone, email and brokerage. Spiro data is from the order; if it disagrees with the floor plan or the agent's site, say which you used. Don't change anything in Spiro.

## 2. Branding

- **Headshot and logo** come from the property folder (step 0). Set `agent.headshot` and `agent.logo` in kit.json. If the headshot's face isn't in the top-center square, set `agent.headshot_box` `[left, top, right, bottom]` in source pixels. **Always use the logo on a transparent background, never on a white or colored box** (Barbara: it's seamless). Look for a transparent PNG/WebP first: the agent's FHM page (`social.foreverhomesmedia.com/<first>-<last>-listings/media/logo.png`), the property folder, then the agent's website (header logo, often an SVG or PNG on the site's image CDN). A logo with a solid background is knocked out automatically by `logo()`; check the result, and if lettering disappeared, ask the user for a transparent file. Never redraw a logo.
- **Website (if given):** WebFetch it for name, brokerage, license number (if missing, look it up on the CA DRE site), phone, the main dark and accent colors (meta theme-color, buttons, the brokerage's known colors), font feel and tone. Many agent sites are brokerage templates; use the brokerage colors.
- **No website:** take the colors from the logo (its main dark and accent) and the details from Spiro.
- Poppins is installed in the cloud workspace at `/usr/share/fonts/truetype/google-fonts/` (check `fc-list` for others). Never redraw a logo.
- **California ads** carry the agent's name, brokerage and license number: every piece does. **Fair housing:** describe the property, not the people.

## 3. Pick the best photos (on the user's computer)

Skip `._*`, `.DS_Store`, CR3/DNG. With `device_bash`, write a numbered contact sheet of every image in `HDR FINAL` (and `ITWILIGHT`) into `<listing>/Social Media Kit/photo-index.jpg` (PIL, `im.draft('RGB',(720,480))`, 360 × 240 tiles), stage it and Read it. Prefer edited variants (`-2`, `-3`, `-Edit`, `decluttered_*`, `*_replaced_*`, `twilight*`).

**What "best" means:** straight verticals, bright and evenly exposed, clean and uncluttered, wide enough to read the room, a clear focal point (island, fireplace, view, pool), no people or pets, no reflections of the photographer, no near-duplicates. Rank exteriors: twilight > aerial with the home and setting clearly in frame > front elevation. Rank rooms by buyer impact: kitchen, great room or living room, primary suite, primary bath, outdoor living or pool, views, then everything else. Use the floor plan for the walk-through order and for dimensions.

Picks (spread them so neighboring pieces don't repeat a photo; 14 to 18 distinct photos is typical):
- Post 1 hero: the best exterior. Post 5: a different exterior or aerial.
- Post 2: 4 interiors (living, kitchen, primary bedroom, plus a bath, patio or yard). Post 3: the single strongest room. Post 4: an outdoor or detail photo + 4 short factual highlights.
- Carousel 1: a cover (a different exterior) + 6 to 8 rooms in walk-through order, each with a short factual line. Carousel 2: a cover + 4 to 6 standout features + a closing exterior.
- **Reel start frames:** the 10 to 14 most cinematic photos: depth (a room seen across its length, a doorway into a room), a strong foreground, light from windows, wide exteriors and aerials. Avoid tight corners and busy shots; they animate badly.

On the device, resize the picks to 2400 px on the long side, JPEG q88, named `NN-room.jpg`, into `<listing>/Social Media Kit/web-photos/`, and copy the floor plan there as `floorplan.jpg` (when there are separate floor plans, use the "all floors" one). If there's drone video, transcode one 1080p copy in the foreground in 12-second chunks (background jobs die when a `device_bash` call ends):
```bash
ffmpeg -y -v error -ss $((i*12)) -t 12 -i "<video>" -map 0:v:0 -vf "fps=30,scale=1920:-2" -c:v libx264 -preset veryfast -crf 22 -an $HOME/work/c$i.mp4
# then: printf "file c%d.mp4\n" 0 1 2 ... > l.txt; ffmpeg -f concat -i l.txt -c copy "<listing>/Social Media Kit/web-photos/drone-1080p.mp4"
```
Stage `web-photos/*` into the cloud workspace. Drone footage can be used directly as reel shots (`clip` with a `start`): make a 1-frame-per-5-seconds tile sheet (`fps=1/5,scale=480:-2,tile=4x4`) and Read it to pick smooth reveal moments.

## 4. Render posts and carousels (cloud workspace)

Work in `<scratchpad>/full-kit/<slug>/`: put the staged files, `headshot.png`, `logo.png` and later the music and Higgsfield clips in `src/`, save the three scripts below, and write `kit.json` (example below). `slug` is `<agent-first>-<agent-last>-<street-number>-<street-name>` in kebab case.

```bash
python3 render_kit.py kit.json   # posts, carousels, reel title layers, brand layer, end card
```
`render_kit.py` prints a `WARNING` for any text that runs past its area (including the brand bar next to the logo); shorten it and rerun. Tile the posts and both carousels into one contact image, Read it, and fix crops (`anchor`), the headshot crop, and any text over light rooms that's hard to read.

## 5. Cinematic reels: Higgsfield + Epidemic Sound

### 5a. Plan the shots
For each reel, list the shots in order with their start photo (or a drone moment) and its camera move. Pick moves by what's in the frame: exteriors and aerials get a slow crane up or a slow orbit; long rooms get a slow dolly forward; kitchens a slow push toward the island; bedrooms a slow pull back; patios and pools a low, slow glide forward. **Keep one sideways direction per reel** (all orbits and slides left, or all right): switching left and right looks amateur. Shot lengths come from the music: `beats_per_shot` 4 for the tour (2 to 2.5 s per shot), 2 for the teaser, 6 to 8 for the features reel, and 8 beats for the opening shot.

### 5b. Music (Epidemic Sound)
Pick a different track for each reel with `SearchRecordings` (filter `vocals: false`, a BPM range, and a duration of at least 60000 ms):
- Tour: cinematic, uplifting, elegant (piano, strings, soft build), 90 to 115 BPM
- Teaser: modern, upbeat, punchy, 115 to 128 BPM
- Features: stylish, warm, chill house or modern pop instrumental, 100 to 122 BPM

Read the tags and BPM from the results; note `recording.bpm`. Compute each reel's length: (sum of shot beats + `end_beats`) × 60 / BPM, plus about 1 s for the pickup. Get a version of that length plus 2 s with `EditRecording` (`targetDurationMs`, `downloadAudioFormat: "MP3"`, `skipStems: true`, `maxResults: 1`), poll `PollEditRecordingJob` until COMPLETED, then `DownloadRecordingEdit` and curl the `assetUrl` to `src/music-<reel>.mp3`. If the edit fails, use `DownloadRecording` (FULL, MP3); the builder trims and fades it. Write the track title, artist and Epidemic ID into the kit doc.

### 5c. Shots (Higgsfield)
1. Call `balance`, then preflight one shot with `generate_video` `get_cost: true`. Tell the user the total (shots × cost) and the balance, and **wait for an OK before generating**.
2. Prepare start frames: crop each picked photo to 9:16 at 1080 × 1920 (choose the anchor so the subject stays in frame) into `src/hf-src/NN.jpg`. Pre-cropping keeps the model from inventing the missing sides.
3. Upload them: `media_upload` with `files[]` (up to 20), curl PUT each file to its `upload_url`, then `media_confirm` (`type: "image"`, `media_ids`). Follow Higgsfield's folder rule (call `get_preferences` before the first generation).
4. Generate with `generate_video_batch` (load it with ToolSearch; up to 12 per batch): model `kling3_0`, `mode: "pro"`, `sound: "off"`, `aspect_ratio: "9:16"`, `duration: 5` (use 10 for any shot that's on screen longer than 4 s at its speed), `medias: [{role: "start_image", value: <media_id>}]`. Prompt pattern:
   > Slow, smooth cinematic [camera move] through this exact [room or exterior], as in a luxury real estate film. Keep the architecture, layout, walls, windows, cabinets, fixtures, furniture and finishes exactly as in the photo. Do not add, remove or change any object, room, person, animal, text or light fixture. Steady gimbal motion, natural light, no warping, no cuts.
5. `jobs_wait` in groups of up to 12 (15 s each, repeat until all are terminal), then one `show_generation_by_ids`. curl each result URL to `src/hf-NN.mp4`.
6. **Check every clip for invented features before using it** (AI video can add stairs, rooms, windows or furniture that aren't there, and these are listing ads). Make a strip of frames at 0, 25, 50, 75 and 95 % next to the source photo and Read it. If anything is invented or warped, use only the clean early part (set `start` and fewer `beats`), or regenerate once with the move toned down ("very subtle, slow"). If it's still wrong, use the photo itself as a `photo` shot (slow push-in) instead.

### 5d. Build
```bash
python3 build_reel.py kit.json --plan   # beat grid, cut times and transitions per reel, checks the music is long enough
python3 build_reel.py kit.json          # all reels (or: python3 build_reel.py kit.json teaser)
```
What it does: it finds the beat grid of each track from the Epidemic BPM, puts every cut on a beat, and centers each transition on its cut. Transitions are varied (zoom-in, smooth slide, dissolve, blur whip, smooth up, circle open), with sideways moves following the reel's `direction`, plus a dip to black into the end card. Shots play at 0.85× speed for a slower, cinematic feel, with a gentle contrast and vignette grade. Titles fade in after each transition settles and fade out before the next. The logo and headshot tag stay fixed, and the music fades out under the end card. If a shot needs more footage than its clip has, the script stops and says which shot and how to fix it.

Then grab a frame from the middle of every shot of each reel, tile them, and Read the sheet. Check titles, logo, headshot and the end card, and watch for any shot that looks wrong. Rebuild single reels as needed.

## 6. Captions

Ten captions in the agent's voice, each different: a hook, address, specs, 2 or 3 concrete features matched to the piece, the call to action with the agent's phone, the signature line `Name | Brokerage | DRE# ...`, and 6 or 7 hashtags (#JustListed, #<City>CA, #<City>RealEstate, a region tag, #HomeTour, the brokerage tag; vary one or two per piece). Light emoji are fine. Facts only from Spiro, the photos, the floor plan or the user. Keys in `kit.json` → `captions`: `post1` to `post5`, `carousel-tour`, `carousel-features`, `reel-tour`, `reel-teaser`, `reel-features`.

## 7. Build the preview page

Forever Homes Media branded: Linen page, white cards, Crimson Pro + Lato, Deep Lagoon buttons, one Sunset Clay "Book a Shoot" with a Charcoal label, no white text on Teal or Clay, no emoji or em dashes in page copy. Grouped into Feed Posts, Carousels and Reels, with jump links and a "Download the Full Kit" zip. FHM logos: `FHM-Logo-Horizontal-Light.svg` (header) and `FHM-Logo-Stacked-Dark.svg` (footer) from the project docs under `brand/`, then Google Drive (brand kit folder), copied into `src/`; otherwise the page uses a Crimson Pro wordmark (tell the user).

```bash
python3 build_page.py kit.json   # site/ : index.html, robots.txt, media/ (incl. <slug>-social-kit.zip)
```
No-follow / no-index is required, and `build_page.py` writes all of it: the robots meta (`noindex, nofollow, noarchive, nosnippet, noimageindex`), the googlebot meta, `referrer: no-referrer`, `rel="nofollow"` on every link (Book a Shoot also `noopener noreferrer`), and `robots.txt` with `Disallow: /`. Check them in `site/`. robots.txt only applies at a domain root; under a mounted path the meta tags do the work, so keep both. Render the page in Playwright at 1200 px and 390 px (`NODE_PATH=$(npm root -g)`, Chromium at `/opt/pw-browsers`): no sideways scroll at 390 px, and each carousel viewer pages on its own.

## 8. Publish to here.now

Follow the **herenow-publish** skill. Folder `site/`, path = the kit `slug`. If the path holds this listing's earlier page, replace it and say so; if it's something unrelated, ask first. If the publish fails on size, rebuild the reels at `-crf 20` (edit `ENC` in `build_reel.py`) or drop the zip and its button. After it returns 200, check `curl -s https://social.foreverhomesmedia.com/<slug>/ | grep -c 'noindex, nofollow'` (1 or more). If here.now supports response headers (check https://here.now/openapi.json), also set `X-Robots-Tag: noindex, nofollow`.

## 9. Save and report

- Commit to `<listing>/Social Media Kit/`: the 5 post JPGs, the 3 reels, `carousel-tour/` and `carousel-features/`, `captions.txt`, `music/` (the three tracks) and `higgsfield/` (the clips used). `web-photos/` and `photo-index.jpg` can stay.
- Project doc `kits/<slug>.md`: agent, listing facts (and that they came from Spiro), live link, package (5 posts, 2 carousels, 3 reels), branding (colors, font, headshot crop), music (title, artist, Epidemic ID, BPM per reel), Higgsfield (model, clips, credits used, any regenerated or replaced shots), and open items.
- Reply with the live link on its own line, then at most three short lines: anything assumed (no price, showing vs open house), anything that was missing, and a reminder that the Epidemic tracks are licensed to the FHM account. Ask the user to confirm the plan covers posting on the agent's social accounts. Then ask which property is next.

## kit.json example

```json
{
 "src_dir": "src",
 "fonts": {"dir": "/usr/share/fonts/truetype/google-fonts", "prefix": "Poppins-"},
 "colors": {"ink": "#191919", "accent": "#F5B921", "on_accent": "#191919", "muted": "#BEBEBE"},
 "agent": {"name": "Marlene Frausto", "brokerage": "Realty ONE Group Roads", "phone": "(562) 299-7162", "license": "DRE# 02207701",
   "headshot": "headshot.png", "logo": "logo.png"},
 "listing": {"status": "JUST LISTED", "address": "3500 Buchanan St #131", "address_two_line": "3500 Buchanan St\n#131",
   "city": "Riverside, CA", "stats": ["2 BEDS", "2 BATHS", "1,463 SQ FT"], "features": ["Screened porch", "Koi pond", "Mountain views"]},
 "posts": {
   "hero": {"photo": "01-twilight-aerial.jpg"},
   "grid": {"headline": "Bright, open & move-in ready", "tiles": [
     {"photo": "04-living-room.jpg", "label": "Living room"}, {"photo": "05-kitchen.jpg", "label": "Kitchen"},
     {"photo": "08-primary-bedroom.jpg", "label": "Primary suite"}, {"photo": "10-porch.jpg", "label": "Covered porch"}]},
   "spotlight": {"photo": "05-kitchen.jpg", "kicker": "The kitchen", "headline": "Made for slow\nSunday mornings", "line": "Granite counters and a breakfast bar"},
   "details": {"photo": "11-yard.jpg", "headline": "What makes it special", "points": ["Screened back porch", "Backyard koi pond", "Mountain views", "Single-level living"]},
   "showing": {"photo": "02-front.jpg", "badge": "PRIVATE SHOWINGS", "headline": "Schedule your\nprivate tour"}},
 "carousels": [
   {"id": "tour", "title": "Room-by-Room Tour", "style": "rooms",
    "cover": {"photo": "03-front-aerial.jpg", "headline": "Your next\nchapter starts here"},
    "slides": [{"photo": "04-living-room.jpg", "kicker": "Living room", "line": "20'10\" x 23'4\" of light\nand open space", "anchor": [0.5, 0.5]}],
    "floorplan": {"file": "floorplan.jpg", "crop": [200, 60, 3800, 2420], "headline": "1,463 sq ft, all on one level"}},
   {"id": "features", "title": "Top 5 Features", "style": "numbered",
    "cover": {"photo": "12-view.jpg", "badge": "TOP 5 FEATURES", "headline": "5 things we love\nabout this home"},
    "slides": [{"photo": "13-koi-pond.jpg", "kicker": "Backyard koi pond", "line": "A quiet spot to unwind"}],
    "contact_photo": "02-front.jpg"}],
 "reels": [
   {"id": "tour", "title": "Cinematic Home Tour", "desc": "cinematic tour", "music": "music-tour.mp3", "bpm": 104,
    "music_credit": "Epidemic Sound: <title> by <artist>", "beats_per_shot": 4, "end_beats": 8, "direction": "left", "shots": [
     {"clip": "hf-01.mp4", "beats": 8, "opening": true, "kicker": "Riverside, CA", "title": "3500 Buchanan St\n#131"},
     {"clip": "hf-02.mp4", "kicker": "Living room", "title": "Open & full\nof light"},
     {"clip": "hf-03.mp4"},
     {"clip": "drone-1080p.mp4", "start": 25, "speed": 1.0},
     {"photo": "05-kitchen.jpg", "kicker": "Kitchen", "title": "Made for\nmornings"}]},
   {"id": "teaser", "title": "Quick Teaser", "desc": "fast-cut preview", "music": "music-teaser.mp3", "bpm": 124,
    "beats_per_shot": 2, "end_beats": 4, "shots": [
     {"clip": "hf-01.mp4", "beats": 4, "opening": true, "kicker": "Just listed", "title": "Riverside, CA"},
     {"clip": "hf-05.mp4", "speed": 1.0}, {"clip": "hf-06.mp4", "speed": 1.0}, {"clip": "hf-07.mp4", "speed": 1.0}]},
   {"id": "features", "title": "Top Features", "desc": "three standout features", "music": "music-features.mp3", "bpm": 112,
    "beats_per_shot": 8, "end_beats": 8, "direction": "right", "transitions": ["zoomin", "smoothright", "dissolve"], "shots": [
     {"clip": "hf-08.mp4", "beats": 4, "opening": true, "kicker": "3 reasons to love", "title": "3500 Buchanan St"},
     {"clip": "hf-09.mp4", "kicker": "No. 1", "title": "Backyard\nkoi pond"},
     {"clip": "hf-10.mp4", "kicker": "No. 2", "title": "Mountain\nviews"},
     {"clip": "hf-11.mp4", "kicker": "No. 3", "title": "Screened\nporch"}]}],
 "captions": {"post1": "...", "post2": "...", "post3": "...", "post4": "...", "post5": "...",
   "carousel-tour": "...", "carousel-features": "...", "reel-tour": "...", "reel-teaser": "...", "reel-features": "..."},
 "page": {"slug": "marlene-frausto-3500-buchanan", "logo_header": "FHM-Logo-Horizontal-Light.svg", "logo_footer": "FHM-Logo-Stacked-Dark.svg"}
}
```
Notes:
- Open house: `posts.showing` = `{"badge": "OPEN HOUSE", "headline": "Saturday\nNov 14", "line": "1 PM - 4 PM  ·  <address>", "title": "Open House"}`. Never invent a date.
- `rooms` slide `line`s: 2 lines of about 28 characters. `numbered` slide `kicker`s: one line of about 24 characters. Post 4 `points`: under about 30 characters.
- No floor plan: drop `floorplan` and set the tour carousel's `contact_photo`.
- Reel shot keys: `clip` or `photo`, `start` (default 0.2 s), `speed` (default 0.85; use 1.0 for fast teaser cuts and for drone footage), `beats`, and `kicker`/`title`/`opening` for a title. Reel keys: `transitions` is `"auto"` (default) or one xfade name per cut between shots; `end_transition` (default `fadeblack`); `grade` (default true); `first_beat` (seconds) overrides the beat detection if a cut feels early or late.
- Seconds a shot needs from its clip ≈ `start` + (beats × 60 / BPM + 0.6) × `speed`. Keep it under the clip length; at 0.85 speed a 5 s clip covers about 8 beats at 110 BPM.

## Script: render_kit.py

```python
#!/usr/bin/env python3
"""Render 5 feed posts, 2 carousels and the reel layers (brand layer, shot titles, end card) from kit.json.
Usage: python3 render_kit.py kit.json   (paths in kit.json are relative to its folder)"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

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
ADDR = L["address"]; CITY = L["city"]; STATS = L["stats"]; status = L.get("status", "JUST LISTED")
WARN = []

def fit(p, w, h, anc=(0.5, 0.5)):
    return ImageOps.fit(Image.open(os.path.join(S, p)).convert("RGB"), (w, h), Image.LANCZOS, centering=tuple(anc))
def tw(d, t, fn): b = d.textbbox((0, 0), t, font=fn); return b[2] - b[0]
def mtext(d, xy, t, fn, fill, spacing=6, limit=None, name=""):
    """Draw (multi-line) text, return its bottom y, and record overflow past `limit` or the right edge."""
    d.multiline_text(xy, t, font=fn, fill=fill, spacing=spacing); b = d.multiline_textbbox(xy, t, font=fn, spacing=spacing)
    if (limit and b[3] > limit) or b[2] > d.im.size[0] - 50: WARN.append(f"{name}: text runs past its area -> shorten '{t[:30]}'")
    return b[3]
def text(d, xy, t, fn, fill, right=None, name="", **kw):
    """Single-line d.text that records a warning when the line runs past `right` (default: 50 px from the edge)."""
    d.text(xy, t, font=fn, fill=fill, **kw); b = d.textbbox(xy, t, font=fn, anchor=kw.get("anchor"))
    if b[2] > (right or d.im.size[0] - 50) or b[0] < 0: WARN.append(f"{name or 'text'}: runs past its area -> shorten '{t[:30]}'")
def spaced(d, xy, t, fn, fill, sp=4, anchor="l", right=None):
    x, y = xy; total = sum(tw(d, c, fn) for c in t) + sp * (len(t) - 1)
    if anchor == "c": x -= total / 2
    if x + total > (right or d.im.size[0] - 50): WARN.append(f"spaced text runs past its area -> shorten '{t[:30]}'")
    for c in t: d.text((x, y), c, font=fn, fill=fill); x += tw(d, c, fn) + sp
def gradient(w, h, top=0, bottom=230, start=0.0):
    g = Image.new("L", (1, h))
    for y in range(h):
        t = max(0, (y / h - start) / (1 - start)); g.putpixel((0, y), int(top + (bottom - top) * (t ** 1.4)))
    blk = Image.new("RGBA", (w, h), INK + (0,)); blk.putalpha(g.resize((w, h))); return blk
def badge(d, x, y, text, size=30):
    fn = f("Bold", size); w = sum(tw(d, c, fn) for c in text) + 4 * (len(text) - 1) + 64
    d.rectangle([x, y, x + w, y + size + 34], fill=ACC); spaced(d, (x + w / 2, y + 12), text, fn, ON_ACC, 4, "c")
# Agent headshot (circle with an accent ring) and logo, both optional files in src/ (agent.headshot, agent.logo).
def _load(key):
    p = A.get(key)
    if not p: return None
    if not os.path.exists(os.path.join(S, p)): raise SystemExit(f"agent.{key} file not found in src/: {p}")
    return Image.open(os.path.join(S, p))
HEAD = _load("headshot"); LOGO = _load("logo")
def headshot(size, ring=None):
    """Circle crop. agent.headshot_box [l,t,r,b] picks the face; otherwise a square from the top-center."""
    im = HEAD.convert("RGBA")
    if A.get("headshot_box"): im = im.crop(tuple(A["headshot_box"]))
    else: im = ImageOps.fit(im, (min(im.size),) * 2, Image.LANCZOS, centering=(0.5, 0.2))
    bg = Image.new("RGBA", im.size, hx(A.get("headshot_bg", "#E6E6E6")) + (255,)); bg.alpha_composite(im)
    im = bg.resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size * 4, size * 4), 0); ImageDraw.Draw(m).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0)); out.paste(im, (0, 0), m.resize((size, size), Image.LANCZOS))
    r = ring if ring is not None else max(3, size // 30)
    ImageDraw.Draw(out).ellipse([r // 2, r // 2, size - 1 - r // 2, size - 1 - r // 2], outline=ACC, width=r)
    return out
def _knockout(im):
    """Solid-background logo -> transparent: pixels close to the corner color fade out (soft edge), then trim.
    Check the result; if lettering in the background color vanished, get a transparent logo instead."""
    im = im.convert("RGBA"); px = im.load(); w, h = im.size
    cs = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    bg = tuple(sorted(c[k] for c in cs)[1] for k in range(3))
    r, g, b, a = im.split()
    import math
    def dist(p): return math.sqrt(sum((p[k] - bg[k]) ** 2 for k in range(3)))
    data = [min(a0, max(0, min(255, int((dist(p) - 18) * 6)))) for p, a0 in zip(im.convert("RGB").getdata(), a.getdata())]
    a2 = Image.new("L", im.size); a2.putdata(data); im.putalpha(a2)
    return im.crop(a2.point(lambda v: 255 if v > 20 else 0).getbbox() or (0, 0, w, h))
def logo(maxw, maxh, on_dark=True):
    """Logo scaled into a maxw x maxh box, always on a transparent background, never on a box (Barbara, Dec 2026:
    "always better to have the transparent background on the logo so it's seamless"). A logo with a solid
    background has that background knocked out automatically. A soft shadow and faint light halo keep thin or
    gray lettering readable on photos and on the dark brand bar."""
    im = LOGO.convert("RGBA")
    if im.getextrema()[3][0] >= 250: im = _knockout(im)
    else: im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    pad = 10; im.thumbnail((maxw - 2 * pad, maxh - 2 * pad), Image.LANCZOS)
    c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", c.size, 0); m.paste(im.getchannel("A"), (pad, pad))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.55)))
    halo = Image.new("RGBA", c.size, (255, 255, 255, 0))
    halo.putalpha(m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: int(v * (0.5 if on_dark else 0.2))))
    c.alpha_composite(sh, (1, 2)); c.alpha_composite(halo); c.alpha_composite(im, (pad, pad))
    return c
def paste(im, layer, xy):
    if im.mode == "RGBA": im.alpha_composite(layer, (int(xy[0]), int(xy[1])))
    else: im.paste(layer, (int(xy[0]), int(xy[1])), layer)
def brand_bar(im, y, h=120):
    """Dark bar: [headshot] NAME · PHONE / BROKERAGE · LIC ................ [logo]"""
    d = ImageDraw.Draw(im); d.rectangle([0, y, im.width, y + h], fill=INK); d.rectangle([0, y, im.width, y + 6], fill=ACC)
    x = 60; right = im.width - 60
    if LOGO: lg = logo(230, 90); paste(im, lg, (im.width - 50 - lg.width, y + 6 + (h - 6 - lg.height) / 2)); right = im.width - 80 - lg.width
    if HEAD: paste(im, headshot(92), (50, y + 17)); x = 162
    if LOGO:   # phone moves next to the name so the logo can own the right side
        spaced(d, (x, y + 26), AGENT, f("Bold", 28), WHITE, 3, right=right); nx = x + sum(tw(d, c, f("Bold", 28)) for c in AGENT) + 3 * len(AGENT)
        text(d, (nx + 18, y + 24), PHONE, f("Bold", 30), ACC, right=right, name="brand bar phone")
    else:
        spaced(d, (x, y + 26), AGENT, f("Bold", 30), WHITE, 3, right=im.width - 330)
        text(d, (im.width - 60, y + 36), PHONE, f("Bold", 32), ACC, anchor="ra", name="brand bar phone")
    text(d, (x, y + 66), f"{BRK}  ·  {LIC}", f("Regular", 20), MUTE, right=right, name="brand bar brokerage")
def stats_row(d, x, y, fn, color=WHITE, gap=26, anchor="l"):
    ws = [tw(d, p, fn) for p in STATS]; total = sum(ws) + gap * 2 * (len(STATS) - 1)
    if anchor == "c": x -= total / 2
    for i, p in enumerate(STATS):
        d.text((x, y), p, font=fn, fill=color); x += ws[i]
        if i < len(STATS) - 1:
            d.ellipse([x + gap - 5, y + fn.size * .55, x + gap + 5, y + fn.size * .55 + 10], fill=ACC); x += gap * 2
def save(im, name): im.convert("RGB").save(f"{O}/{name}.jpg", quality=92)

W, H = 1080, 1350; P = cfg["posts"]; LIMIT = H - 140   # brand bar starts at H-120

# Post 1: status hero
p = P["hero"]; im = fit(p["photo"], W, H, p.get("anchor", (.5, .5))).convert("RGBA")
im.alpha_composite(gradient(W, H, 0, 245, 0.35)); d = ImageDraw.Draw(im); badge(d, 60, 70, status)
text(d, (60, 840), ADDR, f("Bold", 66 if len(ADDR) < 24 else 54), WHITE, name="post1 address")
text(d, (60, 922), CITY, f("Light", 42), WHITE, name="post1 city"); d.rectangle([60, 1000, 160, 1006], fill=ACC)
stats_row(d, 60, 1030, f("Medium", 34))
if L.get("features"): text(d, (60, 1092), "  ·  ".join(L["features"][:3]), f("Regular", 28), MUTE, name="post1 features")
im = im.convert("RGB"); brand_bar(im, H - 120); save(im, f"post-1-{status.lower().replace(' ', '-')}")

# Post 2: 2x2 grid
p = P["grid"]; im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
spaced(d, (60, 60), p.get("kicker", "TAKE A LOOK INSIDE"), f("Bold", 26), ACC, 6)
mtext(d, (60, 100), p["headline"], f("Bold", 54), WHITE, limit=190, name="post2 headline")
g = 12; top = 200; gw = (W - 120 - g) // 2; gh = 430
for i, t in enumerate(p["tiles"][:4]):
    x = 60 + (i % 2) * (gw + g); y = top + (i // 2) * (gh + g)
    ti = fit(t["photo"], gw, gh, t.get("anchor", (.5, .5))).convert("RGBA"); ti.alpha_composite(gradient(gw, gh, 0, 200, 0.6))
    text(ImageDraw.Draw(ti), (22, gh - 58), t["label"], f("Medium", 28), WHITE, right=gw - 10, name="post2 tile label"); im.paste(ti.convert("RGB"), (x, y))
y = top + 2 * gh + g + 34; stats_row(d, W // 2, y, f("Medium", 34), anchor="c")
text(d, (W // 2, y + 58), f"{ADDR}  ·  {CITY}", f("Regular", 26), MUTE, anchor="ma", name="post2 address")
brand_bar(im, H - 120); save(im, "post-2-inside")

# Post 3: feature spotlight (one room, full bleed)
p = P["spotlight"]; im = fit(p["photo"], W, H, p.get("anchor", (.5, .5))).convert("RGBA")
im.alpha_composite(gradient(W, H, 0, 240, 0.4)); d = ImageDraw.Draw(im)
spaced(d, (60, 840), p.get("kicker", "FEATURE SPOTLIGHT").upper(), f("Bold", 28), ACC, 6)
y = mtext(d, (60, 885), p["headline"], f("Bold", 64), WHITE, limit=LIMIT, name="post3 headline")
if p.get("line"): mtext(d, (60, y + 26), p["line"], f("Regular", 30), MUTE, limit=LIMIT, name="post3 line")
im = im.convert("RGB"); brand_bar(im, H - 120); save(im, "post-3-spotlight")

# Post 4: the details (photo on top, checklist below)
p = P["details"]; im = Image.new("RGB", (W, H), INK); im.paste(fit(p["photo"], W, 680, p.get("anchor", (.5, .5))), (0, 0))
d = ImageDraw.Draw(im); d.rectangle([0, 680, W, 686], fill=ACC)
spaced(d, (60, 722), p.get("kicker", "THE DETAILS").upper(), f("Bold", 26), ACC, 6)
mtext(d, (60, 760), p.get("headline", "What makes it special"), f("Bold", 50), WHITE, limit=840, name="post4 headline")
pts = p.get("points") or L.get("features", []); y = 868
for t in pts[:4]:
    d.rectangle([60, y + 16, 76, y + 32], fill=ACC); mtext(d, (100, y), t, f("Medium", 36), WHITE, limit=LIMIT, name="post4 point"); y += 72
im = im.convert("RGB"); brand_bar(im, H - 120); save(im, "post-4-details")

# Post 5: showing / open house call to action
p = P["showing"]; im = fit(p["photo"], W, H, p.get("anchor", (.5, .5))).convert("RGBA")
im.alpha_composite(gradient(W, H, 30, 248, 0.3)); d = ImageDraw.Draw(im); badge(d, 60, 70, p.get("badge", "PRIVATE SHOWINGS"))
y = mtext(d, (60, 760), p.get("headline", "Schedule your\nprivate tour"), f("Bold", 72), WHITE, spacing=4, limit=LIMIT, name="post5 headline")
y = mtext(d, (60, y + 24), p.get("line", f"{ADDR}  ·  {CITY}"), f("Regular", 32), MUTE, limit=LIMIT, name="post5 line")
mtext(d, (60, y + 30), PHONE, f("Bold", 64), ACC, limit=LIMIT, name="post5 phone")
im = im.convert("RGB"); brand_bar(im, H - 120); save(im, "post-5-showing")

# Carousels: style "rooms" (photo top, caption below) or "numbered" (full bleed with big 01, 02 ...)
def carousel(c):
    cid = c["id"]; slides = c["slides"]; N = len(slides) + 2; name = lambda k: f"carousel-{cid}-{k:02d}"
    def dots(d, i, y):
        x0 = W // 2 - (N * 22) // 2
        for k in range(N): d.ellipse([x0 + k * 22, y, x0 + k * 22 + 10, y + 10], fill=ACC if k == i else (110, 110, 110))
    cv = c["cover"]; im = fit(cv["photo"], W, H, cv.get("anchor", (.5, .5))).convert("RGBA")
    im.alpha_composite(gradient(W, H, 40, 245, 0.25)); d = ImageDraw.Draw(im); badge(d, 60, 70, cv.get("badge", status))
    y = mtext(d, (60, 820), cv.get("headline", "Your next\nchapter starts here"), f("Bold", 72), WHITE, spacing=4, limit=1000, name=f"{cid} cover")
    text(d, (60, 1010), f"{ADDR}  ·  {CITY}", f("Regular", 30), MUTE, name=f"{cid} cover address"); stats_row(d, 60, 1060, f("Medium", 32))
    d.text((W - 60, 1150), "SWIPE  >>", font=f("Medium", 28), fill=ACC, anchor="ra")
    im = im.convert("RGB"); brand_bar(im, H - 120); save(im, name(1))
    for i, s in enumerate(slides):
        if c.get("style", "rooms") == "numbered":
            im = fit(s["photo"], W, H, s.get("anchor", (.5, .5))).convert("RGBA"); im.alpha_composite(gradient(W, H, 0, 245, 0.42))
            d = ImageDraw.Draw(im); d.text((60, 820), f"{i + 1:02d}", font=f("Bold", 120), fill=ACC)
            y = mtext(d, (60, 975), s["kicker"], f("Bold", 54), WHITE, limit=1160, name=f"{cid} slide {i + 2}")
            mtext(d, (60, y + 18), s["line"], f("Regular", 32), MUTE, limit=1210, name=f"{cid} slide {i + 2}")
        else:
            im = Image.new("RGB", (W, H), INK); im.paste(fit(s["photo"], W, 900, s.get("anchor", (.5, .5))), (0, 0)); d = ImageDraw.Draw(im)
            d.rectangle([0, 900, W, 906], fill=ACC); spaced(d, (60, 950), s["kicker"].upper(), f("Bold", 26), ACC, 6)
            mtext(d, (60, 995), s["line"], f("Medium", 48), WHITE, limit=1220, name=f"{cid} slide {i + 2}")
        d.text((W - 60, 66), f"{i + 2:02d} / {N:02d}", font=f("Medium", 24), fill=WHITE, anchor="ra", stroke_width=2, stroke_fill=INK)
        text(d, (60, H - 70), f"{A['name']}  ·  {A['brokerage']}  ·  {PHONE}", f("Regular", 20), MUTE, right=W - 200, name="slide footer")
        if LOGO: lg = logo(150, 60); paste(im, lg, (W - 50 - lg.width, H - 40 - lg.height))
        dots(d, i + 1, H - 110); save(im, name(i + 2))
    im = Image.new("RGB", (W, H), WHITE); d = ImageDraw.Draw(im); fpc = c.get("floorplan")
    if fpc:
        fp = Image.open(os.path.join(S, fpc["file"])).convert("RGB")
        if fpc.get("crop"): fp = fp.crop(tuple(fpc["crop"]))
        fp.thumbnail((W - 80, 760), Image.LANCZOS); im.paste(fp, ((W - fp.width) // 2, 230))
        spaced(d, (60, 70), "THE FLOOR PLAN", f("Bold", 26), INK, 6)
        text(d, (60, 110), fpc.get("headline", ""), f("Bold", 50), INK, name="floor plan headline")
    else:
        im.paste(fit(c["contact_photo"], W, 1020, c.get("contact_anchor", (.5, .5))), (0, 0))
    d.rectangle([0, 1020, W, H], fill=INK); d.rectangle([0, 1020, W, 1026], fill=ACC)
    x = 60
    if HEAD: paste(im, headshot(170), (50, 1062)); x = 245
    rgt = W - 60
    if LOGO: lg = logo(200, 80); paste(im, lg, (W - 50 - lg.width, 1050)); rgt = W - 70 - lg.width
    text(d, (x, 1056), c.get("close_headline", "Ready to see it in person?"), f("Bold", 40 if HEAD else 44), WHITE, right=rgt, name="contact headline")
    text(d, (x, 1112), "Call or text for a private showing", f("Regular", 26), MUTE, right=rgt, name="contact line")
    spaced(d, (x, 1160), AGENT, f("Bold", 28), WHITE, 3); text(d, (x, 1200), f"{BRK}  ·  {LIC}", f("Regular", 20), MUTE, name="contact brokerage")
    text(d, (x, 1232), PHONE, f("Bold", 40), ACC, name="contact phone"); dots(d, N - 1, 1300); save(im, name(N))
for c in cfg["carousels"]: carousel(c)

# Reel layers (1080x1920). Text stays above y=1680 (Instagram UI safe zone).
#  ov/brand.png      : fixed layer for the whole reel (logo top right, headshot + name/phone tag bottom left). Never moves.
#  ov/<reel>-<n>.png : per-shot title (kicker + title, own bottom gradient), faded in after each transition settles.
#  ov/end.png        : end card.
RW, RH = 1080, 1920
o = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); g = gradient(RW, 420, 0, 150, 0.0); o.alpha_composite(g, (0, RH - 420)); d = ImageDraw.Draw(o)
tx = 70
if HEAD: o.alpha_composite(headshot(84), (60, 1612)); tx = 160
text(d, (tx, 1626), A["name"], f("SemiBold", 30), WHITE, stroke_width=2, stroke_fill=INK, name="reel tag")
text(d, (tx, 1662), PHONE, f("Medium", 26), ACC, stroke_width=2, stroke_fill=INK, name="reel tag phone")
if LOGO: lg = logo(240, 110); o.alpha_composite(lg, (RW - 50 - lg.width, 120))
o.save(f"{OV}/brand.png")
def title_layer(path, kicker=None, title=None, opening=False):
    o = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); o.alpha_composite(gradient(RW, 760, 0, 170, 0.0), (0, 940)); d = ImageDraw.Draw(o)
    if opening: badge(d, 70, 250, status, 32)
    if kicker: spaced(d, (70, 1290), kicker.upper(), f("Bold", 30), ACC, 6)
    if title: mtext(d, (70, 1338), title, f("Bold", 68), WHITE, limit=1590, name=f"reel title {os.path.basename(path)}")
    o.save(path)
for r in cfg["reels"]:
    for n, s in enumerate(r["shots"]):
        if s.get("title") or s.get("kicker") or s.get("opening"):
            title_layer(f"{OV}/{r['id']}-{n:02d}.png", s.get("kicker"), s.get("title"), s.get("opening", False))
o = Image.new("RGBA", (RW, RH), INK + (255,)); d = ImageDraw.Draw(o); y0 = 560
if HEAD: o.alpha_composite(headshot(300, ring=8), (70, 250)); y0 = 640
if LOGO: lg = logo(330, 180); o.alpha_composite(lg, (RW - 70 - lg.width, 250 + (300 - lg.height) // 2 if HEAD else 300))
d.rectangle([70, y0, 190, y0 + 8], fill=ACC); spaced(d, (70, y0 + 50), status, f("Bold", 32), ACC, 6)
y = mtext(d, (70, y0 + 108), L.get("address_two_line", ADDR), f("Bold", 72), WHITE, limit=1100, name="end card address")
text(d, (70, y + 22), CITY, f("Light", 42), WHITE, name="end card city"); stats_row(d, 70, y + 96, f("Medium", 34))
y += 170; d.line([70, y, RW - 70, y], fill=(70, 70, 70), width=2)
text(d, (70, y + 40), "Call or text for a private showing", f("Regular", 32), MUTE, name="end card line")
text(d, (70, y + 92), PHONE, f("Bold", 72), ACC, name="end card phone"); spaced(d, (70, y + 210), AGENT, f("Bold", 34), WHITE, 4)
text(d, (70, y + 262), f"{BRK}  ·  {LIC}", f("Regular", 26), MUTE, name="end card brokerage")
if y + 300 > 1680: WARN.append("end card runs into the Instagram UI zone -> shorten the address to one line")
o.convert("RGB").save(f"{OV}/end.png")
print("rendered:", len(os.listdir(O)), "images")
for w in WARN: print("WARNING", w)
```

## Script: build_reel.py

```python
#!/usr/bin/env python3
"""Cinematic reels cut on the beat. Builds out/reel-<id>.mp4 + out/reel-<id>-poster.jpg (1080x1920, 30 fps, music)
for every entry in kit.json "reels". Run one reel only: python3 build_reel.py kit.json teaser
Plan only (prints beat grid + cut times, renders nothing): python3 build_reel.py kit.json --plan

Reel keys: music (file in src/), bpm (from Epidemic), beats_per_shot (default 4), end_beats (default 8),
  transitions ("auto" or a list of xfade names, one per cut), direction ("left" or "right": one sideways
  direction per reel), grade (true: gentle contrast + vignette), first_beat (seconds; auto-detected when omitted).
Shot keys: clip (Higgsfield MP4 in src/) or photo (fallback still with a slow push-in), start (s, default 0.2),
  speed (default 0.85 = slow motion), beats (overrides beats_per_shot), kicker / title / opening (title layer)."""
import json, os, subprocess, sys
import numpy as np
args = [a for a in sys.argv[1:] if not a.startswith("--")]; PLAN = "--plan" in sys.argv
cfg = json.load(open(args[0])); base = os.path.dirname(os.path.abspath(args[0])); only = args[1:]
S = os.path.join(base, cfg.get("src_dir", "src")); OV = os.path.join(base, "ov"); O = os.path.join(base, "out"); os.makedirs(O, exist_ok=True)
FPS = 30; ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS)]
def run(a): subprocess.run(["ffmpeg", "-y", "-v", "error", "-nostdin"] + a, check=True, timeout=900)
def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                        capture_output=True, text=True, check=True).stdout)

def first_beat(path, bpm):
    """Phase of the beat grid: the offset (s) in [0, period) whose beat positions carry the most onset energy."""
    sr, hop = 11025, 128
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-t", "40", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(pcm, np.float32); n = len(x) // hop
    e = np.log1p(1000 * (x[:n * hop].reshape(n, hop) ** 2).sum(1)); onset = np.maximum(0, np.diff(e, prepend=e[0]))
    period = 60.0 / bpm; fr = sr / hop; best, bo = -1, 0.0
    for off in np.arange(0, period, 0.005):
        idx = np.round((off + np.arange(0, n / fr - off, period)) * fr).astype(int); idx = idx[idx < n]
        sc = onset[idx].sum() + 0.5 * onset[np.clip(idx + 1, 0, n - 1)].sum()
        if sc > best: best, bo = sc, off
    return float(bo)

AUTO = ["zoomin", "smooth{d}", "dissolve", "hblur", "smoothup", "circleopen", "slide{d}", "fade"]   # fadeblack is kept for the end card
TDUR = {"fadeblack": 0.7, "dissolve": 0.6, "fade": 0.6, "zoomin": 0.5, "hblur": 0.4, "circleopen": 0.6}

for r in cfg["reels"]:
    rid = r["id"]
    if only and rid not in only: continue
    music = os.path.join(S, r["music"]); bpm = float(r["bpm"]); P = 60.0 / bpm
    b0 = r.get("first_beat"); b0 = first_beat(music, bpm) if b0 is None else float(b0)
    shots = r["shots"]; bps = r.get("beats_per_shot", 4)
    # cut i happens on a beat: shot 0 runs from 0 to the first cut, so its length includes the pickup b0
    cuts, t = [], b0
    for s in shots: t += s.get("beats", bps) * P; cuts.append(round(t, 3))
    total = round(cuts[-1] + r.get("end_beats", 8) * P, 3)   # last cut = into the end card
    dirn = r.get("direction", "left"); tl = r.get("transitions", "auto")
    names = [(AUTO[i % len(AUTO)] if tl == "auto" else tl[i]).format(d=dirn) for i in range(len(shots) - 1)]
    names.append(r.get("end_transition", "fadeblack"))
    td = [TDUR.get(n, 0.5) for n in names]
    print(f"[{rid}] {bpm:g} BPM, first beat {b0:.3f} s, cuts {', '.join(f'{c:.2f}' for c in cuts)}, length {total:.2f} s")
    print(f"[{rid}] transitions: {', '.join(names)}")
    if dur(music) < total: sys.exit(f"[{rid}] music is {dur(music):.1f} s but the reel needs {total:.1f} s: make the Epidemic edit longer")
    if PLAN: continue
    T = os.path.join(base, "reel", rid); os.makedirs(T, exist_ok=True)
    bounds = [0.0] + cuts            # shot k spans [bounds[k], bounds[k+1]] on the timeline
    parts = []
    for k, s in enumerate(shots):
        lead = td[k - 1] / 2 if k else 0; tail = td[k] / 2
        L = round(bounds[k + 1] - bounds[k] + lead + tail, 3)   # extra frames overlap the transitions
        out = os.path.join(T, f"s{k:02d}.mp4"); sp = float(s.get("speed", 0.85)); st = float(s.get("start", 0.2))
        grade = "eq=contrast=1.06:saturation=1.08:gamma=0.98,vignette=angle=PI/5" if r.get("grade", True) else "null"
        ttl = os.path.join(OV, f"{rid}-{k:02d}.png"); has_t = os.path.exists(ttl)
        t_in = lead + 0.25; t_out = max(t_in + 0.8, L - tail - 0.55)
        fade_t = f"[1:v]format=rgba,fade=t=in:st={t_in:.2f}:d=0.45:alpha=1,fade=t=out:st={t_out:.2f}:d=0.35:alpha=1[t];[v][t]overlay[o]"
        if "clip" in s:
            src = os.path.join(S, s["clip"]); need = st + L * sp; have = dur(src)
            if need > have + 0.05:
                sys.exit(f"[{rid}] shot {k} needs {need:.2f} s of {s['clip']} (start {st} + {L:.2f} s at speed {sp}) but the clip is {have:.2f} s. "
                         "Lower start, raise speed toward 1.0, or give this shot fewer beats.")
            vin = ["-ss", str(st), "-t", f"{L * sp + 0.2:.3f}", "-i", src]
            chain = (f"[0:v]setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,"
                     f"crop=1080:1920,setsar=1,{grade},trim=duration={L},setpts=PTS-STARTPTS[v]")
        else:   # still photo fallback: slow, smooth push-in (zoompan on an upscaled frame to avoid jitter)
            vin = ["-loop", "1", "-framerate", str(FPS), "-t", str(L), "-i", os.path.join(S, s["photo"])]
            fr = int(L * FPS) + 1
            chain = (f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,"
                     f"zoompan=z='1+0.10*on/{fr}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps={FPS},"
                     f"setsar=1,{grade},trim=duration={L},setpts=PTS-STARTPTS[v]")
        fc = chain + (";" + fade_t if has_t else ";[v]null[o]")
        run(vin + (["-loop", "1", "-i", ttl] if has_t else []) + ["-filter_complex", fc, "-map", "[o]", "-t", str(L), "-an"] + ENC + [out])
        parts.append(out)
    end_l = round(total - cuts[-1] + td[-1] / 2, 3); endp = os.path.join(T, "zz-end.mp4")
    run(["-loop", "1", "-framerate", str(FPS), "-t", str(end_l), "-i", os.path.join(OV, "end.png"), "-vf",
         f"zoompan=z='1+0.03*on/{int(end_l * FPS)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps={FPS},setsar=1", "-an"] + ENC + [endp])
    parts.append(endp)
    # xfade chain: transition k is centred on cut k
    inp = sum([["-i", p] for p in parts], []); fc = []; last = "[0:v]"
    for k, c in enumerate(cuts):
        fc.append(f"{last}[{k + 1}:v]xfade=transition={names[k]}:duration={td[k]}:offset={c - td[k] / 2:.3f}[x{k}]"); last = f"[x{k}]"
    nb = len(parts)   # brand layer stays fixed until the end card, then fades out
    fc.append(f"[{nb}:v]format=rgba,fade=t=out:st={cuts[-1] - td[-1] / 2:.3f}:d={td[-1]:.2f}:alpha=1[b];{last}[b]overlay=shortest=1,"
              f"fade=t=in:st=0:d=0.4,trim=duration={total},setpts=PTS-STARTPTS[vout]")
    fc.append(f"[{nb + 1}:a]atrim=0:{total},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.05,afade=t=out:st={total - 1.6:.3f}:d=1.6,"
              f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
    mp4 = os.path.join(O, f"reel-{rid}.mp4")
    run(inp + ["-loop", "1", "-i", os.path.join(OV, "brand.png"), "-i", music, "-filter_complex", ";".join(fc),
               "-map", "[vout]", "-map", "[aout]"] + ENC + ["-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(total), mp4])
    run(["-ss", f"{min(cuts[0] + 0.6, total - 0.5):.2f}", "-i", mp4, "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "4",
         os.path.join(O, f"reel-{rid}-poster.jpg")])
    print(f"reel-{rid}.mp4 ok, {dur(mp4):.1f} s, {os.path.getsize(mp4) / 1048576:.0f} MB")
```

## Script: build_page.py

```python
#!/usr/bin/env python3
"""Build site/ (index.html + media + robots.txt + one zip of the whole kit) for here.now from kit.json and out/.
kit.json needs: agent, listing, posts, carousels, reels, captions (one per piece id), page {slug, logo_header, logo_footer}.
Logos are optional file names inside src_dir (SVG or PNG); missing logos fall back to a type wordmark."""
import json, os, shutil, sys, html, zipfile, datetime, subprocess
from PIL import Image
cfg = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
S = os.path.join(base, cfg.get("src_dir", "src")); O = os.path.join(base, "out"); SITE = os.path.join(base, "site")
shutil.rmtree(SITE, ignore_errors=True); os.makedirs(f"{SITE}/media/prev")
A, L, CAP, PG, P = cfg["agent"], cfg["listing"], cfg["captions"], cfg.get("page", {}), cfg["posts"]
e = html.escape
slug = PG["slug"]; status = L.get("status", "JUST LISTED")
dl = lambda f: f"{slug}-{f}"            # download filenames carry the listing slug
def prev(f):
    im = Image.open(os.path.join(O, f)); im.thumbnail((720, 900)); im.save(f"{SITE}/media/prev/{f}", quality=82)
def logo(key, cls):
    fn = PG.get(key)
    if fn and os.path.exists(os.path.join(S, fn)):
        shutil.copy(os.path.join(S, fn), f"{SITE}/media/{fn}"); return f'<img class="{cls}" src="media/{e(fn)}" alt="Forever Homes Media">'
    return f'<span class="{cls} wordmark">Forever Homes Media</span>'
open(f"{SITE}/robots.txt", "w").write("User-agent: *\nDisallow: /\n")
a = lambda f, label, cls="btn", extra="": f'<a class="{cls}" href="media/{f}" download="{dl(f)}" rel="nofollow"{extra}>{label}</a>'

def card(eyebrow, title, meta, media, capkey, btns, extra_cls=""):
    if capkey not in CAP: raise SystemExit(f"missing caption: captions.{capkey}")
    return f'''<article class="card {extra_cls}">
  <div>{media}</div>
  <div class="info"><p class="eyebrow">{eyebrow}</p><h2>{title}</h2><p class="meta">{meta}</p>
    <p class="cap-label">Caption</p><div class="cap" id="cap-{capkey}">{e(CAP[capkey])}</div>
    <div class="btns">{btns}<button class="btn btn--dark" type="button" data-copy="cap-{capkey}">Copy Caption</button></div>
    <p class="status" aria-live="polite"></p></div></article>'''

kit_files = []
# Feed posts
post_defs = [("post1", f"post-1-{status.lower().replace(' ', '-')}.jpg", status.title(), "Status post"),
             ("post2", "post-2-inside.jpg", P["grid"].get("title", "Take a Look Inside"), "Four-photo grid"),
             ("post3", "post-3-spotlight.jpg", P["spotlight"].get("title", "Feature Spotlight"), P["spotlight"].get("kicker", "Feature spotlight").capitalize()),
             ("post4", "post-4-details.jpg", P["details"].get("title", "The Details"), "Photo and highlights list"),
             ("post5", "post-5-showing.jpg", P["showing"].get("title", "Book a Showing"), "Call to action")]
posts = []
for i, (key, fn, title, desc) in enumerate(post_defs):
    shutil.copy(os.path.join(O, fn), f"{SITE}/media/{fn}"); prev(fn); kit_files.append(fn)
    posts.append(card(f"Post {i + 1}", e(title), f"{e(desc)} · 1080 × 1350 JPG",
                      f'<div class="media"><img src="media/prev/{fn}" alt="{e(title)} post" loading="lazy"></div>', key, a(fn, "Download Image")))
# Carousels
cars = []
for c in cfg["carousels"]:
    cid = c["id"]; files = sorted(f for f in os.listdir(O) if f.startswith(f"carousel-{cid}-") and f.endswith(".jpg")); n = len(files)
    for fn in files: shutil.copy(os.path.join(O, fn), f"{SITE}/media/{fn}"); prev(fn); kit_files.append(fn)
    thumbs = "".join(f'<button type="button" aria-label="Slide {i + 1}"><img src="media/prev/{fn}" alt="" loading="lazy"></button>' for i, fn in enumerate(files))
    media = f'''<div class="viewer" data-slides='{json.dumps(files)}'><div class="media"><img class="car-img" src="media/prev/{files[0]}" alt="Carousel slide 1 of {n}">
      <div class="car-nav"><button type="button" class="prev">‹ Prev</button><span class="count">1 / {n}</span><button type="button" class="next">Next ›</button></div></div>
      <div class="thumbs" style="grid-template-columns:repeat({min(n, 10)},minmax(0,1fr))">{thumbs}</div></div>'''
    cars.append(card(f"Carousel {len(cars) + 1}", e(c.get("title", "Carousel")), f"{n} slides · 1080 × 1350 JPG · upload in order, 01 to {n:02d}",
                     media, f"carousel-{cid}", a(files[0], "Download This Slide", extra=' data-dlslide')))
# Reels
reels = []
for r in cfg["reels"]:
    rid = r["id"]; mp4 = f"reel-{rid}.mp4"; poster = f"reel-{rid}-poster.jpg"
    for fn in (mp4, poster): shutil.copy(os.path.join(O, fn), f"{SITE}/media/{fn}")
    kit_files.append(mp4)
    secs = round(float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(O, mp4)],
                                      capture_output=True, text=True, check=True).stdout))
    reels.append(card(f"Reel {len(reels) + 1}", e(r.get("title", "Video Reel")), f"About {secs} s · 1080 × 1920 MP4 · {e(r.get('desc', 'cinematic tour'))} · music: {e(r.get('music_credit', 'Epidemic Sound'))}",
                      f'<div class="media"><video src="media/{mp4}" poster="media/{poster}" controls playsinline preload="none"></video></div>',
                      f"reel-{rid}", a(mp4, "Download Video"), "reel"))
# One zip with every finished file (stored, not compressed: JPG and MP4 are already compressed)
zname = f"{slug}-social-kit.zip"
with zipfile.ZipFile(f"{SITE}/media/{zname}", "w", zipfile.ZIP_STORED) as z:
    for fn in kit_files: z.write(os.path.join(O, fn), dl(fn))
    z.writestr(dl("captions.txt"), "\n\n".join(f"== {k} ==\n{v}" for k, v in CAP.items()))
zmb = os.path.getsize(f"{SITE}/media/{zname}") / 1048576

specs = " · ".join(L["stats"] + [x.upper() for x in L.get("features", [])[:2]])
section = lambda sid, title, sub, items: f'<section class="group" aria-labelledby="{sid}"><div class="group-head"><h2 id="{sid}" class="group-h">{title}</h2><p class="meta">{sub}</p></div>{"".join(items)}</section>'
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="googlebot" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<title>{e(L["address"])} Social Media Package</title>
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
.lead{{font-size:18px;line-height:1.6;max-width:680px;margin:0}}.intro .btns{{margin-top:5px}}
.toc{{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14px;margin:0;padding:0;list-style:none}}.toc a{{color:var(--lagoon);font-weight:700}}
main .in{{display:grid;gap:60px;padding-block:0 100px}}.group{{display:grid;gap:30px}}
.group-head{{display:grid;gap:5px;border-bottom:1px solid #DDD3C7;padding-bottom:12px}}.group-h{{font-size:34px;font-weight:600}}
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
.thumbs{{display:grid;gap:5px;margin-top:10px}}.thumbs button{{padding:0;border:2px solid transparent;border-radius:3px;overflow:hidden;background:none;cursor:pointer}}
.thumbs button[aria-current=true]{{border-color:var(--teal)}}.thumbs img{{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}}
.foot{{background:var(--charcoal);color:var(--white)}}.foot .in{{display:flex;flex-wrap:wrap;gap:30px;align-items:center;justify-content:space-between;padding-block:50px}}
.foot p{{margin:0;font-size:14px;color:var(--mist)}}.foot .h{{font-family:var(--display);font-size:24px;font-weight:600;color:var(--white)}}.foot-copy{{display:grid;gap:10px;max-width:520px}}
.copy{{background:var(--charcoal);color:var(--mist);border-top:1px solid #4A4445;text-align:center;font-size:13px;padding:15px}}
@media(prefers-reduced-motion:reduce){{.btn{{transition:none}}}}
</style></head><body>
<header class="head"><div class="in">{logo("logo_header", "logo-h")}
<div class="prep">Prepared for<strong>{e(A["name"])}</strong>{e(A["brokerage"])}</div></div></header>
<section class="intro"><div class="in">
<p class="eyebrow">Social Media Package</p><h1>{e(L["address"])}</h1><hr class="rule">
<p class="specs">{e(specs)} · {e(L["city"].upper())}</p>
<p class="lead">{e(PG.get("lead", "Here's the full social media package we built from your listing media: five feed posts, two carousels and three reels. Preview each piece, copy the caption and download the files for Instagram and Facebook. Every piece carries your branding and contact details, so they're ready to share."))}</p>
<ul class="toc"><li><a href="#posts" rel="nofollow">5 Feed Posts</a></li><li><a href="#carousels" rel="nofollow">2 Carousels</a></li><li><a href="#reels" rel="nofollow">3 Reels</a></li></ul>
<div class="btns">{a(zname, f"Download the Full Kit ({zmb:.0f} MB zip)")}</div>
</div></section>
<main><div class="in">
{section("posts", "Feed Posts", "Five single-image posts. A good order: post 1 on listing day, then one every day or two.", posts)}
{section("carousels", "Carousels", "Upload the slides in number order as one post.", cars)}
{section("reels", "Reels", "Cinematic reels with licensed music, cut on the beat. Ready to post as is.", reels)}
</div></main>
<footer><div class="foot"><div class="in">{logo("logo_footer", "logo-f")}
<div class="foot-copy"><p class="h">Give Your Next Listing More to Show</p>
<p>{e(PG.get("credit", "HDR photography, drone video and floor plan for this listing by Forever Homes Media."))}</p>
<p>(760) 275-0839 · barbara@foreverhomesmedia.com · Mon - Sat: 8AM - 7PM</p></div>
<a class="btn btn--cta" href="https://foreverhomesmedia.com" target="_blank" rel="nofollow noopener noreferrer">Book a Shoot</a></div></div>
<div class="copy">Forever Homes Media © All Rights Reserved - {datetime.date.today().year}</div></footer>
<script>
const slug={json.dumps(slug)};
document.querySelectorAll('.viewer').forEach(v=>{{const slides=JSON.parse(v.dataset.slides),card=v.closest('.card');let i=0;
const img=v.querySelector('.car-img'),cnt=v.querySelector('.count'),th=[...v.querySelectorAll('.thumbs button')],dls=card.querySelector('[data-dlslide]');
function show(k){{i=(k+slides.length)%slides.length;img.src='media/prev/'+slides[i];img.alt='Carousel slide '+(i+1)+' of '+slides.length;cnt.textContent=(i+1)+' / '+slides.length;
th.forEach((b,j)=>b.setAttribute('aria-current',j===i));dls.href='media/'+slides[i];dls.setAttribute('download',slug+'-'+slides[i]);}}
th.forEach((b,j)=>b.onclick=()=>show(j));v.querySelector('.prev').onclick=()=>show(i-1);v.querySelector('.next').onclick=()=>show(i+1);show(0);}});
document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{{const el=document.getElementById(b.dataset.copy),st=b.closest('.info').querySelector('.status');
const sel=()=>{{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);st.textContent='Caption selected. Press Ctrl/Cmd + C to copy.';}};
try{{navigator.clipboard.writeText(el.textContent).then(()=>st.textContent='Caption copied.',sel);}}catch(_){{sel();}}}}));
</script></body></html>'''
open(f"{SITE}/index.html", "w").write(page)
print("site ok:", sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(SITE) for f in fs) // 1048576, "MB")
```