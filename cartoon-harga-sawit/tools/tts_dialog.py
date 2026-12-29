"""Whole dialogue in one Gemini multi-speaker TTS call -> assets/vo/dialog.wav"""
import json, base64, urllib.request, urllib.error, time
MODEL = "gemini-3.8-flash-tts"
L = json.load(open("tools/lines.json"))
name = {"aiman": "Aiman", "pakmat": "PakMat"}
head = ("TTS the following conversation in Malaysian Malay between Aiman and PakMat. "
        "Aiman is an excitable, friendly young man in his twenties. PakMat is a calm, warm oil palm "
        "smallholder in his fifties who speaks a little slower. Relaxed, friendly tone:\n")
text = head + "\n".join(f'{name[x["who"]]}: {x["text"]}' for x in L)
parts = [{"text": x["text"], "speechMetadata": {"speaker": name[x["who"]]}} for x in L]
body = {"contents": [{"parts": parts}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
            {"speaker": "Aiman", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Puck"}}},
            {"speaker": "PakMat", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}}]}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
for k in range(6):
    try: d = json.load(urllib.request.urlopen(req, timeout=300)); break
    except urllib.error.HTTPError as e:
        if e.code != 429 or k == 5: print(e.read()[:400]); raise
        time.sleep(30)
open("assets/vo/dialog.wav", "wb").write(base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
print("ok")
