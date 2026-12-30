import numpy as np,subprocess,json
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8")
a=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i","assets/vo/all.wav","-f","s16le","-ac","1","-ar","16000","-"]),np.int16).astype(np.float32)/32768
s,_=m.transcribe(a,language="ms",word_timestamps=True)
w=[{"w":x.word.strip(),"s":round(x.start,2),"e":round(x.end,2)} for g in s for x in g.words]
json.dump(w,open("work/words.json","w"),ensure_ascii=False)
print(' '.join(f"{x['w']}@{x['s']}" for x in w))
