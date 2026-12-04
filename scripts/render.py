#!/usr/bin/env python3
"""Render a motion-graphics page to JPEG frames with headless Chrome, frame by frame (deterministic).

The page must define window.DUR (seconds), window.draw(t) and window.READY = true when loaded, and draw into a <canvas id="c">.
Usage
  python render.py page.html frames/ [--fps 30] [--size 1920x1080] [--from 0] [--to DUR] [--shots 1.5,4,9]
Serve the page's folder over http so pictures load (the script starts a small server itself).
--shots renders only those times to frames/shot_<t>.jpg, for checking before the full render.
"""
import argparse, asyncio, base64, functools, http.server, os, threading, time


def serve(folder):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Quiet, directory=folder)
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


async def main():
    ap = argparse.ArgumentParser(); ap.add_argument('page'); ap.add_argument('out'); ap.add_argument('--fps', type=float, default=30)
    ap.add_argument('--size', default='1920x1080'); ap.add_argument('--from', dest='t0', type=float, default=0); ap.add_argument('--to', dest='t1', type=float)
    ap.add_argument('--shots'); a = ap.parse_args()
    from playwright.async_api import async_playwright
    w, h = map(int, a.size.split('x')); os.makedirs(a.out, exist_ok=True)
    port = serve(os.path.dirname(os.path.abspath(a.page)))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': w, 'height': h})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(f'http://127.0.0.1:{port}/{os.path.basename(a.page)}'); await pg.wait_for_function('window.READY===true', timeout=120000)
        grab = lambda t: pg.evaluate(f"(draw({t}), document.getElementById('c').toDataURL('image/jpeg',0.93))")
        if a.shots:
            for t in [float(x) for x in a.shots.split(',')]:
                open(os.path.join(a.out, f'shot_{t:06.2f}.jpg'), 'wb').write(base64.b64decode((await grab(t)).split(',')[1]))
        else:
            dur = a.t1 if a.t1 is not None else await pg.evaluate('window.DUR'); n0, n1 = int(a.t0 * a.fps), int(dur * a.fps); st = time.time()
            for i in range(n0, n1):
                f = os.path.join(a.out, f'{i:05d}.jpg')
                if not os.path.exists(f): open(f, 'wb').write(base64.b64decode((await grab(i / a.fps)).split(',')[1]))
                if i % 300 == 0: print(f'frame {i}/{n1}  {time.time() - st:.0f}s', flush=True)
            print(f'done {n1 - n0} frames')
        if errs: print('page errors:', errs)
        await b.close()

asyncio.run(main())
