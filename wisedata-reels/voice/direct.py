"""Records every line of a reel in several takes, each with its own direction from emotion.json.
The narrator is the synthetic voice of Reel 10: narrator.pt is its voice print (Qwen3-TTS Base speaker encoder),
placed over a stock voice of Qwen3-TTS-12Hz-1.7B-CustomVoice (Apache 2.0), the model that follows written directions.
Usage: python direct.py REEL_FOLDER OUT_FOLDER [seeds, e.g. 1,2,3] [ids, e.g. hook,buy2] [weights folder]"""
import sys, os, json, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
here = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1:] + [""] * 5
R = json.load(open(f"{a[0]}/emotion.json")); seeds = [int(s) for s in (a[2] or "1,2,3").split(",")]; only = a[3].split(",") if a[3] else None
TAIL = " Natural human storyteller speaking to one person, never an announcer."
torch.set_num_threads(int(os.environ.get("THREADS", 2)))
m = Qwen3TTSModel.from_pretrained(a[4] or "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice", device_map="cpu", dtype=torch.bfloat16)
E = m.model.talker.get_input_embeddings().weight
with torch.no_grad(): E[m.model.config.talker_config.spk_id["ryan"]] = torch.load(f"{here}/narrator.pt").to(E.dtype)
for s in seeds:
    for r in R:
        if (only and r["id"] not in only) or os.path.exists(f"{a[1]}/e_{r['id']}_{s}.wav"): continue      # a take that exists is kept
        torch.manual_seed(s); limit = int(12.5 * (len(r["text"].split()) / r["pace"] * 1.9 + 2.5))      # stops a take that will not end
        w, sr = m.generate_custom_voice(text=r.get("say", r["text"]).replace("wisedata.sg", "wise data dot S G"), speaker="ryan", language="English", instruct=r["direction"] + TAIL, max_new_tokens=limit)
        sf.write(f"{a[1]}/e_{r['id']}_{s}.wav", w[0], sr); print(r["id"], s, round(len(w[0]) / sr, 1), "s", flush=True)
