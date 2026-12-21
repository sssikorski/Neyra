# Reel 01 — What Is Wise Data? (v4: stronger security story, market stats, caption rule)

**Формат:** WISE DATA EXPLAINED · Instagram Reels · 9:16 · ~68 s
**Файл:** `WiseData_Reel01_What-Is-WiseData_1080x1920.mp4`

## Что изменилось в v2
- Женская озвучка (Kokoro TTS, голос `af_heart`, лицензия Apache-2.0), субтитры подсвечиваются по словам синхронно с голосом.
- Оригинальный музыкальный трек (100 BPM, D minor, Dm–Bb–F–C), дроп ровно в момент «сборки» инструментов в компанию; музыка приглушается под голосом.
- Фирменный стиль wisedata.sg: цвета (`#05070D`, `#2C55F0`, `#7B97FF`, `#013FFD`), шрифты Inter Tight / IBM Plex Sans / IBM Plex Mono, логотипы Wise Data, Ghostdrive, Wise Office, OnWise (`../brand/`).
- Насыщенный визуал: камера (наезды на каждый слой), частицы с параллаксом, свет и bloom, ударная волна, финальная «башня» из четырёх слоёв, световой блик по логотипу.

## Сценарий v4 (озвучка = субтитры)
Драматургия: реальный риск (данные уже утекают) → цена утечки → поворот («changes the deal») → четыре слоя → одна цена. Безопасность сформулирована проверяемо (по Trust Center и Security wisedata.sg).

| Время | Сцена | Текст |
|---|---|---|
| 0.4–9.5 | Цифра 57% (источник в кадре), AI-окна → «?» | 57% of employees have already pasted confidential data into public AI. Your contracts and your clients, on someone else’s servers. |
| 10.0–18.4 | Ключи улетают от каждого инструмента; связи рвутся; $4.99M | Every new tool adds another company holding your files, and the keys to them. And the average data breach now costs nearly $5 million. |
| 18.4–19.2 | Сборка в точку, вспышка, дроп | — |
| 19.5–25.6 | Ядро «YOUR COMPANY» | Wise Data changes the deal. You get AI that truly knows your business, without giving your business away. |
| 26.1–29.9 | RUN · Your hardware · ON YOUR PREMISES | It runs on your own hardware, so your prompts never have to leave the building. |
| 30.3–41.0 | REMEMBER · Ghostdrive Enterprise · POST-QUANTUM · ZERO-KNOWLEDGE; замки на «post-quantum», кольцо шифротекста на «ciphertext» | Ghostdrive Enterprise seals every file on your device, with post-quantum encryption built in. We never hold your keys, so even a breached server reveals nothing but ciphertext. |
| 41.4–49.3 | WORK · Wise Office · HUMAN APPROVAL BUILT IN; задача по агентам, REVIEW-оценка, WAITING → APPROVED BY A PERSON | In Wise Office, agents do the work, a reviewer scores it, and payments, new recipients and deletions always wait for a person. |
| 49.7–57.4 | TALK · OnWise; офисы партнёров, сообщения | And OnWise brings your people, your AI office and your partners into one conversation, where nothing is paid until you approve it. |
| 58.0–63.7 | Стек из 4 слоёв | Run. Remember. Work. Talk. One private AI office, at one price for your whole company. |
| 64.2–68.1 | Иконка, логотип, wisedata.sg | Wise Data. Wisdom that runs. |

## Источники цифр и формулировок
- 57% — TELUS Digital, опрос 1 000 сотрудников компаний 5 000+ человек в США, 2025 (из питч-дека). Источник показан в кадре.
- $4.99M — IBM Cost of a Data Breach Report 2026. Источник показан в кадре.
- «Seals every file on your device» — AES-256-GCM на устройстве (Office security). «Post-quantum encryption built in» — гибрид X25519 + ML-KEM-768 для шеринга и почты, ML-DSA-65 для подписей реестра (Trust, Office security, питч-дек). Слова «quantum-proof» и «fully post-quantum» не используются.
- «We never hold your keys… only ciphertext» — Trust Center, питч-дек («If our servers are breached, attackers get only ciphertext»).
- Ревьюер и порог 85/100, одобрение платежей, новых получателей, удалений — страница Agents. Оценка «REVIEW 91/100» в кадре — иллюстрация.
- «One price for your whole company» — Pricing.
- OnWise подан как готовый продукт (по словам заказчика от 21.12.2026).

## Правило субтитров
Фраза — в одну строку (шрифт уменьшается до минимума 42 px); если не помещается — две строки с балансом не хуже 70/30; если и так не помещается — фраза делится на две по знаку препинания ближе к середине.

## Технический отчёт
| Параметр | Значение |
|---|---|
| Разрешение / FPS | 1080 × 1920, 30 fps (2042 кадра) |
| Длительность | 68.1 s |
| Видео | H.264 High, yuv420p, CRF 16 |
| Аудио | AAC 192 kbps, 48 kHz stereo, −13.8 LUFS, true peak −1.42 dB |
| QA | blackdetect / freezedetect — 0; тексты в safe-зоне (y 230–1580) |

## Пересборка
```bash
# модели TTS: kokoro-v1.0.onnx + voices-v1.0.bin (github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0)
pip install kokoro-onnx soundfile
python3 voiceover.py <папка-с-моделями>   # vo/*.wav + vo/lines.json
python3 timeline.py                       # timeline.json + out/vo_track.wav
python3 music.py                          # out/music_sfx.wav
node render.mjs                           # out/video_silent.mp4  (--stills 5,14.8 для кадров)
ffmpeg -i out/video_silent.mp4 -i out/vo_track.wav -i out/music_sfx.wav -filter_complex \
 "[1:a]highpass=f=80,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,volume=4dB,aecho=0.8:0.5:40|70:0.12|0.07[v];[2:a]volume=-4dB[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest WiseData_Reel01_What-Is-WiseData_1080x1920.mp4
```
