"""Word timestamps for each voice line -> work/words.json. usage: python3 tools/asr.py [ids]"""
import numpy as np, subprocess, json, sys, os
from faster_whisper import WhisperModel
m = WhisperModel("small", compute_type="int8")
os.makedirs("work", exist_ok=True)
out = json.load(open("work/words.json")) if os.path.exists("work/words.json") else {}
ids = sys.argv[1:] or [l["id"] for l in json.load(open("tools/script.json"))]
for f in ids:
    a = np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"assets/vo/{f}.wav","-f","s16le","-ac","1","-ar","16000","-"]), np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, language="ms", word_timestamps=True)
    out[f] = [{"w": w.word.strip(), "s": round(w.start,2), "e": round(w.end,2)} for s in segs for w in s.words]
    print(f, round(len(a)/16000,2), " ".join(x["w"] for x in out[f]), flush=True)
json.dump(out, open("work/words.json","w"), ensure_ascii=False, indent=0)
