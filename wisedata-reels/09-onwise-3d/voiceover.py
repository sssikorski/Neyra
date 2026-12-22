"""Voiceover for Reel 09 — OnWise (review of OnWise Pro features, the product is named just "OnWise").
Sources: the OnWise Light prototype artifact and its in-app guide "About OnWise" (Deals in chat, Decisions, Agents in your chats,
Promises, Meetings in chats, Control and privacy); encryption claims per Wise Data docs (Ghost Drive hybrid X25519 + ML-KEM-768 for shared files).
Script approved by the user on 21 Dec 2026.
Usage: python3 voiceover.py <dir-with-model-files>"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

SCRIPT = {
 "intro": [("This is OnWise: one messenger for your team, your clients and your own AI departments, from Finance to Sales.", None)],
 "decisions": [("By morning, your agents have summarised the meetings, found the promises and drafted the replies, and everything that needs your answer waits in one list, money and risk first.", None)],
 "client": [("Open a client, and OnWise shows where things stand: the deal, what you owe, and who is late, with a reminder already drafted in your voice.", None)],
 "share": [("When their office asks for your numbers, you choose exactly what leaves.", None), ("The rest stays in your office, and every share is logged.", None)],
 "times": [("Rina wants a call, so you send three free times, and the one she picks lands in both calendars.", "Reena wants a call, so you send three free times, and the one she picks lands in both calendars.")],
 "deal": [("A new deal opens right in the chat, with its terms in one card and the limits inside which your agent may settle for you.", None)],
 "ask": [("And when you simply ask what needs you today, OnWise clears it in one go, once you say OK.", "And when you simply ask what needs you today, OnWise clears it in one go, once you say okay.")],
 "secure": [("Messages, calls, deals and documents on OnWise are encrypted, and the files you share are protected with hybrid post-quantum encryption.", None)],
 "result": [("OnWise. You talk. Your agents talk. Work moves.", "On Wise. You talk. Your agents talk. Work moves.")],
 "brand": [("Wise Data. See how it works at wisedata.sg.", "Wise Data. See how it works, at wise data dot S G.")],
}
PAUSE = .28   # between sentences inside one cue

k = Kokoro(f"{sys.argv[1]}/kokoro-v1.0.onnx", f"{sys.argv[1]}/voices-v1.0.bin")
out = []
for i, (cue, sents) in enumerate(SCRIPT.items()):
    parts, segs, t = [], [], 0.0
    for shown, spoken in sents:
        a, sr = k.create(spoken or shown, voice="af_heart", speed=1.07, lang="en-us")
        a = np.asarray(a, np.float32); nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 1200]
        if parts: parts.append(np.zeros(int(PAUSE * sr), np.float32)); t += PAUSE
        segs.append({"text": shown, "start": round(t, 3), "dur": round(len(a) / sr, 3)}); t += len(a) / sr; parts.append(a)
    audio = np.concatenate(parts + [np.zeros(int(.05 * sr), np.float32)])
    f = f"vo/{i:02d}_{cue}.wav"; sf.write(f, audio, sr)
    out.append({"id": cue, "file": f, "dur": round(len(audio) / sr, 3), "sentences": segs})
    print(f"{cue:9s} {out[-1]['dur']:.2f}s")
json.dump(out, open("vo/lines.json", "w"), indent=1, ensure_ascii=False)
print("speech total", round(sum(o["dur"] for o in out), 2))
