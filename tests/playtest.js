// Automated playthrough of THE BUNGALOW on desktop (keyboard) and phone (touch).
// A bot walks the level (it holds still until each Interact press has landed) using the game's own collision map, then the test checks
// scoring, the dog escape + treat lure, flyer scatter, and Play Again.
// Run: npm install && npx playwright install chromium && npm test
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const URL = 'file://' + path.resolve(__dirname, '..', 'index.html');
const SHOTS = path.join(__dirname, 'shots'); fs.mkdirSync(SHOTS, { recursive: true });

const BOT = `window.BOT=(plan)=>new Promise(res=>{const O=window.OH;let step=0,path=null,rp=0,log=[],waitT=0;
 function bfs(tx,ty){const S=O.S,sol=O.solids(),G=3,key=(x,y)=>x+','+y,sx=Math.round(S.p.x/G),sy=Math.round(S.p.y/G),q=[[sx,sy]],prev={[key(sx,sy)]:null};let found=null,bd=1e9,bn=null;
  const bad=(x,y)=>O.hit(x,y,sol)||O.hit(x+1.5,y,sol)||O.hit(x-1.5,y,sol)||O.hit(x,y+1.5,sol)||O.hit(x,y-1.5,sol);
  while(q.length){const[x,y]=q.shift();const d=Math.hypot(x*G-tx,y*G-ty);if(d<bd){bd=d;bn=[x,y]}if(d<3){found=[x,y];break}
   for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]]){const nx=x+dx,ny=y+dy,k=key(nx,ny);if(k in prev)continue;if(bad(nx*G,ny*G))continue;prev[k]=[x,y];q.push([nx,ny])}}
  let n=found||bn;const out=[];while(n){out.unshift([n[0]*G,n[1]*G]);n=prev[key(n[0],n[1])]}return out}
 function tick(){const S=O.S;if((window.__acked|0)<(window.__press|0)&&S.mode==='play'){O.inp.x=O.inp.y=0;return requestAnimationFrame(tick)}if(step>=plan.length||S.mode!=='play'){O.inp.x=O.inp.y=0;res({step,log});return}
  const st=plan[step];
  if(st.until){O.inp.x=O.inp.y=0;if(new Function('S','return '+st.until)(S)){log.push(st.name);step++;path=null}return requestAnimationFrame(tick)}
  let tx=st.x,ty=st.y;if(st.dog){tx=S.dog.x;ty=S.dog.y+3}
  rp--;if(!path||(st.dog&&rp<=0)){path=bfs(tx,ty);rp=12}
  if(Math.hypot(S.p.x-tx,S.p.y-2-ty)<(st.dog?13:7)||!path.length){O.inp.x=O.inp.y=0;
   if(st.waitBuyers&&!S.by.every(b=>Math.hypot(b.x-S.p.x,b.y-S.p.y)<44))return requestAnimationFrame(tick);
   if(st.press){const it=O.curIT();if(!it||(st.id&&it.id!==st.id)){if(++waitT<240)return requestAnimationFrame(tick);log.push('MISS '+st.name)}else{window.__press++;log.push(st.name)}waitT=0}
   else log.push(st.name);step++;path=null;return requestAnimationFrame(tick)}
  while(path.length&&Math.hypot(path[0][0]-S.p.x,path[0][1]-S.p.y)<2)path.shift();
  if(path.length){const[px,py]=path[0],dx=px-S.p.x,dy=py-S.p.y,m=Math.hypot(dx,dy)||1;O.inp.x=dx/m;O.inp.y=dy/m}
  requestAnimationFrame(tick)}
 tick()});`;

const P = (name, x, y, extra = {}) => ({ name, x, y, press: true, id: name, ...extra });
const SETUP = [P('lock', 100, 346), P('gate', 206, 206), P('blinds', 20, 270), P('laundry', 70, 272), P('basket', 151, 172), P('valve', 112, 118),
  P('treat', 22, 152), { name: 'dog', dog: true, press: true, id: 'dog' }, P('flyers', 48, 184), P('table', 111, 314), P('sign', 124, 410), P('spot', 132, 386)];
const TOUR = [{ name: 'buyers', until: "S.phase==='arrive'&&S.by[0].wait" }, P('greet', 88, 384), { name: 'talk', until: '!S.lines.length' },
  P('t_yard', 78, 104, { waitBuyers: true }), { name: 'talk2', until: '!S.lines.length' }, P('t_live', 92, 300, { waitBuyers: true })];
const LURE = [P('lock', 100, 346), { name: 'escaped', until: "S.dog.st==='out'" }, P('treat', 22, 152), { name: 'reach', dog: true },
  { name: 'follow', until: "S.dog.st==='follow'" }, { name: 'home', x: 116, y: 290 }, { name: 'close', until: 'Math.hypot(S.dog.x-S.p.x,S.dog.y-S.p.y)<24' },
  { name: 'give', dog: true, press: true, id: 'dog' }, { name: 'bed', until: "S.dog.st==='bed'" }];

let failures = 0;
const check = (ok, msg) => { console.log((ok ? '  ok   ' : '  FAIL ') + msg); if (!ok) failures++; };

async function play(browser, label, plan, mobile, speed = 1) {
  const ctx = await browser.newContext(mobile ? { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 } : { viewport: { width: 620, height: 820 } });
  const page = await ctx.newPage(); const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto(URL); await page.waitForTimeout(600);
  await page.screenshot({ path: path.join(SHOTS, label + '_title.png') });
  if (mobile) await page.tap('#menu button'); else await page.keyboard.press('Space');
  // the START button opens the front door before the game begins
  await page.waitForFunction(() => window.OH.S.mode === 'play', null, { timeout: 5000 }); await page.waitForTimeout(250);
  await page.addScriptTag({ content: BOT });
  await page.evaluate(s => { window.OH.speed = s; window.__press = 0; window.__acked = 0; window.__res = null; }, speed);
  await page.evaluate(plan => { window.BOT(plan).then(r => window.__res = r); }, plan);
  let pressed = 0; const t0 = Date.now();
  while (true) {
    // read the result first, then deliver every press the bot asked for, so the last one is never dropped
    const r = await page.evaluate(() => window.__res);
    const n = await page.evaluate(() => window.__press);
    while (pressed < n) { if (mobile) await page.tap('#actB'); else await page.keyboard.press('Space'); pressed++; await page.evaluate(k => window.__acked = k, pressed); }
    if (r) break;
    if (Date.now() - t0 > 200000) { check(false, label + ': bot timed out'); break; }
    await page.waitForTimeout(30);
  }
  return { page, ctx, errors };
}

async function finishAndRetry(page, label, mobile) {
  for (let i = 0; i < 900 && await page.evaluate(() => window.OH.S.mode) !== 'results'; i++) await page.waitForTimeout(100);
  await page.waitForTimeout(1600);
  const res = await page.evaluate(() => window.OH.S.res);
  if (!res) { check(false, label + ': never reached the results screen'); return { ready: -1, yard: -1, tot: -1, out: -1 }; }
  await page.screenshot({ path: path.join(SHOTS, label + '_results.png') });
  if (mobile) await page.tap('#menu button'); else await page.keyboard.press('Space');
  await page.waitForTimeout(300);
  const again = await page.evaluate(() => ({ mode: OH.S.mode, x: OH.S.p.x, y: OH.S.p.y, key: OH.S.key, clk: OH.S.clk, sign: OH.S.sign.st, dog: OH.S.dog.st }));
  check(again.mode === 'play' && again.x === 85 && again.y === 348 && !again.key && again.clk === 0 && again.sign === 'inside' && again.dog === 'roam', label + ': Play Again resets to the porch');
  return res;
}

(async () => {
  const browser = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  for (const mobile of [false, true]) {
    const label = mobile ? 'phone' : 'desktop';
    console.log(label + ': full prepared run');
    const { page, ctx, errors } = await play(browser, label, SETUP.concat(TOUR), mobile);
    const res = await finishAndRetry(page, label, mobile);
    check(res.ready === 4 && res.yard === 2, label + ': house ready 4/4, dog and yard 2/2 (' + res.ready + ', ' + res.yard + ')');
    check(res.tot >= 9 && res.out === 0, label + ': OFFER INCOMING (' + res.tot + '/10)');
    check(errors.length === 0, label + ': no page errors ' + errors.join(' | '));
    await ctx.close();
  }
  console.log('desktop: messy run (keys only)');
  { const { page, ctx } = await play(browser, 'messy', [P('lock', 100, 346), ...TOUR.slice(0, 3), P('t_live', 92, 300, { waitBuyers: true }), { name: 't', until: '!S.lines.length' }, P('t_nook', 46, 198, { waitBuyers: true })], false, 2);
    const res = await finishAndRetry(page, 'messy', false); check(res.out === 2 && res.ready === 0, 'messy: THEY\'RE STILL LOOKING (' + res.tot + '/10)'); await ctx.close(); }
  console.log('desktop: dog escape + treat lure');
  { const { page, ctx } = await play(browser, 'lure', LURE, false, 1.5);
    const st = await page.evaluate(() => ({ dog: OH.S.dog.st, esc: OH.S.dogEscaped, safe: OH.dogSafe() }));
    check(st.esc && st.dog === 'bed' && st.safe, 'lure: Biscuit escaped, was lured home with a treat and is safe'); await ctx.close(); }
  console.log('desktop: early prevention');
  { const { page, ctx } = await play(browser, 'prevent', [P('lock', 100, 346), P('gate', 206, 206), P('valve', 112, 118), { name: 'after', until: 'S.clk>37' }], false, 2);
    const st = await page.evaluate(() => ({ g: OH.S.gateOpen, s: OH.S.sprOn, d: OH.S.dog.st }));
    check(!st.g && !st.s && st.d === 'roam', 'prevent: latched gate and timer stay off at the 35-second event'); await ctx.close(); }
  console.log('desktop: flyers scatter when she slips through sprinklers');
  { const { page, ctx } = await play(browser, 'slip', [P('lock', 100, 346), P('flyers', 48, 184), { name: 'yard', x: 30, y: 125 }, { name: 'on', until: 'S.sprOn' }], false);
    await page.evaluate(() => { OH.S.p.dash = .3; OH.inp.y = -1; }); await page.waitForFunction(() => OH.S.p.dash <= 0 || OH.S.p.slip > 0, null, { timeout: 10000 }); await page.waitForTimeout(100); await page.evaluate(() => { OH.inp.y = 0; });
    const piles = await page.evaluate(() => OH.S.flyers.piles.map(p => [p.x, p.y]));
    check(piles.length === 3, 'slip: three flyers scattered');
    for (let i = 0; i < 3; i++) { const pp = await page.evaluate(() => OH.S.flyers.piles.map(p => [p.x, p.y])); if (!pp.length) break;
      await page.evaluate(plan => { window.__res = null; window.__press = 0; window.__acked = 0; window.BOT(plan).then(r => window.__res = r); }, [{ name: 'pile', x: pp[0][0], y: pp[0][1], press: true }]);
      for (let k = 0; k < 400; k++) { const done = await page.evaluate(() => window.__res); if (await page.evaluate(() => window.__press) > 0) { await page.keyboard.press('Space'); await page.evaluate(() => { window.__press = 0; window.__acked = 0; }); } if (done) break; await page.waitForTimeout(30); } await page.waitForTimeout(100); }
    check(await page.evaluate(() => OH.S.flyers.held === 3 && OH.S.hold === 'flyers'), 'slip: all three flyers recovered'); await ctx.close(); }
  await browser.close();
  console.log(failures ? failures + ' check(s) failed' : 'All checks passed');
  process.exit(failures ? 1 : 0);
})();
