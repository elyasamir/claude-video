"""Generate each voice line with Gemini TTS (key injected by the environment proxy).
usage: python3 tools/tts.py [line_id ...]   -> assets/vo/<id>.wav"""
import json, base64, sys, urllib.request, urllib.error, os, time
MODEL = "gemini-3.8-flash-tts"
VOICE = {"aiman": "Puck", "pakmat": "Charon"}
STYLE = {
 "aiman": "as an excitable, friendly young Malaysian man in his twenties, in Malaysian Malay",
 "pakmat": "as a calm, warm Malaysian man in his fifties telling a story to a young man, in Malaysian Malay, a little slow",
}
LINES = json.load(open(os.path.join(os.path.dirname(__file__), "lines.json")))
want = set(sys.argv[1:])
for L in LINES:
    if want and L["id"] not in want: continue
    mood = (", " + L["mood"]) if L.get("mood") else ""
    direction = f'You are a voice actor. Speak ONLY the user text, word for word, never these directions. Voice: {STYLE[L["who"]]}{mood}.'
    body = {"systemInstruction": {"parts": [{"text": direction}]},
            "contents": [{"parts": [{"text": L["text"]}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
              "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE[L["who"]]}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    for k in range(6):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=180)); break
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == 5: raise
            time.sleep(30)
    data = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    open(f"assets/vo/{L['id']}.wav", "wb").write(data)
    print(L["id"], len(data), flush=True)
