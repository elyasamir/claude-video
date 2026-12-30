// node render.js <folder> <lebar> <tinggi> <mode: 1 graded, 01 kedua-dua> s01 s02 ...
const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const[,,out,W,H,mode,...ids]=process.argv;fs.mkdirSync(out,{recursive:true});
const sv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0])==='/'?'index.html':decodeURIComponent(q.url));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('js')?'text/javascript':f.endsWith('html')?'text/html':'image/jpeg'});r.end(d)})}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const u='http://localhost:'+sv.address().port;
for(const id of ids){const p=await b.newPage();p.on('console',m=>{if(m.type()==='error')console.log(id,m.text().slice(0,400))});p.on('pageerror',e=>console.log(id,'ERR',e.message));p.setDefaultTimeout(170000);await p.goto(u);await p.waitForFunction('window.ok');const t=Date.now(),ms=[...mode].map(Number);
const isP=id.includes('.');const r=await p.evaluate(([a,w,h,m,P])=>P?photo(a,w,h,m):shot(a,w,h,m),[id,+W,+H,ms,isP]).catch(e=>(console.log(id,'FAIL',e.message.slice(0,300)),[]));
r.forEach((d,i)=>fs.writeFileSync(`${out}/${path.basename(id).replace(/\.\w+$/,'')}${ms[i]?'':'_raw'}.jpg`,Buffer.from(d.split(',')[1],'base64')));console.log(id,((Date.now()-t)/1e3).toFixed(1)+'s');await p.close();}
await b.close();sv.close()});
