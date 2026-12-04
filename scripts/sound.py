'''Music bed + sound effects, synthesised (no third-party audio).
Usage: python sound.py events.json DURATION out.wav
events.json = [["pop", 1.2], ["whoosh", 3.0], ...]  names: blip thud tap whoosh grab splash zoom ding creak pop'''
import json, sys, numpy as np, wave
EV, DUR, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]
SR=48000; N=int(SR*DUR); rng=np.random.default_rng(3)
L=np.zeros(N); R=np.zeros(N); t=np.arange(N)/SR
def env(n,a,d): e=np.ones(n); ai=int(a*SR); e[:ai]=np.linspace(0,1,ai) if ai else 1; e*=np.exp(-np.arange(n)/SR/d); return e
def add(sig,at,pan=0.,g=1.):
    i=int(at*SR)
    if i>=N: return
    j=min(N,i+len(sig)); s=sig[:j-i]*g; L[i:j]+=s*(1-pan)/1; R[i:j]+=s*(1+pan)/1
def tone(f,d,a=.005,dec=.2,shape='sine'):
    n=int(d*SR); x=np.arange(n)/SR; ph=2*np.pi*(np.cumsum(f(x))/SR if callable(f) else f*x)
    w=np.sin(ph) if shape=='sine' else np.sign(np.sin(ph))*.3
    return w*env(n,a,dec)
def noise(d,lo=.0,a=.01,dec=.2):
    n=int(d*SR); x=rng.standard_normal(n); 
    if lo: # simple one-pole lowpass
        y=np.zeros(n); k=lo
        for i in range(1,n): y[i]=y[i-1]+k*(x[i]-y[i-1])
        x=y/ max(1e-6,np.abs(y).max())
    return x*env(n,a,dec)
# music bed: soft pads Am F C G, plucked arpeggio
chords=[[220,261.6,329.6],[174.6,220,261.6],[196,261.6,329.6],[196,246.9,293.7]]
bar=2.6
for k in range(int(DUR/bar)+1):
    ch=chords[k%4]; st=k*bar
    for f in ch:
        n=int(bar*1.15*SR); x=np.arange(n)/SR; pad=(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*f*2.003*x))*np.minimum(1,x/.8)*np.exp(-x/3)
        add(pad,st,0,.025)
    for j,f in enumerate(ch+[ch[1]*2]):
        add(tone(f*2,.6,.002,.25),st+j*bar/4,(-.4 if j%2 else .4),.05)
sfx={
 'blip':lambda:tone(lambda x:900+600*x/.12,.15,.002,.05),
 'thud':lambda:tone(lambda x:120-60*x,.35,.002,.12)*1.4,
 'tap':lambda:tone(lambda x:600-200*x,.12,.001,.03),
 'whoosh':lambda:noise(.55,.08,.25,.12),
 'grab':lambda:noise(.12,.3,.002,.03)*.6,
 'splash':lambda:noise(1.0,.25,.005,.25)*1.2,
 'zoom':lambda:tone(lambda x:300+900*x,.5,.2,.2)*.5,
 'ding':lambda:tone(1318.5,.9,.002,.35)+.5*tone(1975.5,.9,.002,.25),
 'creak':lambda:tone(lambda x:180+30*np.sin(x*40),.5,.05,.3,'sq')*.6,
 'pop':lambda:tone(lambda x:700+1800*x/.06,.09,.001,.025),
}
gain={'blip':.25,'thud':.5,'tap':.3,'whoosh':.35,'grab':.3,'splash':.5,'zoom':.25,'ding':.22,'creak':.25,'pop':.22}
for k,(name,at) in enumerate(json.load(open(EV))):
    if name in sfx: add(sfx[name](),at,((k*37)%9-4)/10,gain[name])
# fade in/out, normalise
fade=np.minimum(1,np.minimum(t/.5,(DUR-t)/1.2)); L*=fade; R*=fade
m=max(np.abs(L).max(),np.abs(R).max()); L,R=L/m*.85,R/m*.85
with wave.open(OUT,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L,R],1)*32767).astype('<i2').tobytes())
print('ok')
