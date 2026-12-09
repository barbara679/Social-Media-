#!/usr/bin/env python3
"""Prepare inputs for Higgsfield and the edit.

  python3 prep_media.py photos <workdir> 01 02 05 ...
      Crops each <workdir>/photos/NN.jpg to 16:9 at 2560x1440 -> <workdir>/hf/pNN.jpg
      (Kling animates a 16:9 start frame more faithfully than a 3:2 one.)

  python3 prep_media.py drone <workdir> <src.mp4> <start_s> <dur_s> <name>
      Cuts a 4K/60 drone clip to 1080p30 for the walkthrough -> <workdir>/seg/<name>.mp4
      and a center-cropped 9:16 version for the Reel        -> <workdir>/seg/<name>_v.mp4
"""
import os, subprocess, sys
from PIL import Image, ImageOps


def photos(wd, nums):
    os.makedirs(f'{wd}/hf', exist_ok=True)
    for n in nums:
        im = ImageOps.exif_transpose(Image.open(f'{wd}/photos/{n}.jpg')).convert('RGB')
        w, h = im.size
        th = int(w * 9 / 16)
        if th <= h:
            im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
        else:
            tw = int(h * 16 / 9); im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
        im.resize((2560, 1440), Image.LANCZOS).save(f'{wd}/hf/p{n}.jpg', quality=90)
        print('ok', n)


def drone(wd, src, ss, dur, name):
    os.makedirs(f'{wd}/seg', exist_ok=True)
    base = ['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(ss), '-t', str(dur), '-i', src, '-an']
    enc = ['-c:v', 'libx264', '-crf', '16', '-preset', 'fast']
    subprocess.run(base + ['-vf', 'scale=1920:1080:flags=lanczos,fps=30,format=yuv420p'] + enc + [f'{wd}/seg/{name}.mp4'], check=True)
    # 9:16 crop straight from the 4K source keeps it sharp (crop height = full frame height)
    subprocess.run(base + ['-vf', 'crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p'] + enc + [f'{wd}/seg/{name}_v.mp4'], check=True)
    print('ok', name)


if __name__ == '__main__':
    if sys.argv[1] == 'photos':
        photos(sys.argv[2], sys.argv[3:])
    else:
        drone(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
