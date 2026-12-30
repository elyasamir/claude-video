"""Whole script in ONE Gemini TTS request (free tier allows few requests a day) -> assets/vo/all.wav"""
import json, base64, urllib.request, urllib.error, sys
MODEL, VOICE = sys.argv[1], "Charon"
text = "\n\n".join(x["say"] for x in json.load(open("tools/script.json")))
body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"],
        "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
try: d = json.load(urllib.request.urlopen(req, timeout=600))
except urllib.error.HTTPError as e: print(e.code, e.read()[:400].decode()); sys.exit(1)
open("assets/vo/all.wav", "wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
print("ok", MODEL)
