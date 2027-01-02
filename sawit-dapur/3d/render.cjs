// node render.cjs <folder> <lebar> <tinggi> frames            -> semua frame video (boleh sambung semula), 24fps
// node render.cjs <folder> <lebar> <tinggi> s01@2 s09@8.5 ... -> frame terpilih
const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const FPS=24,TL=JSON.parse(fs.readFileSync(__dirname+'/timeline.json'));
// BAHAGIAN=0/3 : pecahkan kerja kepada beberapa proses
const[pi,pn]=(process.env.BAHAGIAN||"0/1").split("/").map(Number);
const[,,out,W,H,...a]=process.argv;fs.mkdirSync(out,{recursive:true});let jobs={};
if(a[0]==='frames'){const only=a.slice(1);TL.forEach(([id,s,d,q],i)=>{if(only.length&&!only.includes(id))return;const e=s+(q?q/FPS:d);for(let n=Math.round(s*FPS);n<Math.round(e*FPS);n++){const f=`${out}/${String(n).padStart(5,'0')}.jpg`;if(n%pn===pi&&!fs.existsSync(f))(jobs[id]??=[]).push([n/FPS-s,n,f]);}});}
else a.forEach(x=>{const[id,t]=x.split('@');(jobs[id]??=[]).push([+t,7,`${out}/${id}_${(+t).toFixed(1).padStart(4,'0')}.jpg`]);});
const sv=http.createServer((q,r)=>{const f=path.join(__dirname,q.url==='/'?'index.html':q.url);fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('js')?'text/javascript':'text/html'});r.end(d)})}).listen(0,async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const id in jobs){const p=await b.newPage();p.on('pageerror',e=>console.log(id,'ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log(id,m.text().slice(0,300)));await p.goto('http://localhost:'+sv.address().port);await p.waitForFunction('window.ok');const t0=Date.now();
try{await p.evaluate(([i,w,h,d])=>load(i==='end'?'q11':i,w,h,d),[id,+W,+H,(TL.find(x=>x[0]===id)||[0,0,6])[2]]);for(const[t,n,f]of jobs[id]){const d=await p.evaluate(([t,n])=>frame(t,n),[t,n]);fs.writeFileSync(f+'.tmp',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(f+'.tmp',f);}}catch(e){console.log(id,'FAIL',e.message.slice(0,400));}
console.log(id,jobs[id].length,((Date.now()-t0)/jobs[id].length/1e3).toFixed(2)+'s/frame');await p.close();}
await b.close();sv.close()});
