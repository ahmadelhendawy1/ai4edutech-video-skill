#!/usr/bin/env python3
"""Time a kinetic-typography reel: lines.json + voice -> voice.wav + kinetic.json (a time for every word).

Two ways to get the voice:
  1. The teacher's recording (or any TTS file they made), one take with a short pause between lines:
       python kinetic_timing.py lines.json --audio narration.mp3 --out reel/
     The lines are found from the pauses (the N-1 longest pauses split N lines), then each line's words get times.
  2. An offline Piper voice, if one is installed (pip install piper-tts) and you have its .onnx file:
       python kinetic_timing.py lines.json --piper voice.onnx --length-scale 0.8 --out reel/

lines.json:
  {"title": "...", "lang": "ar" | "en", "palette": ["#bg", "#text", "#accent1", "#accent2", "#yes", "#no"],
   "lines": [ {"words": [ {"say": "word as spoken (Arabic with full tashkeel)", "show": "optional on-screen text",
                           "fx": "mark|grow|strike|yes|no|zoom|count|pop", "icon": "magnet|nail|clip|pencil|star|check|cross|bulb"} ]} ]}

Word times inside a line are spread by spoken length (letters + vowel marks) and snapped to real pauses in the audio,
so emphasis lands on the word. They are close, not exact: check stills at a few emphasis words.
Writes: voice.wav (44.1 kHz mono, 0.4 s lead-in, 0.6 s tail), kinetic.json, events.json (sound effects for sound.py).
"""
import argparse, json, os, re, subprocess, sys, wave
import numpy as np

SR = 44100
TASHKEEL = re.compile('[ؐ-ًؚ-ٰٟۖ-ۭـ]')


def plain(s):
    return TASHKEEL.sub('', s)


def weight(s):
    """spoken length proxy: letters count 1, short-vowel marks 0.6, punctuation adds a small pause"""
    letters = len(re.sub(r'[\sؐ-ًؚ-ٰٟ?!.,،؟:;]', '', s))
    marks = len(re.findall('[ً-ِ]', s))
    return max(1.0, letters + .6 * marks)


def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def envelope(x, hop=441):
    n = len(x) // hop
    return np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) if n else np.zeros(1)


def voiced(x, hop=441):
    e = envelope(x, hop)
    th = max(1e-4, np.percentile(e[e > 0], 92) * .08) if (e > 0).any() else 1e-4
    return e > th, hop


def pauses(x, min_len=.12):
    """(start, end) seconds of silences inside x"""
    v, hop = voiced(x); out = []; s = None
    for i, on in enumerate(v):
        if not on and s is None: s = i
        if on and s is not None:
            if (i - s) * hop / SR >= min_len: out.append((s * hop / SR, i * hop / SR))
            s = None
    return out


def speech_span(x):
    v, hop = voiced(x); idx = np.where(v)[0]
    if not len(idx): return 0.0, len(x) / SR
    return idx[0] * hop / SR, (idx[-1] + 1) * hop / SR


def word_times(words, x, t_off):
    """start time of each word inside one line's audio x (which starts at t_off in the final track)"""
    a, b = speech_span(x)
    w = np.array([weight(wd['say']) for wd in words]); cum = np.concatenate([[0], np.cumsum(w)]) / w.sum()
    starts = [a + (b - a) * c for c in cum[:-1]]
    gaps = [(p0, p1) for p0, p1 in pauses(x) if a < p0 < b]
    for i in range(1, len(starts)):            # snap a word start to the end of a nearby real pause
        near = [p1 for p0, p1 in gaps if abs(p1 - starts[i]) < .35]
        if near: starts[i] = min(near, key=lambda p: abs(p - starts[i]))
    starts = np.maximum.accumulate(starts)
    return [round(t_off + s, 3) for s in starts]


def tts_piper(model, text, length_scale):
    import tempfile
    tmp = os.path.join(tempfile.gettempdir(), '_kin_line.wav')
    r = subprocess.run([sys.executable, '-m', 'piper', '-m', model, '-f', tmp, '--length-scale', str(length_scale)],
                       input=text.encode('utf-8'), capture_output=True)
    if r.returncode or not os.path.exists(tmp): sys.exit('piper failed: ' + r.stderr.decode()[-400:])
    return decode(tmp)


def split_lines(x, n):
    """cut one recording into n lines at its n-1 longest pauses"""
    a, b = speech_span(x)
    ps = sorted([p for p in pauses(x, .18) if a < p[0] and p[1] < b], key=lambda p: p[1] - p[0], reverse=True)[:n - 1]
    if len(ps) < n - 1: sys.exit(f'found only {len(ps) + 1} spoken parts for {n} lines: leave a short pause between lines, or merge lines')
    cuts = sorted((p0 + p1) / 2 for p0, p1 in ps)
    edges = [0.0] + cuts + [len(x) / SR]
    return [(edges[i], edges[i + 1]) for i in range(n)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('lines'); ap.add_argument('--out', default='.')
    g = ap.add_mutually_exclusive_group(required=True); g.add_argument('--audio'); g.add_argument('--piper')
    ap.add_argument('--length-scale', type=float, default=.85); ap.add_argument('--gap', type=float, default=.35)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    spec = json.load(open(a.lines, encoding='utf-8')); L = spec['lines']; lead, tail = .4, .6
    out_lines, chunks = [], []
    if a.piper:
        t = lead; chunks.append(np.zeros(int(lead * SR), np.float32))
        for i, ln in enumerate(L):
            x = tts_piper(a.piper, ' '.join(w['say'] for w in ln['words']), a.length_scale)
            ts = word_times(ln['words'], x, t)
            out_lines.append((t, t + len(x) / SR, ts)); chunks.append(x)
            t += len(x) / SR
            if i < len(L) - 1: chunks.append(np.zeros(int(a.gap * SR), np.float32)); t += a.gap
        chunks.append(np.zeros(int(tail * SR), np.float32)); voice = np.concatenate(chunks)
    else:
        x = decode(a.audio); sa, sb = speech_span(x)
        x = np.concatenate([np.zeros(int(lead * SR), np.float32), x[int(sa * SR):int(sb * SR)], np.zeros(int(tail * SR), np.float32)])
        for (s0, s1), ln in zip(split_lines(x, len(L)), L):
            seg = x[int(s0 * SR):int(s1 * SR)]; ts = word_times(ln['words'], seg, s0)
            a0, a1 = speech_span(seg); out_lines.append((s0 + a0, s0 + a1, ts))
        voice = x
    pcm = (np.clip(voice, -1, 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(a.out, 'voice.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    dur = round(len(voice) / SR, 3); lines, events = [], []
    for ln, (t0, t1, ts) in zip(L, out_lines):
        words = []
        for wd, tw in zip(ln['words'], ts):
            words.append({'text': wd.get('show') or plain(wd['say']), 't': tw, **{k: wd[k] for k in ('fx', 'icon') if k in wd}})
            fx = wd.get('fx')
            if fx in ('yes', 'count'): events.append(['ding', tw])
            elif fx == 'no': events.append(['thud', tw])
            elif fx in ('mark', 'grow', 'zoom'): events.append(['whoosh', round(tw - .05, 3)])
            elif fx == 'strike': events.append(['tap', round(tw + .25, 3)])
            if wd.get('icon'): events.append(['pop', round(tw + .2, 3)])
        lines.append({'t0': round(t0, 3), 't1': round(t1, 3), 'words': words})
    json.dump({'title': spec.get('title', ''), 'lang': spec.get('lang', 'ar'), 'palette': spec.get('palette'), 'dur': dur, 'lines': lines},
              open(os.path.join(a.out, 'kinetic.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(events, open(os.path.join(a.out, 'events.json'), 'w'))
    print(f'voice.wav {dur:.2f} s, {len(lines)} lines, {sum(len(l["words"]) for l in lines)} words -> {a.out}')


if __name__ == '__main__':
    main()
