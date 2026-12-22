const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require(require('child_process').execSync('npm root -g').toString().trim()+'/playwright');
const esb=require('esbuild');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
await esb.build({entryPoints:['page.src.js'],bundle:true,outfile:'page.js',logLevel:'error'});
const srv=http.createServer((q,r)=>{const f=decodeURIComponent(q.url.split('?')[0]);if(f==='/'){r.setHeader('content-type','text/html');return r.end('<script src="/bake/page.js"></script>')}const p=path.normalize('/home/claude'+f);if(!p.startsWith('/home/claude/'))return r.end();fs.readFile(p,(e,d)=>{if(e){r.statusCode=404;return r.end()}r.end(d)})}).listen(8123);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('C',m.text().slice(0,300))});
await p.goto('http://localhost:8123/');await p.waitForFunction('window.ready');const meta={};
for(const j of jobs){try{const o=await p.evaluate(j=>bake(j),j);for(const k of ['color','nd','shadow'])if(o[k])fs.writeFileSync(`${out}/${j.id}.${k}.png`,Buffer.from(o[k],'base64'));delete o.color;delete o.nd;delete o.shadow;meta[j.id]=o}catch(e){console.log('FAIL',j.id,e.message.slice(0,200))}}
fs.writeFileSync(out+'/meta.json',JSON.stringify(meta));await b.close();srv.close();console.log('baked',Object.keys(meta).length)})();
