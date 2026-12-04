#!/usr/bin/env python3
"""Final audio mix and video assembly.

Mix: narration on top, music + effects ducked under the voice.
  python assemble.py mix --music sound.wav --voice narration.mp3 --out mix.wav
  python assemble.py mix --music sound.wav --lines lines.json --out mix.wav      # lines.json = [["mona_01.mp3", 1.2], ...] start seconds

Video from rendered frames:
  python assemble.py frames frames/ mix.wav out.mp4 [--fps 30]

Video from Flow / Veo clips (each trimmed to its shot length, in storyboard order):
  python assemble.py clips storyboard.json clips/ mix.wav out.mp4 [--size 1080x1920]
"""
import argparse, json, os, subprocess, wave
import numpy as np

SR = 48000


def read_audio(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def mix(a):
    w = wave.open(a.music); music = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(np.float32) / 32767
    n = len(music); v = np.zeros(n, np.float32)
    clips = [(a.voice, 0.0)] if a.voice else [(os.path.join(os.path.dirname(a.lines), f), float(t)) for f, t in json.load(open(a.lines))]
    for f, t in clips:
        x = read_audio(f); i = int(t * SR); x = x[:max(0, n - i)]; v[i:i + len(x)] += x
    loud = np.abs(v[np.abs(v) > 1e-3]); v = v / (np.percentile(loud, 99.5) if len(loud) else 1) * .85
    k = int(SR * .25); env = np.convolve(np.abs(v), np.ones(k) / k, 'same')
    duck = np.convolve(1 - .62 * np.clip(env / .05, 0, 1), np.ones(k) / k, 'same')
    out = np.tanh((music * duck[:, None] * .85 + v[:, None]) * 1.05) * .95
    with wave.open(a.out, 'wb') as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((out * 32767).astype('<i2').tobytes())
    print('mix ->', a.out, f'{n / SR:.1f}s')


def frames(a):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(a.fps), '-i', os.path.join(a.folder, '%05d.jpg'), '-i', a.audio,
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest',
                    '-movflags', '+faststart', a.out], check=True)
    print('video ->', a.out)


def clips(a):
    sb = json.load(open(a.storyboard, encoding='utf-8')); w, h = map(int, a.size.split('x')); parts = []
    for i, shot in enumerate(sb['shots'], 1):
        src = os.path.join(a.folder, f"{i:02d}_{shot['id']}.mp4"); dst = f'/tmp/_part_{i:02d}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-t', f"{shot['duration']:.3f}", '-an',
                        '-vf', f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30,tpad=stop_mode=clone:stop_duration=10',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', dst], check=True)
        parts.append(dst)
    lst = '/tmp/_parts.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a.audio, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', '-movflags', '+faststart', a.out], check=True)
    print('video ->', a.out)


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = ap.add_subparsers(dest='cmd', required=True)
m = sub.add_parser('mix'); m.add_argument('--music', required=True); m.add_argument('--voice'); m.add_argument('--lines'); m.add_argument('--out', required=True)
f = sub.add_parser('frames'); f.add_argument('folder'); f.add_argument('audio'); f.add_argument('out'); f.add_argument('--fps', type=float, default=30)
c = sub.add_parser('clips'); c.add_argument('storyboard'); c.add_argument('folder'); c.add_argument('audio'); c.add_argument('out'); c.add_argument('--size', default='1920x1080')
a = ap.parse_args(); {'mix': mix, 'frames': frames, 'clips': clips}[a.cmd](a)
