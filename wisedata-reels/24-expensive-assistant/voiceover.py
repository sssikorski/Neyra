"""Voiceover for Reel 24, in the narrator voice of Reel 10.
Qwen3-TTS-12Hz-1.7B-Base (Apache 2.0) continues the voice of ../10-contract/vo/take.wav, which is itself synthetic: no real person is copied.
Usage: python voiceover.py SEED TEXT.txt OUT.wav [weights folder]"""
import sys, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
REF = "Last night, a contract you meant to cancel renewed itself for another year. The notice date was on page fourteen, in a folder nobody had opened since the day it was signed."
TEXT = open(sys.argv[2]).read().strip().replace("wisedata.sg", "wise data dot S G").replace("OnWise", "On Wise")
torch.set_num_threads(2); torch.manual_seed(int(sys.argv[1]))
a, sr = sf.read("../10-contract/vo/take.wav", dtype="float32")
m = Qwen3TTSModel.from_pretrained(sys.argv[4] if len(sys.argv) > 4 else "Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.bfloat16)
w, sr = m.generate_voice_clone(text=TEXT, language="English", ref_audio=(a[:int(10.35 * sr)], sr), ref_text=REF, non_streaming_mode=True)
sf.write(sys.argv[3], w[0], sr); print(sys.argv[3], round(len(w[0]) / sr, 1), "s")
