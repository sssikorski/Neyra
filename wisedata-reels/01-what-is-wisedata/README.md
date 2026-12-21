# Reel 01 — What Is Wise Data? (v2: voiceover + music + brand system)

**Формат:** WISE DATA EXPLAINED · Instagram Reels · 9:16 · ~40 s
**Файл:** `WiseData_Reel01_What-Is-WiseData_1080x1920.mp4`

## Что изменилось в v2
- Женская озвучка (Kokoro TTS, голос `af_heart`, лицензия Apache-2.0), субтитры подсвечиваются по словам синхронно с голосом.
- Оригинальный музыкальный трек (100 BPM, D minor, Dm–Bb–F–C), дроп ровно в момент «сборки» инструментов в компанию; музыка приглушается под голосом.
- Фирменный стиль wisedata.sg: цвета (`#05070D`, `#2C55F0`, `#7B97FF`, `#013FFD`), шрифты Inter Tight / IBM Plex Sans / IBM Plex Mono, логотипы Wise Data, Ghostdrive, Wise Office, OnWise (`../brand/`).
- Насыщенный визуал: камера (наезды на каждый слой), частицы с параллаксом, свет и bloom, ударная волна, финальная «башня» из четырёх слоёв, световой блик по логотипу.

## Сценарий (озвучка = субтитры)
| Время | Сцена | Текст |
|---|---|---|
| 0.4–4.6 | Hook: 12 AI-окон, затем в каждом «?» | Your company already uses AI. But does your AI actually know your company? |
| 5.1–8.3 | Problem: 6 инструментов, связи рвутся (красные ×) | Separate tools. Separate data. No shared context. |
| 8.3–9.2 | Всё втягивается в точку, вспышка, ударная волна, дроп | — |
| 9.5–13.0 | Ядро «YOUR COMPANY», лучи | Wise Data builds agentic intelligence around your company. |
| 13.5–16.6 | RUN · Your hardware: чипы, вычисления текут в ядро | It runs on your hardware: compute and models you own. |
| 16.9–21.4 | REMEMBER · Ghostdrive Enterprise: файлы прилетают и «запираются» | Ghostdrive Enterprise keeps company files and knowledge under defined access. |
| 21.8–27.6 | WORK · Wise Office: задача переходит от агента к агенту → WAITING FOR A PERSON → APPROVED BY A PERSON | In Wise Office, AI agents prepare the work. Sending, sharing and payments wait for a person. |
| 27.9–32.3 | TALK · OnWise (IN DEVELOPMENT): сообщения к офисам других компаний | And OnWise, now in development, connects communication and coordination. |
| 32.8–36.1 | Кольца превращаются в стек из 4 слоёв, слои подсвечиваются по словам | Run. Remember. Work. Talk. One private environment. |
| 36.6–40.3 | Иконка Wise Data, логотип WISEDATA / WISDOM THAT RUNS, wisedata.sg | (голос) Wise Data. Wisdom that runs. |

## Проверка фактов (по wisedata.sg, 21.12.2026)
- Слои и подписи — как на главной: Run / Your hardware («Deployment, compute and models you own»), Remember / Ghostdrive Enterprise («Company files and knowledge, under defined access»), Work / Wise Office, Talk / OnWise («Business communication and coordination. In development»).
- «Sending, sharing, payments and other set actions wait for a person» — с главной страницы.
- Заголовок «Agentic intelligence, built around your company» и слоган «Wisdom that runs» — с сайта.
- Не используем «post-quantum», «unhackable», цифры, клиентов, выдуманный UI.

## Технический отчёт
| Параметр | Значение |
|---|---|
| Разрешение / FPS | 1080 × 1920, 30 fps (1208 кадров) |
| Длительность | 40.27 s |
| Видео | H.264 High, yuv420p, CRF 16 |
| Аудио | AAC 192 kbps, 48 kHz stereo, −14.0 LUFS, true peak −1.45 dB |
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
