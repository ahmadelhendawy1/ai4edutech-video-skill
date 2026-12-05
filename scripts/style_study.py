#!/usr/bin/env python3
"""Study the editing style of a reference video, so a lesson can be made in that look (see reference/copy-style.md).

Method adapted from "claude-copy-style" by Jason Cooperson (MIT License, github.com/jasonc00person/claude-copy-style).
Rewritten in Python + ffmpeg for this skill; no Node or HyperFrames needed.

  python style_study.py reference <file or link> --out <project> [--from 0:10] [--seconds 60]
        bring the reference in (a file, or a link if yt-dlp is installed). Studies up to --seconds of it (default 90).
  python style_study.py cuts   --out <project> [--threshold 0.3]   where it cuts or changes, and how fast (study/cuts.json)
  python style_study.py sheet  --out <project> [--from 3 --to 5 --fps 12]
        contact sheets to read it frame by frame (study/sheets/*.jpg); each tile carries its time stamp
  python style_study.py frames --out <project> --at 3.2,7.5      full-size stills of exact moments (study/frames/)
  python style_study.py colors --out <project> [--from 0 --to 60] main colours as hex, with their share (study/colors.json)
  python style_study.py all    --out <project>                    cuts + overview sheets + colors in one go

Times are seconds (12.5) or minutes:seconds (1:05), measured from the start of the studied part.
"""
import argparse, json, os, re, shutil, subprocess, sys
import numpy as np


def secs(v):
    if v is None: return None
    p = [float(x) for x in str(v).split(':')]
    s = 0.0
    for x in p: s = s * 60 + x
    return s


def clock(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    return r


def probe(path):
    r = run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate:format=duration', '-of', 'json', path])
    j = json.loads(r.stdout or '{}')
    st = (j.get('streams') or [{}])[0]; num, den = (st.get('r_frame_rate', '30/1').split('/') + ['1'])[:2]
    return {'width': st.get('width'), 'height': st.get('height'), 'fps': round(float(num) / float(den or 1), 3), 'seconds': float(j.get('format', {}).get('duration', 0))}


def study_path(o):
    p = os.path.join(o.out, 'reference', 'study.mp4')
    if not os.path.exists(p): sys.exit(f'No reference yet: run  python style_study.py reference <file or link> --out {o.out}')
    return p


def cmd_reference(o):
    os.makedirs(os.path.join(o.out, 'reference'), exist_ok=True); os.makedirs(os.path.join(o.out, 'study'), exist_ok=True)
    src = o.source
    if re.match(r'https?://', src):
        if not shutil.which('yt-dlp'): sys.exit('Downloading from a link needs yt-dlp (pip install yt-dlp). Or save the video and give me the file.')
        r = subprocess.run(['yt-dlp', '--no-playlist', '-f', 'bv*[height<=1080]+ba/b[height<=1080]/bv*+ba/b', '--merge-output-format', 'mp4',
                            '-o', os.path.join(o.out, 'reference', 'source.%(ext)s'), src])
        cands = [f for f in os.listdir(os.path.join(o.out, 'reference')) if f.startswith('source.')]
        if r.returncode or not cands: sys.exit('The download failed (some sites block downloaders, or this computer cannot reach the site). Save the video another way, e.g. a screen recording, and give me the file.')
        src = os.path.join(o.out, 'reference', cands[0])
    if not os.path.exists(src): sys.exit(f'No such file: {src}')
    start = secs(o.__dict__.get('from')) or 0.0; length = secs(o.seconds) or 90.0
    out = os.path.join(o.out, 'reference', 'study.mp4')
    r = run(['ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-i', src, '-t', str(length), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', out])
    if r.returncode: sys.exit('ffmpeg could not read that video: ' + r.stderr[-300:])
    info = probe(out); info.update({'source': o.source, 'studied_from': start})
    w, h = info['width'], info['height']; info['shape'] = 'vertical' if h > w * 1.2 else 'landscape' if w > h * 1.2 else 'square'
    json.dump(info, open(os.path.join(o.out, 'study', 'reference.json'), 'w'), indent=1)
    print(f"reference ready: {info['seconds']:.1f} s, {w}x{h} ({info['shape']}), {info['fps']} fps, from {clock(start)} of the original")


def cmd_cuts(o):
    p = study_path(o); th = float(o.threshold or .3)
    r = run(['ffmpeg', '-hide_banner', '-i', p, '-vf', f"select='gt(scene,{th})',showinfo", '-an', '-f', 'null', '-'])
    t = [round(float(m), 3) for m in re.findall(r'pts_time:([0-9.]+)', r.stderr)]
    dur = probe(p)['seconds']; edges = [0.0] + t + [dur]; shots = [round(b - a, 3) for a, b in zip(edges, edges[1:]) if b - a > .04]
    J = {'threshold': th, 'cuts': t, 'count': len(t), 'per_minute': round(len(t) / dur * 60, 1) if dur else 0,
         'average_shot': round(sum(shots) / len(shots), 2) if shots else dur, 'shortest': min(shots) if shots else dur, 'longest': max(shots) if shots else dur}
    json.dump(J, open(os.path.join(o.out, 'study', 'cuts.json'), 'w'), indent=1)
    print(f"study/cuts.json: {J['count']} big changes in {dur:.0f} s ({J['per_minute']} a minute); a shot every {J['average_shot']} s on average, "
          f"shortest {J['shortest']} s, longest {J['longest']} s. Soft changes (slides, fades) need --threshold 0.15.")


def cmd_sheet(o):
    p = study_path(o); info = probe(p); dur = info['seconds']
    a = secs(o.__dict__.get('from')) or 0.0; b = min(secs(o.to) or dur, dur)
    fps = float(o.fps) if o.fps else round(max(.5, min(2.0, 40 / max(1, b - a))), 2)   # overview: about 40 tiles
    vertical = info['height'] > info['width']; cols, rows = (6, 3) if vertical else (5, 4)
    tw, th = (200, 356) if vertical else (320, 180)
    label = f"t{a:.1f}-{b:.1f}_{fps:g}fps".replace('.', '_'); d = os.path.join(o.out, 'study', 'sheets'); os.makedirs(d, exist_ok=True)
    pattern = os.path.join(d, f'{label}_%02d.jpg')
    vf = (f"fps={fps},scale={tw}:{th}:force_original_aspect_ratio=decrease,pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2:color=black,"
          f"drawtext=text='%{{pts\\:hms}}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=3,"
          f"tile={cols}x{rows}:padding=6:margin=6:color=white")
    r = run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', p, '-vf', vf, '-q:v', '3', pattern])
    if r.returncode:   # drawtext needs a font; fall back to sheets without time stamps
        vf = re.sub(r'drawtext=[^,]+,', '', vf); run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', p, '-vf', vf, '-q:v', '3', pattern])
    made = sorted(f for f in os.listdir(d) if f.startswith(label + '_'))
    per = cols * rows; n = int((b - a) * fps + .999); pages = []
    for i, f in enumerate(made):
        tiles = [round(a + (i * per + k) / fps, 3) for k in range(min(per, n - i * per))]
        pages.append({'sheet': f'study/sheets/{f}', 'tiles': tiles}); print(f'   study/sheets/{f}   {clock(tiles[0])} to {clock(tiles[-1])}' if tiles else f'   study/sheets/{f}')
    json.dump({'note': "each tile's time in seconds, left to right, top to bottom (also printed on the tile)", 'cols': cols, 'rows': rows, 'fps': fps, 'pages': pages},
              open(os.path.join(d, f'{label}.json'), 'w'), indent=1)
    print(f'{len(made)} sheet(s), {fps:g} frames a second, {cols}x{rows} tiles each. Read them left to right, top to bottom.')


def cmd_frames(o):
    p = study_path(o); d = os.path.join(o.out, 'study', 'frames'); os.makedirs(d, exist_ok=True)
    if not o.at: sys.exit('Give the moments: --at 3.2,7.5')
    for t in [secs(x) for x in str(o.at).split(',')]:
        f = os.path.join(d, f'at_{t:07.2f}.png'); run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', p, '-frames:v', '1', f]); print('  ', os.path.relpath(f, o.out))


def cmd_colors(o):
    p = study_path(o); dur = probe(p)['seconds']; a = secs(o.__dict__.get('from')) or 0.0; b = min(secs(o.to) or dur, dur)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', p, '-vf', 'fps=2,scale=96:-2', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    px = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.float32)
    if not len(px): sys.exit('No frames read for colours.')
    rng = np.random.default_rng(7); px = px[rng.choice(len(px), min(len(px), 60000), replace=False)]
    k = 10; c = px[rng.choice(len(px), k, replace=False)]
    for _ in range(25):                                    # k-means on RGB
        lab = np.argmin(((px[:, None] - c[None]) ** 2).sum(2), 1)
        c = np.array([px[lab == i].mean(0) if (lab == i).any() else c[i] for i in range(k)])
    share = np.bincount(lab, minlength=k) / len(lab); order = np.argsort(-share)
    def sat(v): mx, mn = v.max(), v.min(); return 0 if mx == 0 else (mx - mn) / mx
    cols = [{'hex': '#%02x%02x%02x' % tuple(int(x) for x in c[i]), 'share': round(float(share[i]), 3), 'saturation': round(float(sat(c[i])), 2),
             'lightness': round(float(c[i].mean() / 255), 2)} for i in order]
    bold = sorted([x for x in cols if x['saturation'] > .45 and x['share'] > .005], key=lambda x: -x['saturation'])[:4]
    J = {'note': 'main colours of the studied part, biggest share first. Footage (skin, rooms) counts too: read them against the sheets. Small bold colours are often the accent.',
         'colors': cols, 'bold_small': bold}
    json.dump(J, open(os.path.join(o.out, 'study', 'colors.json'), 'w'), indent=1)
    print('study/colors.json: ' + '  '.join(f"{x['hex']} {x['share'] * 100:.0f}%" for x in cols[:8]) + ('   bold: ' + ' '.join(x['hex'] for x in bold) if bold else ''))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['reference', 'cuts', 'sheet', 'frames', 'colors', 'all']); ap.add_argument('source', nargs='?')
    ap.add_argument('--out', required=True); ap.add_argument('--from', dest='from'); ap.add_argument('--to'); ap.add_argument('--seconds')
    ap.add_argument('--threshold'); ap.add_argument('--fps'); ap.add_argument('--at')
    o = ap.parse_args()
    if o.cmd == 'reference':
        if not o.source: sys.exit('Give the video: python style_study.py reference <file or link> --out <project>')
        cmd_reference(o)
    elif o.cmd == 'all':
        cmd_cuts(o); cmd_sheet(o); cmd_colors(o)
    else:
        {'cuts': cmd_cuts, 'sheet': cmd_sheet, 'frames': cmd_frames, 'colors': cmd_colors}[o.cmd](o)


if __name__ == '__main__':
    main()
