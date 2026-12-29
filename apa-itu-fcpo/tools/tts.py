"""One Gemini TTS call per script line, plain text only (directions would be read aloud). -> assets/vo/<id>.wav"""
import json, base64, urllib.request, urllib.error, time, sys, os
MODEL, VOICE = "gemini-3.8-flash-tts", "Fenrir"
os.makedirs("assets/vo", exist_ok=True)
S = [x for x in json.load(open("tools/script.json")) if len(sys.argv) < 2 or x["id"] in sys.argv[1:]]
for x in S:
    body = {"contents": [{"parts": [{"text": x["say"]}]}], "generationConfig": {"responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    for k in range(8):
        try: d = json.load(urllib.request.urlopen(req, timeout=300)); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or k == 7: print(e.read()[:300]); raise
            time.sleep(30)
    open(f"assets/vo/{x['id']}.wav", "wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
    print("ok", x["id"], flush=True)
