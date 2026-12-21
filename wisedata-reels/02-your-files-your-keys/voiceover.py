"""Voiceover for Reel 02 — Your Files. Your Keys. Kokoro TTS (Apache-2.0), voice af_heart.
Model files: github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0).
Every claim is an approved line from .agents/product-marketing.md (Differentiation, Proof Points, Words to avoid).
Usage: python3 voiceover.py <dir-with-model-files>  -> vo/NN_<cue>.wav + vo/lines.json"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("When you upload a file to most clouds, the company that stores it keeps the key as well.", None)],
 "hook2": [("So if their servers are breached, your files can be too.", None)],
 "turn": [("Wise Office works the other way round.", None)],
 "seal": [("Every file is cut into blocks and sealed on your device, before it goes anywhere.", None)],
 "key": [("The key is made on your device too, from your passkey or 24 words, and it is never sent to us.",
          "The key is made on your device too, from your passkey or twenty-four words, and it is never sent to us.")],
 "share": [("When you share a file, its key is wrapped in hybrid post-quantum encryption, because data stolen today could be decrypted tomorrow.", None)],
 "cipher": [("So all we ever hold of your files is ciphertext.", "So all we ever hold of your files is cipher text."),
            ("There are no accounts to search, and no keys to hand over.", None)],
 "own": [("Not even we can open them. Only you can.", None)],
 "result": [("Your files. Your keys.", None)],
 "brand": [("Wise Office by Wise Data. See how it works at wisedata.sg.", "Wise Office, by Wise Data. See how it works, at wise data dot S G.")],
}
PAUSE = .28   # between sentences inside one cue

k = Kokoro(f"{sys.argv[1]}/kokoro-v1.0.onnx", f"{sys.argv[1]}/voices-v1.0.bin")
out = []
for i, (cue, sents) in enumerate(SCRIPT.items()):
    parts, segs, t = [], [], 0.0
    for shown, spoken in sents:
        a, sr = k.create(spoken or shown, voice="af_heart", speed=1.0, lang="en-us")
        a = np.asarray(a, np.float32); nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 1200]
        if parts: parts.append(np.zeros(int(PAUSE * sr), np.float32)); t += PAUSE
        segs.append({"text": shown, "start": round(t, 3), "dur": round(len(a) / sr, 3)}); t += len(a) / sr; parts.append(a)
    audio = np.concatenate(parts + [np.zeros(int(.05 * sr), np.float32)])
    f = f"vo/{i:02d}_{cue}.wav"; sf.write(f, audio, sr)
    out.append({"id": cue, "file": f, "dur": round(len(audio) / sr, 3), "sentences": segs})
    print(f"{cue:9s} {out[-1]['dur']:.2f}s")
json.dump(out, open("vo/lines.json", "w"), indent=1, ensure_ascii=False)
print("speech total", round(sum(o["dur"] for o in out), 2))
