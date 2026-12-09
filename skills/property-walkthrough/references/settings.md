# Fixed settings and lessons learned

Everything here was set and approved on the first walkthrough (28468 Ripple Brook Lane, Menifee, Dec 2026). Reuse it as-is unless the user asks for a change.

## Higgsfield

### Narration voice: Brooks
- `model: seed_audio`, `voice_type: preset`, `voice_id: c2acff45-84b2-4974-892d-89fa2d4e5598` (Brooks, middle-aged male; same voice as the Forever Homes Media promo and Murrieta Tennis Club promo)
- `format: wav`, `sample_rate: 24000`, `speech_rate: 0`, `loudness_rate: 0`, `pitch_rate: 0`, `expression_intensity: 5`, `mood: 0`
- Costs ~6.5–7 credits for a ~170-word script. It reads at about 110 words/min with natural pauses, so 170 words ≈ 90–95 s.
- **Write the street number the way agents say it** ("twenty-eight four sixty-eight"), never digits, or it may be read as "twenty-eight thousand…". Write sq ft in words too ("nearly thirty-seven hundred square feet").
- Use "..." for dramatic pauses. Short sentences for the closing stats ("Five bedrooms. Four baths.") produce a pause before each, which the stats graphics are timed to.
- Approved example script (Ripple Brook, 94 s):
  > Nestled beneath the mountains of Menifee... this is twenty-eight four sixty-eight Ripple Brook Lane. Step inside to warm wood floors and an inviting living room... flowing into a formal dining room made for gatherings. The family room centers on a cozy fireplace and a custom built-in entertainment wall. And at the heart of it all... an open kitchen with a large island, double ovens, and room for everyone. A bedroom on the main level offers space for guests. The primary suite is a true retreat... with its own sitting area, dual vanities, a soaking tub, and a walk-in shower. A dedicated office and additional bedrooms enjoy views of the surrounding hills. Then step outside... to your own private resort. A covered patio. A fire pit lounge. A sparkling pool and spa. And a full outdoor kitchen, with a built-in barbecue, sink, and bar seating for entertaining under the stars. Five bedrooms. Four baths. Nearly thirty-seven hundred square feet. Twenty-eight four sixty-eight Ripple Brook Lane. Welcome home.
- The user's own cloned voice "Barbara-1" (element `93ba98e6-9096-40ff-8aed-eaa4b2859e86`) exists if they ever want it instead.

### Other voices read at different speeds
- The same Ripple Brook script took Brooks 94 s and Sloane 76 s. After any voice change, re-transcribe with faster-whisper and re-time every shot slot to the new sentence times; don't reuse the old slots.
- When the narration is shorter, shorten the opening drone so "Step inside" lands on the first interior cut, and move the title earlier to match.
- Re-voicing an existing walkthrough costs only the narration (~7 credits): the Kling clips are still in Higgsfield history (`show_generations` type video, 16:9 Kling items from that date; download each `results.rawUrl`).

### Voice picker (agents choose their narrator)
- Page: https://claude.ai/artifact/Eqdy1b3v5ABPSoqqvnRGZJ (made Dec 2026). Agents hear 10 voices read the same script and pick one. Barbara turns on "anyone with the link" in its Share menu and texts the link to agents.
- Sample script: "Welcome to this beautiful home. Step inside and you'll find an open living space filled with natural light, a kitchen made for gathering, and a backyard you'll never want to leave. Welcome home."
- Voices (all `model: seed_audio`, `voice_type: preset`). Use the picked voice's id in place of Brooks, with the same settings:
  - Brooks `c2acff45-84b2-4974-892d-89fa2d4e5598` (default)
  - Harrison `573e5163-59b3-4926-aab1-951ef2985f81`
  - Sterling `dc382508-c8bd-443c-8cb2-46e57b8d2e6f`
  - Julian `95429266-c0ac-4137-a209-63b8812b0f23`
  - Gideon `1ad38ba4-9cc4-4f2f-9fde-b0fefdf67ae5`
  - Nora `d081b915-6623-4a44-bacf-80d0f1c90a03`
  - Elena `ca83ca7f-c186-493d-bd69-0d765fa861b2`
  - Sloane `b57b22a0-f287-405b-bc82-6f08f5e6bb1f`
  - Imogen `3811e986-0891-47cf-a1f5-78a1d62a547a`
  - Chloe `e9cfbbf0-4476-46be-b396-596eb774b165`
- Agents outside Barbara's Claude account can listen but can't save, so the page tells them to text "voice for address" to 760-275-0839. Picks from people with contributor access save to the page's `picks` collection (only Barbara reads it): check with `ArtifactData` `list` on `picks`.
- Short text Barbara sends with the link: "Hi! Want a professional narrator for your listing video? Listen to the voices here and pick your favorite: [link] Just text me back the voice name and your listing address. Thank you! Barbara, Forever Homes Media 760-275-0839"
- To swap a voice: make a new sample with the same script (~1.3 credits; Higgsfield runs only 3 audio jobs at a time), convert to mp3 (`ffmpeg -nostdin ... -ac 1 -b:a 96k`), update the page's VOICES list and republish to the same URL with the mp3 under `audio/`. Read the page first with `Artifact` `read`.
- Barbara hasn't confirmed that each voice sounds right (none were picked by ear), so if an agent dislikes one, replace it.

### Camera-move clips: Kling 3.0 Pro
- `model: kling3_0`, `mode: pro`, `sound: off`, `duration: 5`, `aspect_ratio: 16:9`, media role `start_image`
- 1080p output, **8.75 credits each** (standard mode is 720p at 7.5, don't use it). Seedance at 1080p was ~64/clip, far too expensive.
- Submit with `generate_video_batch` (max 12 per call), poll with `jobs_wait`. The queue takes ~10–25 min for 22 clips.
- Prompt template (keep the stability language, it stops furniture from morphing):
  `Smooth cinematic real estate video. <MOVE> <SUBJECT>, steady gimbal, gentle parallax. <WHAT STAYS STILL> stay exactly the same and perfectly still. No people, no new objects, no warping. <LIGHT>, luxury home tour.`
- Moves by room type:
  | Room | Move |
  |---|---|
  | Exterior front | slow push-in (twilight: windows glow, palms sway, clouds drift) |
  | Entry | push forward from entry into the room |
  | Living / bedrooms / long rooms | lateral dolly slide left or right |
  | Dining, tub, spa, fire pit, kitchen island | slow gentle arc orbit left or right |
  | Family room, covered patio | slow pull-back reveal |
  | Bathrooms vanities, BBQ, island sink | slow push-in (add "no camera reflection" for mirrors) |
  | Living room shot that shows the staircase | slow pan left to show the room (don't slide toward the stairs) |
| Office | very slow, short push-in that stops well back from the windows (see below) |
  | Pool | very slow gentle rising crane, "water surface ripples softly and stays calm", "no distortion of the water" (a faster crane warped the water) |
- **User feedback after Ripple Brook (follow this):**
  - The living room shot with the stairs slid right toward the staircase. It should **pan left to show the room** instead. Prompt: `Smooth cinematic real estate video. Slow, steady camera pan to the left across the living room, revealing more of the room, steady gimbal, gentle parallax. All furniture, decor, walls and the staircase stay exactly the same and perfectly still. No people, no new objects, no warping. Bright natural light, luxury home tour.`
  - The office push-in toward the windows was **too fast and got too close**. Keep push-ins very slow and shallow, ending with the whole room still in frame. Prompt: `Smooth cinematic real estate video. Very slow, subtle push-in into the home office, the camera moves forward only a short distance and stays well back from the windows, keeping the desk and the whole room in frame, hill views visible through the windows, steady gimbal, gentle parallax. Desk, shelves and furniture stay exactly the same and perfectly still. No people, no new objects, no warping. Bright natural light, luxury home tour.`
  - Apply the same "very slow, short distance, stays well back" wording to every push-in.
- Known failure: a push-in on the kitchen island sprouted a stray pole after ~2.5 s. Always QA every clip with a 1-fps frame strip and trim to the clean part.

### Uploads
- `media_upload` (≤20 files/call; a 19-file call's output overflows, so read it with python from the saved file) → curl PUT each → `media_confirm`.
- Crop photos to 16:9 2560×1440 first (`scripts/prep_media.py photos`).

## Music: Epidemic Sound
- Track used: "Power of Freedom" (Kikoru), id `c3d8e82e-6dc1-49fe-b6e5-fa0a1e3a6603`, 68 bpm, hopeful/cinematic, 195 s.
- For the ~100 s walkthrough: section 0–60 s crossfaded (4 s) into 150 s→end, so the video ends on the track's real ending (`music_a_end: 60`, `music_b_start: 150`).
- For the Reel: start at 8 s (energy lifts at ~14 s, just as the quick cuts begin). 1.765 s per shot = two beats.
- Search terms that found it: "cinematic elegant luxury real estate inspiring piano strings", no vocals, 90–240 s. Pick a different track per property if the user wants variety; map its loudness every 2 s with ffmpeg to find the build and the ending.

## Edit
- Walkthrough ≈ 100 s: drone open (valley 4 s + approach 8.5 s with title in the sky) → ~21 Kling shots (2.4–4.4 s slots) → drone pull-back 16.5 s with 3 stats then the end card.
- Narration starts at 4.0 s. Line the shots up to the narration with faster-whisper sentence timings (run it in the Higgsfield sandbox: `WhisperModel('small', compute_type='int8')`, `word_timestamps=True`). The backyard should start right on "Then step outside", the stats on "Five bedrooms".
- Transitions (0.6 s xfade): alternate `smoothleft`, `smoothright`, `slideleft`, `slideright`, `fade`; use `fadeblack` going outdoors. Match the transition direction to the camera move.
- Room labels: lower-left, small caps, only on the first shot of each room.
- Music ducks to 0.3 under the voice, 0.9 on the intro, 0.85 after the last line, 3 s fade out. Target: speech ~-17 dB mean, peaks ≤ -1 dB.
- **Audio bug to avoid:** don't do the narration delay/mix inside the big video filter graph; the audio stream started 4 s late (silent intro) and `adelay` was ignored after `loudnorm`. The scripts render the audio WAV separately with `adelay=delays=N:all=1` after `aresample`, then mux. Also don't put `loudnorm` on the music (it ramps in from near-silence).
- Text graphics: light stucco houses swallow white text. The stats PNGs carry a dark rounded band (alpha 175) behind them, and the end card dims the whole frame 38%.

## Delivery and posting
- Send a preview (`-crf 24`, ~60 MB) inline and the full file (~150 MB) as an attachment. Files in the scratchpad are temporary; tell the user to download.
- Tella publishing (`publish_to_social`): first `create_source` kind video → curl PUT to the S3 `uploadUrl` → `create_video` with the sourceId.
  - YouTube account: `data_installation_01M8SWN0S5ZBVGXM1E9M7AFQG3` (Forever Homes Media). Full walkthrough as **private** first. Tella can't set playlists or thumbnails: tell the user to add it to **Property Tours** and upload the thumbnail in YouTube Studio.
  - YouTube Shorts: same account, always public; belongs in **Quick Home Tours**.
  - Instagram/Facebook: account `data_installation_01M94VHWFCNED982CAHJEKFDEB`. Instagram `instagramAccountId: 17841435515068150` (@foreverhomesmedia). Facebook `facebookPageId: 410072132180565` (Forever Homes Media). **The same connection also has "Christian Collegian Network"; never post there.** Use `instagram_reel` / `facebook_reel`.
  - LinkedIn: `data_installation_01M976VV2NTN79VWBV1ZC9WDET` (Barbara's personal profile), privacy **public**. Tella can't post to the company page; tell the user to Repost as Forever Homes Media.
  - Account ids can change if reconnected: confirm with `list_social_accounts` first.
  - Posts sit in "queued" 1–3 min; poll `list_social_publications` (schedule a `send_later` check instead of busy-polling).
- Total Higgsfield cost per property ≈ 22 × 8.75 + ~7 narration ≈ 200 credits (Pro plan grants 600/month).

## Environment gotchas (cloud session)
- Allowed hosts needed: `*.dl.dropboxusercontent.com` (Dropbox downloads), `upload.higgsfield.ai`, `d8j0ntlcm91z4.cloudfront.net`, `d2ol7oe51mr4n9.cloudfront.net` (Higgsfield results), `audiocdn.epidemicsound.com`, `tella-prod-tella-raw.s3.us-east-2.amazonaws.com` (Tella uploads), `prod-stream.tella.tv`. Zillow and YouTube pages are blocked, so ask the user to paste listing details.
- Dropbox downloads: `download_link` (≤25 ids/call, single-use links, 900 s) then curl. Drone clips are 0.5–1.1 GB, which is fine.
- If the user's Dropbox desktop sync doesn't upload, create a Dropbox **file request** into the target folder (`create_file_request`) and have them upload in a browser. That run produced duplicates prefixed "Barbara McLaughlin - "; ignore those.
- The user cannot have their Mac's external drives (Seagate, Xtreme SSD) read directly; files must go to Dropbox.

## Music ending
- To land the track's real ending on the last frame: `music_a_end = total - (track_length - music_b_start) + 4` (4 s crossfade). Ripple Brook with Sloane: total 85.9 s, track 195 s, b_start 150 → a_end 45.

## Audio QA (every render)
- **Narration sync:** run `silencedetect` on the final file; the first speech must start at `narration_offset` (+ ~0.5 s of the voice file's own lead-in). In Dec 2026 `adelay` placed after `loudnorm` was silently dropped and the narration ran 4 s ahead of the rooms; `build_walkthrough.py` now normalizes first and prepends real silence with `concat`. Use the same two-pass method in any hand-built mix.
- `ffprobe -show_entries stream=codec_type,start_time` must show the audio starting at 0.000. An audio start of ~4.0 means the narration delay was mixed inside the video graph (silent intro); remix the audio on its own and remux with `-c:v copy`.
- The audio duration must equal the video duration (pad the final mix with `apad=whole_dur=<total>`), or the music ending gets cut.
