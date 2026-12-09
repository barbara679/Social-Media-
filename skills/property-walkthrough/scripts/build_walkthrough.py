#!/usr/bin/env python3
"""Assemble the 16:9 narrated walkthrough from plan.json.

Usage: python3 build_walkthrough.py plan.json [--dry]
  --dry prints the timeline (start time of every shot) without rendering, so it can be
  checked against the narration's sentence timings first.

Output: <workdir>/walkthrough_final.mp4  (1080p30, AAC 192k)

Timeline model: each shot gets a `slot` (seconds on screen). Transitions overlap by T=0.6 s,
so each source is cut to slot+0.6 s and Kling clips (5 s) allow slots up to 4.4 s.
Audio is mixed to a WAV first and muxed afterwards. Doing narration delay, music and
mixing inside the big video filter graph made the audio track start late (silent intro)
and the delay get dropped, so keep it separate.
"""
import json, subprocess, sys

T = 0.6


def run(cmd):
    r = subprocess.run(cmd)
    if r.returncode:
        sys.exit(f'ffmpeg failed: {r.returncode}')


def label_file(label):
    return 'lbl_' + label.upper().replace(' ', '_').replace('&', 'and').replace('-', '_') + '.png'


def main(plan_path, dry=False):
    p = json.load(open(plan_path))
    wd = p['workdir']; G = wd + '/gfx/'
    shots = p['opening'] + p['shots'] + [p['closing']]
    starts, t = [], 0.0
    for s in shots:
        starts.append(t); t += s['slot']
    total = t
    close_start = starts[-1]
    print(f'total {total:.2f}s   closing drone at {close_start:.2f}s')
    for st, s in zip(starts, shots):
        print(f"{st:7.2f}  {s['src']:28s} {s.get('label','')}")
    if dry:
        return

    # ---------- video ----------
    cmd = ['ffmpeg', '-y', '-loglevel', 'error']; fc = []
    for i, s in enumerate(shots):
        dur = s['slot'] + (T if i < len(shots) - 1 else 0)
        cmd += ['-ss', str(s.get('ss', 0)), '-t', f'{dur:.3f}', '-i', f"{wd}/{s['src']}"]
        fc.append(f'[{i}:v]scale=1920:1080:flags=lanczos,fps=30,format=yuv420p,setsar=1,settb=AVTB,'
                  f'trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{i}]')
    prev = 'v0'
    for i in range(1, len(shots)):
        tr = shots[i - 1].get('tr', 'fade')
        fc.append(f'[{prev}][v{i}]xfade=transition={tr}:duration={T}:offset={starts[i]:.3f}[x{i}]'); prev = f'x{i}'

    ov = [(G + 'title.png', p.get('title_in', 6.0), p.get('title_out', 12.6), 0.8, 0.7)]
    for st, s in zip(starts, shots):
        if s.get('label'):
            ov.append((G + label_file(s['label']), st + 0.5, st + min(s['slot'], 3.2), 0.4, 0.4))
    st_times = p.get('stat_times', [0.2, 2.8, 5.5])  # seconds after the closing drone starts
    for k, off in enumerate(st_times):
        ov.append((G + f'stat{k+1}.png', close_start + off, close_start + off + 2.4, 0.4, 0.4))
    ov.append((G + 'endcard.png', close_start + p.get('endcard_at', 8.2), total, 0.8, 0.0))

    idx, cur = len(shots), prev
    for k, (png, a, b, fi, fo) in enumerate(ov):
        cmd += ['-loop', '1', '-t', f'{total:.3f}', '-i', png]
        f = f'fade=t=in:st={a:.3f}:d={fi}:alpha=1' + (f',fade=t=out:st={b - fo:.3f}:d={fo}:alpha=1' if fo else '')
        fc.append(f'[{idx}:v]format=rgba,{f}[o{k}]')
        fc.append(f"[{cur}][o{k}]overlay=enable='between(t,{a:.3f},{b:.3f})'[y{k}]"); cur = f'y{k}'; idx += 1
    fc.append(f'[{cur}]fade=t=in:st=0:d=0.8,fade=t=out:st={total - 1.5:.3f}:d=1.5[vout]')
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-an', '-c:v', 'libx264', '-preset', 'medium',
            '-crf', '18', '-pix_fmt', 'yuv420p', f'{wd}/walkthrough_video.mp4']
    run(cmd)

    # ---------- audio ----------
    off = p.get('narration_offset', 4.0)
    nar_len = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                    f"{wd}/{p['narration']}"], capture_output=True, text=True).stdout)
    nend = off + nar_len
    # Two passes: adelay after loudnorm gets silently ignored (narration then runs ~4 s ahead of the picture),
    # so normalize first, then prepend real silence with concat.
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{wd}/{p['narration']}", '-af',
         'aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', '-ac', '2', '-ar', '48000',
         f'{wd}/audio/_narr_ln.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-t', str(off), '-i', 'anullsrc=r=48000:cl=stereo',
         '-i', f'{wd}/audio/_narr_ln.wav', '-filter_complex',
         f'[0:a][1:a]concat=n=2:v=0:a=1,apad=whole_dur={total},atrim=0:{total}[o]', '-map', '[o]',
         f'{wd}/audio/_narr.wav'])
    a_end, b_start = p.get('music_a_end'), p.get('music_b_start')
    vol = f"volume='if(lt(t,{off - 0.3}),0.9,if(gt(t,{nend}),0.85,0.3))':eval=frame,afade=t=out:st={total - 3}:d=3"
    if a_end and b_start:  # splice music: opening section + the track's real ending
        mf = (f'[0:a]atrim=0:{a_end},asetpts=PTS-STARTPTS[ma];[0:a]atrim={b_start},asetpts=PTS-STARTPTS[mb];'
              f'[ma][mb]acrossfade=d=4:c1=tri:c2=tri,aresample=48000,atrim=0:{total},{vol}[o]')
    else:
        mf = f'[0:a]atrim=0:{total},asetpts=PTS-STARTPTS,aresample=48000,{vol}[o]'
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{wd}/{p['music']}", '-filter_complex', mf, '-map', '[o]',
         '-ac', '2', f'{wd}/audio/_mus.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{wd}/audio/_narr.wav', '-i', f'{wd}/audio/_mus.wav',
         '-filter_complex', f'[0:a][1:a]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.89,'
         f'apad=whole_dur={total},atrim=0:{total}[o]', '-map', '[o]', f'{wd}/audio/_mix.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{wd}/walkthrough_video.mp4', '-i', f'{wd}/audio/_mix.wav',
         '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{total:.3f}',
         '-movflags', '+faststart', f'{wd}/walkthrough_final.mp4'])
    print('done ->', f'{wd}/walkthrough_final.mp4')


if __name__ == '__main__':
    main(sys.argv[1], '--dry' in sys.argv)
