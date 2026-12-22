"""Voiceover for Reel 10. One continuous take, so the intonation runs through the whole story.
Model: Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache 2.0). The voice is designed from the description below, it copies no real person.
Setup: python 3.12 venv, `pip install qwen-tts faster-whisper soundfile`, weights from huggingface.co.
Usage: python voiceover.py woman|man SEED   -> vo/take.wav, then python align.py, python timeline.py"""
import sys, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
VOICE = {
 "woman": "A warm, confident woman in her late thirties with a natural American accent, speaking like a founder telling a true story to one person across the table. Low-mid pitch, relaxed breath, real pauses, slight smile, unhurried but moving forward. Conversational, never announcer-like.",
 "man": "A calm, warm man in his forties with a neutral international English accent, slightly low and textured voice, speaking quietly and closely like a documentary narrator who knows the subject first-hand. Natural breaths, varied rhythm, sincere, conversational, never announcer-like."}
TEXT = open("script.txt").read().strip().replace("wisedata.sg", "wise data dot S G")
if __name__ == "__main__":
    torch.manual_seed(int(sys.argv[2]))
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.bfloat16)
    w, sr = m.generate_voice_design(text=TEXT, instruct=VOICE[sys.argv[1]], language="English")
    sf.write("vo/take.wav", w[0], sr)
