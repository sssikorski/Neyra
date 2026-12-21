"""Voiceover for Reel 01. Kokoro TTS (Apache-2.0), voice af_heart.
Model files: github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0).
Usage: python3 voiceover.py <dir-with-model-files>  -> vo/NN.wav + vo/lines.json"""
import sys, json, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
M = sys.argv[1]
LINES = [  # (id, text shown on screen, text spoken) — wording follows wisedata.sg
 ("hook1", "Your company already uses AI.", "Your company already uses AI."),
 ("hook2", "But does your AI actually know your company?", "But does your AI actually know your company?"),
 ("problem", "Separate tools. Separate data. No shared context.", "Separate tools. Separate data. No shared context."),
 ("idea", "Wise Data builds agentic intelligence around your company.", "Wise Data builds agentic intelligence, around your company."),
 ("run", "It runs on your hardware: compute and models you own.", "It runs on your hardware: compute, and models you own."),
 ("remember", "Ghostdrive Enterprise keeps company files and knowledge under defined access.", "Ghost drive Enterprise keeps company files and knowledge, under defined access."),
 ("work", "In Wise Office, AI agents prepare the work. Sending, sharing and payments wait for a person.", "In Wise Office, AI agents prepare the work. Sending, sharing and payments, wait for a person."),
 ("talk", "And OnWise, now in development, connects communication and coordination.", "And On Wise, now in development, connects communication and coordination."),
 ("result", "Run. Remember. Work. Talk. One private environment.", "Run. Remember. Work. Talk. One private environment."),
 ("brand", "Wise Data. Wisdom that runs.", "Wise Data. Wisdom that runs."),
]
k = Kokoro(f"{M}/kokoro-v1.0.onnx", f"{M}/voices-v1.0.bin")
out = []
for i, (lid, shown, spoken) in enumerate(LINES):
    a, sr = k.create(spoken, voice="af_heart", speed=1.07, lang="en-us")
    a = np.asarray(a, dtype=np.float32)
    nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 2400]   # trim silence
    sf.write(f"vo/{i:02d}_{lid}.wav", a, sr)
    out.append({"id": lid, "text": shown, "file": f"vo/{i:02d}_{lid}.wav", "dur": round(len(a) / sr, 3)})
    print(lid, out[-1]["dur"])
json.dump(out, open("vo/lines.json", "w"), indent=1)
