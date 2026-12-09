#!/usr/bin/env python3
"""Assemble the 9:16 Reel / Short from plan.json (reuses the same Kling clips, no new credits).

Usage: python3 build_reel.py plan.json
Output: <workdir>/reel_final.mp4 (1080x1920, ~40 s)

Structure: vertical drone open with the stacked address title and Brooks's first line(s),
~15 quick cuts of `reel_slot` seconds (default 1.765 s = two beats at 68 bpm) with room labels,
then the vertical closing drone with the end card and Brooks's "Welcome home".
16:9 Kling clips are cropped to 9:16 around `xc` (0..1 horizontal center of the subject).
"""
import json, subprocess, sys

T = 0.35


def run(cmd):
    r = subprocess.run(cmd)
    if r.returncode:
        sys.exit(f'ffmpeg failed: {r.returncode}')


def label_file(label):
    return 'lbl_' + label.upper().replace(' ', '_').replace('&', 'and').replace('-', '_') + '.png'


def main(plan_path):
    p = json.load(open(plan_path)); wd = p['workdir']; V = wd + '/gfx_v/'; r = p['reel']
    S = r.get('slot', 1.765)
    shots = [dict(src=r['open_src'], ss=r.get('open_ss', 0), slot=r.get('open_slot', 8.0), tr='fade')]
    shots += [dict(slot=S, **s) for s in p['reel_shots']]
    shots.append(dict(src=r['close_src'], ss=r.get('close_ss', 0), slot=r.get('close_slot', 8.5)))
    starts, t = [], 0.0
    for s in shots:
        starts.append(t); t += s['slot']
    total = t; close_start = starts[-1]
    cmd = ['ffmpeg', '-y', '-loglevel', 'error']; fc = []
    for i, s in enumerate(shots):
        dur = s['slot'] + (T if i < len(shots) - 1 else 0)
        cmd += ['-ss', str(s.get('ss', 0)), '-t', f'{dur:.3f}', '-i', f"{wd}/{s['src']}"]
        if 'xc' in s:
            x = int(max(0, min(1920 - 608, 1920 * s['xc'] - 304)))
            vf = f'crop=608:1080:{x}:0,scale=1080:1920:flags=lanczos'
        else:
            vf = 'scale=1080:1920'
        fc.append(f'[{i}:v]{vf},fps=30,format=yuv420p,setsar=1,settb=AVTB,trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{i}]')
    prev = 'v0'
    for i in range(1, len(shots)):
        fc.append(f"[{prev}][v{i}]xfade=transition={shots[i-1].get('tr','fade')}:duration={T}:offset={starts[i]:.3f}[x{i}]")
        prev = f'x{i}'
    brand = bool(p.get('agent'))  # branded Reel: run brand_reel.py first
    ov = [(V + 'title.png', 1.2, shots[0]['slot'] - 0.2, 0.7, 0.5)]
    if brand:
        ov.append((V + 'pres.png', 1.8, shots[0]['slot'] - 0.2, 0.7, 0.5))
        ov.append((V + 'bug.png', shots[0]['slot'] + 0.3, close_start + 2.2, 0.5, 0.4))
    for st, s in zip(starts, shots):
        if s.get('label'):
            ov.append((V + label_file(s['label']), st + 0.25, st + S + 0.1, 0.25, 0.2))
    ov.append((V + ('end_b.png' if brand else 'end.png'), close_start + 2.0, total, 0.8, 0.0))
    idx, cur = len(shots), prev
    for k, (png, a, b, fi, fo) in enumerate(ov):
        cmd += ['-loop', '1', '-t', f'{total:.3f}', '-i', png]
        f = f'fade=t=in:st={a:.3f}:d={fi}:alpha=1' + (f',fade=t=out:st={b - fo:.3f}:d={fo}:alpha=1' if fo else '')
        fc.append(f'[{idx}:v]format=rgba,{f}[o{k}]')
        fc.append(f"[{cur}][o{k}]overlay=enable='between(t,{a:.3f},{b:.3f})'[y{k}]"); cur = f'y{k}'; idx += 1
    fc.append(f'[{cur}]fade=t=in:st=0:d=0.5,fade=t=out:st={total - 1.2:.3f}:d=1.2[vout]')
    run(cmd + ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-an', '-c:v', 'libx264', '-preset', 'medium',
               '-crf', '18', '-pix_fmt', 'yuv420p', f'{wd}/reel_video.mp4'])

    # audio: opening narration line(s), music, "Welcome home" over the end card
    A = wd + '/audio/'; nar = f"{wd}/{p['narration']}"
    o0, o1 = r['open_line']           # seconds in the narration file, e.g. [0, 7.9]
    w0, w1 = r['welcome_line']        # e.g. [92.7, 94.18]
    wh = close_start + r.get('welcome_at', 5.6)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', nar, '-af',
         f'atrim={o0}:{o1},afade=t=out:st={o1 - o0 - 0.3}:d=0.3,loudnorm=I=-16:TP=-1.5,aresample=48000,adelay=delays=700:all=1',
         A + '_r1.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', nar, '-af',
         f'atrim={w0}:{w1},loudnorm=I=-16:TP=-1.5,aresample=48000,adelay=delays={int(wh*1000)}:all=1', A + '_r2.wav'])
    ms = r.get('music_start', 8)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f"{wd}/{p['music']}", '-af',
         f"atrim={ms}:{ms + total},asetpts=PTS-STARTPTS,aresample=48000,"
         f"volume='if(lt(t,{shots[0]['slot'] + 0.3}),0.4,if(gt(t,{wh - 0.4})*lt(t,{wh + 1.4}),0.5,0.9))':eval=frame,"
         f"afade=t=in:d=0.6,afade=t=out:st={total - 2.5}:d=2.5", A + '_rm.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', A + '_r1.wav', '-i', A + '_r2.wav', '-i', A + '_rm.wav',
         '-filter_complex', f'[0:a]apad[a];[1:a]apad[b];[a][b][2:a]amix=inputs=3:duration=longest:normalize=0,'
         f'alimiter=limit=0.89,apad=whole_dur={total},atrim=0:{total}[o]', '-map', '[o]', '-ac', '2', A + '_rmix.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{wd}/reel_video.mp4', '-i', A + '_rmix.wav', '-map', '0:v',
         '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{total:.3f}', '-movflags', '+faststart',
         f'{wd}/reel_final.mp4'])
    print(f'done -> {wd}/reel_final.mp4  ({total:.1f}s)')


if __name__ == '__main__':
    main(sys.argv[1])
