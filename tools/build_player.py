"""Build the self-contained offline player from a repair-before-attribution folder.
Usage: python3 build_player.py /path/to/repair-before-attribution
"""
from pathlib import Path
import base64, csv, json, sys, wave
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
dest=Path('ChatGPTRepair_Before_Attribution.html')
def pcm(name):
    with wave.open(str(base/'data'/name),'rb') as w:
        assert w.getparams()[:4]==(2,2,48000,522240)
        return base64.b64encode(w.readframes(w.getnframes())).decode('ascii')
with (base/'results/calibration.csv').open() as stream:
    calibration={int(r['difference']):int(r['energy']) for r in csv.DictReader(stream)}
assert len(set(calibration.values()))==32
page='''<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f8f5ec">
<title>Repair before attribution · A Light Left On</title>
<style>
*{box-sizing:border-box}
:root{--paper:#f8f5ec;--ink:#152839;--red:#a54122;--green:#006e65;--line:#cbc9be;--muted:#485a65}
body{margin:0 auto;max-width:960px;padding:0 30px 30px;font:18px/1.48 Georgia,serif;background:var(--paper);color:var(--ink)}
header,footer,.choices,.key,.stats,.play,.tools,.caption,.inputs,.edit{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
header,footer,.key,.play,.caption{justify-content:space-between}
header,footer,.kicker,.choices,button,select,.key,.stats,.caption,summary,label,time{font:600 14px/1.4 system-ui,sans-serif}
header,footer{padding:19px 0;border-bottom:1px solid var(--line)}
header em{font:italic 20px Georgia,serif}
footer{border-top:1px solid var(--line);border-bottom:0;color:var(--muted);font-size:13px}
h1,h2,p,figure{margin:0}
h1{font:normal clamp(40px,6.2vw,67px)/1 Georgia,serif;letter-spacing:-.05em;margin:26px 0 11px}
h1 em{color:var(--red)}
.lead{font-size:clamp(19px,2.7vw,24px);line-height:1.33;max-width:720px}
button,select{background:none;color:var(--ink);border:1px solid #939a97;padding:10px 16px;min-height:44px;cursor:pointer;border-radius:5px}
button:hover,select:hover{border-color:currentColor}
button:focus-visible,summary:focus-visible,select:focus-visible{outline:3px solid #ca5e26;outline-offset:3px}
.choices{margin:23px 0 12px;gap:8px}
.choices button{padding:8px 13px}
.choices [aria-pressed=true]{color:#fff;background:var(--ink);border-color:var(--ink)}
.kicker{text-transform:uppercase;letter-spacing:.12em;font-size:11px;color:var(--muted);margin-right:4px}
figure{background:var(--ink);color:white;border-radius:9px;padding:20px 23px}
.key,.caption{font-size:13px;font-weight:500}
.key strong{font:normal 22px Georgia,serif}
.caption{color:#c0cdd2;margin:0 0 13px}
canvas{display:block;width:100%;height:148px;margin-top:4px}
.play{border-top:1px solid #425160;padding-top:15px}
time{font-variant-numeric:tabular-nums;font-weight:500}
#play{background:#fff5e3;color:var(--ink);min-width:144px;border:0}
#play:hover{background:#ffe2af}
#readout{color:#abede1;font-size:17px}
.status{padding:15px 0 0;min-height:53px}
.tools{gap:9px;padding:8px 0 20px}
.tools button{flex:auto}
#flute{color:var(--red);border-color:var(--red)}
#hum{color:var(--green);border-color:var(--green)}
#flute[aria-pressed=true]{color:white;background:var(--red)}
#hum[aria-pressed=true]{color:white;background:var(--green)}
button:disabled{cursor:default;opacity:.58}
section{border-top:1px solid var(--line);padding:23px 0}
h2{font:normal clamp(26px,4vw,36px)/1.1 Georgia,serif;letter-spacing:-.03em;margin-bottom:10px}
p+p{margin-top:12px}
.histories{display:grid;grid-template-columns:1fr 1fr;gap:1.3em;margin:17px 0}
.history{border-left:3px solid var(--red);padding-left:13px}
.history+div{border-color:var(--green)}
.history strong{display:block;font:600 14px system-ui,sans-serif;margin-bottom:3px}
#match{font-weight:600}
small{display:block;font:normal 14px/1.6 system-ui,sans-serif;color:var(--muted);margin:8px 0}
summary{cursor:pointer;line-height:1.65;padding:13px 0}
details{border-top:1px solid var(--line);padding-bottom:5px}
.inputs{padding:5px 0 8px}
select{margin-left:6px;font-variant-numeric:tabular-nums}
.method{font-size:16px;padding-bottom:12px}
[hidden]{display:none!important}
@media(max-width:590px){
body{padding:0 16px 20px;font-size:17px}
header{font-size:12px;padding:14px 0;gap:4px}
header em{font-size:17px}
h1{margin-top:22px;max-width:330px;font-size:45px}
.choices{gap:5px;margin-top:17px}
.choices button{flex:1;padding:7px 2px;font-size:13px;white-space:nowrap}
.choices .kicker{display:none}
figure{padding:15px 13px}
.key{gap:5px}
.key strong{font-size:19px}
canvas{height:123px}
.caption{font-size:11px}
.play{gap:10px}
#play{min-width:0;padding:9px 11px;font-size:13px}
#readout{font-size:15px}
.tools{display:grid;grid-template-columns:1fr 1fr;gap:7px;padding-top:12px}
.tools button{padding:8px 4px;font-size:13px}
#undo{grid-column:span 2}
.histories{grid-template-columns:1fr;gap:14px}
}
</style>
<header><em>A Light Left On</em><span>Rusty Williams McMurray</span></header>
<main>
<h1>Repair <em>before</em> attribution</h1>
<p class="lead">Can you bring two voices back together while the question of who moved stays open?</p>
<div class="choices" role="group" aria-label="Choose an example"><span class="kicker">Try a loop</span>
<button id="half">Half turn</button><button id="seven">Seven steps</button><button id="zero">In time</button></div>
<figure>
<div class="key"><strong id="take">Original mix</strong><time id="timer">0.00 / 10.88 s</time></div>
<canvas id="scope" aria-label="Waveforms of the flute and hum across one complete loop. Timing is described below." role="img"></canvas>
<div class="caption"><span style="color:#ffb488">Flute · top</span><span>32 steps · 0.34 s each</span><span style="color:#90e3d5">Hum · bottom</span></div>
<div class="play"><button id="play">▶ Play once</button><span id="readout"></span></div>
</figure>
<div class="status" aria-live="polite" id="status"></div>
<div class="tools" role="group" aria-label="Try one repair. Each begins with the original mix.">
<button id="flute">Move the flute</button><button id="hum">Move the hum</button><button id="undo">Restore example</button></div>
<section>
<h2 id="question"></h2>
<p id="intro"></p>
<div class="histories" id="histories">
<div class="history"><strong>History A · The flute moved</strong><span id="a"></span></div>
<div class="history"><strong>History B · The hum moved</strong><span id="b"></span></div>
</div>
<p id="match"></p>
<small id="detail"></small>
</section>
<details id="custom">
<summary>Choose any of the 1,024 starting pairs</summary>
<p class="method">Set where each recording starts on the same 32-step clock. Each voice has its own melody. Their written relationship holds when their starting steps match.</p>
<div class="inputs"><label>Flute<select id="x"></select></label><label>Hum<select id="y"></select></label><button id="set">Load pair</button></div></details>
<details id="math"><summary>See the measurement and its limits</summary>
<div class="method"><p id="numbers"></p>
<p>For the two known recordings, the player has a table of 32 sums of squares, one at each relative offset. It adds the two stereo tracks at their selected starts, then squares and sums all samples of the mixed loop. A unique table match supplies the offset. The two start controls generate the music. The measuring function gets only the mix.</p>
<p>Call the flute start x and the hum start y. The offset is y − x, wrapping at 32. Advance the flute by that offset or rewind the hum by it. Either action aligns the two parts. They can finish at different common starting points. Each repair starts from the untouched example.</p>
<p>The calculations use exact integers before playback gain. This works for these known digital tracks and a full loop at the calibrated levels. A microphone, volume change, background noise or unfamiliar music can invalidate the lookup. The diagrams show the separate tracks for illustration.</p>
<p>Which singer moved assumes a shared starting step followed by one advance of 1 to 31 steps. Both that advance and the shared start are hidden. If the advance alone is disclosed, the half turn is the sole ambiguous nonzero case. An external mark for the original shared start also distinguishes the two accounts.</p></div>
</details>
</main>
<footer><span>Rusty Williams McMurray</span><span>Flute and hum from <i>A Light Left On</i></span></footer>
<script>
'use strict';
const $=id=>document.getElementById(id), N=522240, S=16320, R=48000, M=N*2;
const table=CALIBRATE;
function decode(b64){
 const raw=atob(b64), z=new Int16Array(M);
 for(let i=0;i<M;i++)z[i]=raw.charCodeAt(i*2)|(raw.charCodeAt(i*2+1)<<8);
 return z;
}
const F=decode('STEM_FIRST'),H=decode('STEM_SECOND');
const mod=x=>(x%32+32)%32, steps=d=>d+' step'+(d===1?'':'s'), fmt=n=>n.toLocaleString('en-US');
function mix(x,y){
 const out=new Int32Array(M),fx=mod(x)*2*S,hy=mod(y)*2*S;
 for(let i=0;i<M;i++)out[i]=F[(i+fx)%M]+H[(i+hy)%M];
 return out;
}
function measure(z){
 let e=0;
 for(let i=0;i<z.length;i++)e+=z[i]*z[i];
 const d=table.indexOf(e);
 if(!Number.isSafeInteger(e)||d<0||table.lastIndexOf(e)!==d)throw Error('No unique energy match');
 return {e,d};
}
let x,y,a,b,d,z,ctx,source,start,raf,track='original',version=0;
const canvas=$('scope'),pen=canvas.getContext('2d'),reduce=matchMedia('(prefers-reduced-motion:reduce)');
let picture;
function paint(){
 const p=Math.min(2,devicePixelRatio||1), w=Math.round(canvas.clientWidth*p),h=Math.round(canvas.clientHeight*p);
 if(!w||!h)return;
 canvas.width=w;canvas.height=h;
 for(let k=0;k<=32;k++){
  pen.fillStyle=k%4?'#223748':'#405262';
  pen.fillRect(Math.round(k*(w-p)/32),0,p*.65,h);
 }
 for(const [arr,pos,c,color] of [[F,a,.25,'#ffb488'],[H,b,.75,'#90e3d5']]){
  pen.fillStyle=color;
  for(let i=0;i<w;i++){
   let peak=0,top=Math.floor((i+1)*N/w);
   for(let j=Math.floor(i*N/w);j<top;j++)peak=Math.max(peak,Math.abs(arr[((j+pos*S)%N)*2]));
   const dy=Math.max(p*.45,peak*h/51000);
   pen.fillRect(i,c*h-dy,1,2*dy);
  }
 }
 picture=pen.getImageData(0,0,w,h);
}
function pointer(t){
 if(!picture)return;
 pen.putImageData(picture,0,0);
 if(t!==null&&!reduce.matches){pen.fillStyle='#fff';pen.fillRect(t/10.88*canvas.width,0,3,canvas.height)}
}
function stop(){
 version++;
 if(source){source.onended=null;source.stop();source.disconnect();source=null}
 cancelAnimationFrame(raf);pointer(null);
 $('play').textContent='▶ Play once';$('timer').textContent='0.00 / 10.88 s';
}
function tick(){
 if(!source)return;
 const t=Math.min(10.88,Math.max(0,ctx.currentTime-start));
 $('timer').textContent=t.toFixed(2)+' / 10.88 s';
 pointer(t);raf=requestAnimationFrame(tick);
}
async function play(){
 if(source){stop();return}
 const token=++version;
 try{
  ctx??=new AudioContext({sampleRate:R});
  await ctx.resume();if(token!==version)return;
  const buf=ctx.createBuffer(2,N,R);
  for(let ch=0;ch<2;ch++){
   const target=buf.getChannelData(ch);
   for(let i=0;i<N;i++)target[i]=z[2*i+ch]/32768;
  }
  source=ctx.createBufferSource();source.buffer=buf;source.connect(ctx.destination);
  source.onended=()=>{if(token===version)stop()};start=ctx.currentTime+.03;
  source.start(start);$('play').textContent='■ Stop';tick();
 }catch(e){stop();$('status').textContent='Audio unavailable. You can still try the repairs and compare their measurements.'}
}
function render(which){
 stop();track=which;
 a=which==='flute'?mod(x+d):x;
 b=which==='hum'?mod(y-d):y;
 z=mix(a,b);
 const result=measure(z);
 $('take').textContent=which==='original'?'Starting mix':which==='flute'?'Flute moved':'Hum moved';
 $('readout').textContent=result.d?'Offset · '+steps(result.d):'Aligned · 0 steps';
 $('numbers').textContent='Current mix · '+fmt(result.e)+' summed squares across '+fmt(M)+' channel samples. Measured offset · '+steps(result.d)+'.';
 $('status').textContent=!d?'The voices already keep time together. Leave both where they are.':which==='original'?
 'The hum is '+steps(d)+' ahead on a circular clock. Try either repair and listen.':
 'Both voices now start at step '+a+'. The original timing between them is restored. Try the other repair to hear a different starting point.';
 for(const k of ['flute','hum']){
  $(k).disabled=d===0;
  $(k).setAttribute('aria-pressed',String(which===k));
 }
 $('flute').textContent=d?'Flute forward '+d:'Flute in time';
 $('hum').textContent=d?'Hum back '+d:'Hum in time';
 $('undo').disabled=which==='original';
 paint();
}
function load(u,v){
 x=u;y=v;d=measure(mix(x,y)).d;
 $('x').value=x;$('y').value=y;
 for(const [key,i,j] of choices)$(key).setAttribute('aria-pressed',String(i===x&&j===y));
 $('histories').hidden=!d;
 $('question').textContent=d?'Who moved first?':'When to leave it alone';
 $('intro').textContent=d?'Two different accounts explain the starting mix. The shared starting point is unknown. Count forward from 0 to 31, then wrap to 0.':
 'Both voices start at step '+x+'. Moving only one voice would take them out of time.';
 $('a').textContent='Both began at '+y+'. The flute advanced '+steps(mod(-d))+', landing at '+x+'.';
 $('b').textContent='Both began at '+x+'. The hum advanced '+steps(d)+', landing at '+y+'.';
 if(d){
  const A=mix(y+mod(-d),y),B=mix(x,x+d);
  let diff=0;
  for(let i=0;i<M;i++)if(A[i]!==B[i])diff++;
  $('match').textContent=fmt(diff)+' differences in '+fmt(M)+' channel samples.';
 }else $('match').textContent='No correction is needed.';
 $('detail').textContent=!d?'Moving both by the same amount would change the entry while preserving the relationship.':
 d===16?'Here even knowing the size of the move leaves the question open. Both singers could have moved 16 steps.':'Here the two possible advances have different sizes. Knowing the size of the original advance would distinguish them.';
 render('original');
}
const choices=[['half',0,16],['seven',5,12],['zero',8,8]];
for(const [key,u,v] of choices)$(key).onclick=()=>load(u,v);
for(let i=0;i<32;i++)for(const key of ['x','y'])$(key).add(new Option(i,i));
$('set').onclick=()=>{load(+$('x').value,+$('y').value);$('custom').open=false;$('play').focus();$('take').scrollIntoView({block:'center'})};
$('play').onclick=play;
$('flute').onclick=()=>render('flute');$('hum').onclick=()=>render('hum');$('undo').onclick=()=>render('original');
window.addEventListener('resize',paint);
window.addEventListener('pagehide',stop);
load(0,16);
</script></html>'''
for before,after in [('CALIBRATE',json.dumps([calibration[i] for i in range(32)])),('STEM_FIRST',pcm('First.wav')),('STEM_SECOND',pcm('Second.wav'))]:
    page=page.replace(before,after)
dest.write_text(page,encoding='utf-8')
print(dest,dest.stat().st_size)
