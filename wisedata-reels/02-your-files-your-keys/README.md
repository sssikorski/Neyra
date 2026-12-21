# Reel 02 — Your Files. Your Keys.

`WiseData_Reel02_Your-Files-Your-Keys_1080x1920.mp4`. Instagram Reels, 9:16, 1080×1920, 30 fps, 49.1 s, −14 LUFS.

**Цель ролика.** Показать главное отличие Wise Data — ключи у клиента — и точно подать пост-квантовую защиту при шеринге.
**Аудитория.** Руководители и IT/security юрфирм, family offices, финансов (см. `.agents/product-marketing.md`).
**Действие зрителя.** Перейти на wisedata.sg (устный и экранный призыв в финале).

## Сценарий (каждое утверждение — одобренная формулировка из документа позиционирования)

| Сцена | Текст за кадром | Что на экране |
|---|---|---|
| Хук | When you upload a file to most clouds, the company that stores it keeps the key as well. | Контракт улетает в «их облако», рядом повисает ключ: FILE AND KEY IN ONE PLACE |
| Проблема | So if their servers are breached, your files can be too. | Взлом: стойка краснеет, курсор берёт ключ, файл открыт — READABLE |
| Поворот | Wise Office works the other way round. | Перемотка, вспышка, появляется ваше устройство |
| Запечатывание | Every file is cut into blocks and sealed on your device, before it goes anywhere. | Файл режется на блоки, каждый запечатан (AES-256-GCM), блоки уходят уже зашифрованными |
| Ключ | The key is made on your device too, from your passkey or 24 words, and it is never sent to us. | Passkey, 24 слова сворачиваются в ключ; путь к серверу Wise Data перекрыт — NEVER SENT TO US |
| Шеринг | When you share a file, its key is wrapped in hybrid post-quantum encryption, because data stolen today could be decrypted tomorrow. | Ключ в двух кольцах X25519 + ML-KEM-768 летит коллеге; украденная копия (HARVEST NOW, DECRYPT LATER) не вскрывается — BOTH LAYERS MUST BREAK |
| Наша сторона | So all we ever hold of your files is ciphertext. There are no accounts to search, and no keys to hand over. | Серверы Wise Data с шифротекстом; курсор отскакивает; NO ACCOUNTS TO SEARCH · NO KEYS TO HAND OVER |
| Только вы | Not even we can open them. Only you can. | Замок на нашей стороне, большой ключ — ONLY YOU |
| Итог | Your files. Your keys. | Крупный заголовок |
| Бренд + CTA | Wise Office by Wise Data. See how it works at wisedata.sg. | Иконка Wise Office, логотип Wise Data, wisedata.sg |

**Проверка формулировок.** «Hybrid post-quantum» относится только к шерингу, как на сайте (X25519 + ML-KEM-768, NIST FIPS 203). Слов «fully», «quantum-proof», «unhackable» в ролике нет. «Not even we can open them» соответствует Trust Center: «nobody, including Wise Data, can open that user’s data».

## Сборка
```
python3 voiceover.py <папка с kokoro-v1.0.onnx и voices-v1.0.bin>   # vo/*.wav + vo/lines.json
python3 timeline.py                                                  # timeline.json + out/vo_track.wav
python3 music.py                                                     # out/music_sfx.wav (оригинальная музыка + SFX)
node render.mjs [--stills 1,5,9]                                     # out/video_silent.mp4 или кадры
ffmpeg -i out/video_silent.mp4 -i out/vo_track.wav -i out/music_sfx.wav -filter_complex \
 "[1:a]highpass=f=80,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,volume=4dB,aecho=0.8:0.5:40|70:0.12|0.07[v];[2:a]volume=-4dB[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest WiseData_Reel02_Your-Files-Your-Keys_1080x1920.mp4
```
Голос — Kokoro TTS (Apache-2.0), af_heart. Музыка и звуки синтезированы кодом, без сторонних сэмплов.

## Проверки
1472 кадра, 49.07 с; −14.0 LUFS, пик −1.3 dBFS; без чёрных кадров (первый кадр уже с контентом) и без зависаний. Субтитры: правило «одна строка или баланс до 70/30», длинные фразы делятся по запятой.

## v2 — motion pass (after review)

Rebuilt the scene with the motion skills in `.claude/skills` (motion-art-direction, animation-principles, javascript-animation).

- **Motion language ("premium tech", calm and sharp):** elements enter on cubic-bezier(.22,1,.36,1) over 0.4 s and exit on (.7,0,.84,0) over 0.3 s; moves use (.65,0,.35,1) over 0.8 s; staggers are 25–60 ms and radiate from the focal point. No overshoot, no random jitter, at most 30 px of travel. One hero per frame. A scene leaves before the next one arrives, and top cards never overlap. The one "wow" moment is the rewind.
- **Fixes from review:**
  - Block grid is a clean 4×5, clipped to the screen; columns leave in order.
  - Fingerprint is a proper ridge print: nested open loops with breaks.
  - The Wise Data server is large; the phone moves aside for it.
  - "NEVER SENT / TO US" sits under the server.
  - Hook composition fills the frame.
  - No dashed upload trail.
  - Frame 0 shows the scene.
- **Layout check:** `node render.mjs --layout` samples every 0.1 s. It reports text that leaves the frame (12 px margin), text-on-text collisions, and text straddling an object's edge. Two hits remain, and both are intended: the document flying into the rack at 1.2 s.
- QA:
  - 1472 frames, 49.07 s
  - −14.0 LUFS, peak −1.4 dBFS
  - no black or frozen segments
