# susun frame setiap babak ikut masa suara -> assets/sawit-3d.mp4 ;  python3 tools/sambung.py <folder frame>
import json,os,sys,subprocess
F=sys.argv[1];os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
m=json.load(open("work/mula.json"))["mula"];t={x[0]:x for x in json.load(open("3d/timeline.json"))};D=F+"_susun";os.makedirs(D,exist_ok=True);n=0
for k in m:
    _,s,_,q=t[k];assert n==round(m[k]*24),k
    for i in range(q):
        p=f"{D}/{n:05d}.jpg";os.path.lexists(p) and os.remove(p);src=f"{F}/{round(s*24)+i:05d}.jpg";assert os.path.exists(src),src;os.symlink(src,p);n+=1
print(n,"frame");subprocess.check_call(f"ffmpeg -v error -y -framerate 24 -i {D}/%05d.jpg -c:v libx264 -crf 15 -preset fast -g 24 -pix_fmt yuv420p -movflags +faststart assets/sawit-3d.mp4",shell=True)
