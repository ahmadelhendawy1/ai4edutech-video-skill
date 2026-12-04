/* AI4EduTech engine finishes: optional layers that work on top of any look.
   Load with <script src="finishes.js"></script> before the page script, then call from draw(t).
   Everything is deterministic: the same t always gives the same frame (safe for frame-by-frame rendering).

   FIN.glassCard(g, x, y, w, h, opts)  "liquid glass" card for titles, labels and captions.
       Call it BEFORE drawing the card's text. It blurs and brightens what is already drawn under the card.
       opts: { r: corner radius (24), blur: px (14), tint: 'rgba(255,255,255,.22)', edge: 'rgba(255,255,255,.75)', shadow: true }
   FIN.retro(g, t, W, H, opts)         retro / VHS finish over the whole frame. Call it LAST in draw(t).
       opts: { grain: 0..1 (.5), scanlines: 0..1 (.35), vignette: 0..1 (.45), warmth: 0..1 (.35), wobble: 0..1 (.3) }
   Keep text readable: use the retro finish lightly on lessons (grain .3-.5), and never over small Arabic text at full strength. */
(function () {
  const cache = {};
  function scratch(name, w, h) {
    let c = cache[name];
    if (!c || c.width !== w || c.height !== h) { c = cache[name] = document.createElement('canvas'); c.width = w; c.height = h; }
    return c;
  }
  // small deterministic noise tile, regenerated per frame index so grain moves like film
  function noiseTile(seed, size) {
    const c = scratch('noise', size, size), x = c.getContext('2d'), img = x.createImageData(size, size), d = img.data;
    let s = (seed * 2654435761) >>> 0;
    for (let i = 0; i < d.length; i += 4) {
      s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0;
      const v = s & 255; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255;
    }
    x.putImageData(img, 0, 0);
    return c;
  }
  function rr(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }

  function glassCard(g, x, y, w, h, o = {}) {
    const r = o.r ?? 24, blur = o.blur ?? 14, tint = o.tint ?? 'rgba(255,255,255,.22)', edge = o.edge ?? 'rgba(255,255,255,.75)';
    const T = g.getTransform(), cv = g.canvas;
    // copy what is under the card (in device pixels), blur it, draw it back clipped to the card
    const p0 = T.transformPoint(new DOMPoint(x, y)), p1 = T.transformPoint(new DOMPoint(x + w, y + h));
    const dx = Math.max(0, Math.floor(Math.min(p0.x, p1.x)) - blur * 2), dy = Math.max(0, Math.floor(Math.min(p0.y, p1.y)) - blur * 2);
    const dw = Math.min(cv.width - dx, Math.ceil(Math.abs(p1.x - p0.x)) + blur * 4), dh = Math.min(cv.height - dy, Math.ceil(Math.abs(p1.y - p0.y)) + blur * 4);
    if (dw <= 0 || dh <= 0) return;
    const s = scratch('glass', dw, dh), sx = s.getContext('2d');
    sx.clearRect(0, 0, dw, dh); sx.filter = `blur(${blur * Math.abs(T.a || 1)}px) saturate(1.35) brightness(1.08)`;
    sx.drawImage(cv, dx, dy, dw, dh, 0, 0, dw, dh); sx.filter = 'none';
    g.save();
    if (o.shadow !== false) { g.shadowColor = 'rgba(0,0,0,.22)'; g.shadowBlur = 24; g.shadowOffsetY = 10; rr(g, x, y, w, h, r); g.fillStyle = 'rgba(255,255,255,.01)'; g.fill(); g.shadowColor = 'transparent'; }
    rr(g, x, y, w, h, r); g.clip();
    g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(s, dx, dy); g.setTransform(T);
    g.fillStyle = tint; g.fillRect(x, y, w, h);
    // soft highlight on the upper half, like curved glass
    const hl = g.createLinearGradient(0, y, 0, y + h * .6); hl.addColorStop(0, 'rgba(255,255,255,.35)'); hl.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = hl; g.fillRect(x, y, w, h * .6);
    g.restore();
    g.save(); rr(g, x + .75, y + .75, w - 1.5, h - 1.5, r); g.strokeStyle = edge; g.lineWidth = 1.5; g.stroke(); g.restore();
  }

  function retro(g, t, W, H, o = {}) {
    const grain = o.grain ?? .5, scan = o.scanlines ?? .35, vig = o.vignette ?? .45, warm = o.warmth ?? .35, wob = o.wobble ?? .3;
    const frame = Math.floor(t * 24);              // film grain changes 24 times a second
    g.save();
    if (warm > 0) { g.globalCompositeOperation = 'soft-light'; g.fillStyle = `rgba(255,170,90,${.35 * warm})`; g.fillRect(0, 0, W, H); }
    if (grain > 0) {
      const tile = noiseTile(frame + 1, 256), pat = g.createPattern(tile, 'repeat');
      g.save(); g.globalCompositeOperation = 'overlay'; g.globalAlpha = .22 * grain;
      g.translate((frame * 37) % 256 - 256, (frame * 71) % 256 - 256); g.fillStyle = pat; g.fillRect(0, 0, W + 512, H + 512);
      g.restore();
    }
    g.globalCompositeOperation = 'source-over';
    if (scan > 0) { g.fillStyle = `rgba(0,0,0,${.10 * scan})`; for (let yy = 0; yy < H; yy += 4) g.fillRect(0, yy, W, 1.5); }
    if (wob > 0) {                                  // a faint rolling tracking band, like an old tape
      const by = ((t * 0.35) % 1.2 - .1) * H;
      const band = g.createLinearGradient(0, by - 30, 0, by + 30); band.addColorStop(0, 'rgba(255,255,255,0)'); band.addColorStop(.5, `rgba(255,255,255,${.06 * wob})`); band.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = band; g.fillRect(0, by - 30, W, 60);
    }
    if (vig > 0) { const v = g.createRadialGradient(W / 2, H / 2, Math.min(W, H) * .35, W / 2, H / 2, Math.max(W, H) * .75); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(20,10,0,${.55 * vig})`); g.fillStyle = v; g.fillRect(0, 0, W, H); }
    g.restore();
  }

  window.FIN = { glassCard, retro };
})();
