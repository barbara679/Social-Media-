---
name: "property-walkthrough"
description: Forever Homes Media's full listing video package. From listing photos and drone clips it makes a narrated cinematic property walkthrough (Higgsfield Kling camera moves, Brooks voice, Epidemic Sound music, address title, stats end card), a 9:16 Reel/Short branded for the listing agent (the main walkthrough stays unbranded), a YouTube thumbnail, the YouTube description and social captions, then posts to YouTube, Shorts, Instagram, Facebook and LinkedIn via Tella. Use this whenever Barbara or Tom asks for a property walkthrough, home tour video, listing video, "same as Ripple Brook", "/property-walkthrough", or gives an address plus a Dropbox folder of photos and drone footage, even if they only ask for part of the package (just the Reel, just the narration, just the thumbnail).
---

# Property walkthrough package

This is the repeatable version of the 28468 Ripple Brook Lane video the user approved. The goal is the same look and feel every time, with the user approving the plan before credits are spent. Exact settings, ids and hard-won fixes are in `references/settings.md`. Read it before starting. `references/example_plan.json` is the finished plan from that property.

Write anything Barbara will publish (captions, descriptions, LinkedIn text) in her voice: load the `barbara-voice` skill for that.

## What to collect first

Ask only for what's missing:
- Address, beds, baths, sq ft. Zillow is blocked in this environment, so ask the user to paste details.
- Standout features (pool, view, outdoor kitchen…). Describe only features the user confirms or the photos clearly show; never invent upgrades.
- **Branding rule (Barbara, Dec 2026): the main walkthrough is always unbranded (MLS-safe), and the Reel is branded for the listing agent.** Unbranded means no agent, brokerage, phone, price or Forever Homes Media branding **in the video**; captions on FHM's own accounts can still mention FHM. Make the Reel unbranded too only if the user asks or there's no agent.
- For the branded Reel, collect the agent's headshot, logo, name, brokerage, license number and phone (see "Agent branding" below).
- Price: leave it out unless asked (prices change).
- Narration voice: Brooks unless the agent picked another. If they haven't chosen and want a say, send them the voice picker link (see "Voice picker" in `settings.md`) and wait for their pick before generating narration.
- The Dropbox folder with finished JPGs and 2–3 drone clips.

## Steps

1. **Gather media.** Find the folder with `Dropbox search`/`list_folder`, get `download_link`s, curl into `<workdir>/photos/NN.jpg` (renumber by walkthrough order) and `<workdir>/drone/`. Make contact sheets (PIL for photos, ffmpeg `fps=1/3,tile` for drone) and look at every image.

2. **Plan and get approval (no credits spent yet).** Send the user:
   - Shot list: ~22 photos in walkthrough order (exterior, entry, living, dining, family, kitchen ×2–3, bedrooms, primary suite + bath, office/bonus, backyard, pool, outdoor features), each with its camera move from the table in `settings.md`. Say which photos you left out and why.
   - Which drone clip opens (one that flies toward the house, title goes in the sky) and which closes (one that pulls back from the house).
   - The narration script (~150–180 words, ~90 s): opening line with the address, then room by room, then "Then step outside…", then the stats as short sentences, then the address and "Welcome home." Example in `settings.md`.
   - Facts you inferred from photos that need confirming (e.g. "is that bedroom on the main floor?").
   - **For the branded Reel only:** offer the add-ons in `references/addons.md` (status-update openers like OPEN HOUSE / JUST SOLD, virtual staging, lifestyle clips) with their cost. Skip them for unbranded videos.
   - Expected cost: ~22 × 8.75 + ~7 ≈ 200 Higgsfield credits; check `balance`.

3. **Generate** (after approval). `prep_media.py photos` → `media_upload`/PUT/`media_confirm` → `generate_video_batch` (Kling 3.0 Pro, prompts from the template) and `generate_audio` (Brooks, or the voice the agent picked). Skip test clips; this look is already approved. Download each clip as it completes to `<workdir>/clips/cNN.mp4` and QA it with a frame strip; regenerate or trim any that warp.

4. **Time the edit.** Transcribe the narration with faster-whisper (Higgsfield `sandbox_exec`) to get sentence times. Write `<workdir>/plan.json` (copy `example_plan.json`), giving each shot a slot so each room appears while Brooks talks about it. Narration starts at 4 s. Check with `build_walkthrough.py plan.json --dry`.

5. **Build.** Pick the music (Epidemic Sound, see `settings.md`), download it to `<workdir>/audio/music.mp3`, then run:
   ```
   python3 scripts/prep_media.py drone <workdir> <clip.mp4> <start> <dur> <name>   # for each drone segment
   python3 scripts/graphics.py <workdir>/plan.json
   python3 scripts/build_walkthrough.py <workdir>/plan.json
   python3 scripts/brand_reel.py <workdir>/plan.json      # branded Reel graphics (needs plan["agent"])
   python3 scripts/build_reel.py <workdir>/plan.json
   ```
   The walkthrough render takes ~20–30 min and the Reel ~3 min on 4 cores, so run them as separate background commands with a long timeout (e.g. 2 h), not chained in one default-timeout job. QA both outputs: a contact sheet every ~3 s (text readable? labels on the right rooms?) and `volumedetect` at 0.5 s, 5 s and 30 s (no silent intro; speech ~-17 dB).

6. **Deliver.** Send a preview copy inline and the full 1080p file as an attachment, plus the Reel and `thumbnail.jpg`. Tell the user the files are temporary, so download them. Report credits used.

7. **Write and post** (only when the user asks to post, and confirm what goes public):
   - YouTube description with chapters (each ≥10 s apart, starting 0:00), title pattern `<Address>, <City> CA | <Beds> Bed Home with <Top Features> | Walkthrough Tour`.
   - Instagram/Facebook caption (FHM account version) and LinkedIn caption (aimed at agents), in Barbara's voice, using her number 760-275-0839.
   - Post via Tella: walkthrough to YouTube **private**, Reel to Shorts, Instagram Reel, Facebook Reel and LinkedIn (public). Use the account and page ids in `settings.md` and never the Christian Collegian Network page. Then tell the user the manual steps Tella can't do: add to Property Tours / Quick Home Tours, upload the thumbnail, make the walkthrough public, repost on the LinkedIn company page.

## Agent branding (Reel only)
- **Where to get it, in order:** the agent's existing FHM page (`https://social.foreverhomesmedia.com/<first>-<last>-listings/media/headshot.jpg` and `logo.png`; Antonio Mendoza's is `antonio-mendoza-listings`), files dropped in the listing folder, then the agent's website. Agent sites are usually blocked by the network: add the exact host with `update_environment` (images are often on a separate CDN host too). Look up the license on the CA DRE site if missing. Never redraw a logo.
- Put them in `<workdir>/brand/` and add an `"agent"` block to plan.json (format in `scripts/brand_reel.py`). Set `headshot_box` to a square around head and shoulders and check the crop.
- What it adds: "PRESENTED BY <NAME>" under the opening title, the logo top right with a transparent background (no white box; Barbara asked for this), using a transparent PNG/WebP of the logo from the first cut until the end card, and an end card with the address, stats, **round headshot with no white border** (Barbara asked to remove the border), name, brokerage, license, phone and logo.
- Preview the end card and title over real frames before rendering, then QA the finished Reel.
- California ads need the agent's name, brokerage and license number: the end card carries all three.

## Why things are done this way
- Approval before generation: the clips cost real money (about a third of a month's credits per property), and the user cares about facts in the narration being right.
- Pro mode only: standard mode is 720p and looked soft next to the 4K drone footage.
- Separate audio render: the combined filter graph silently broke the intro audio once, so the scripts mix audio on its own.
- One room label per room: labels on every shot felt busy; labels on the first shot orient the viewer.
