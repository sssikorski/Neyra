# Reel 01 — What Is Wise Data? (v3: rewritten copy, voiceover, music, brand system)

**Формат:** WISE DATA EXPLAINED · Instagram Reels · 9:16 · ~61 s
**Файл:** `WiseData_Reel01_What-Is-WiseData_1080x1920.mp4`

## Что изменилось в v2
- Женская озвучка (Kokoro TTS, голос `af_heart`, лицензия Apache-2.0), субтитры подсвечиваются по словам синхронно с голосом.
- Оригинальный музыкальный трек (100 BPM, D minor, Dm–Bb–F–C), дроп ровно в момент «сборки» инструментов в компанию; музыка приглушается под голосом.
- Фирменный стиль wisedata.sg: цвета (`#05070D`, `#2C55F0`, `#7B97FF`, `#013FFD`), шрифты Inter Tight / IBM Plex Sans / IBM Plex Mono, логотипы Wise Data, Ghostdrive, Wise Office, OnWise (`../brand/`).
- Насыщенный визуал: камера (наезды на каждый слой), частицы с параллаксом, свет и bloom, ударная волна, финальная «башня» из четырёх слоёв, световой блик по логотипу.

## Сценарий v3 (озвучка = субтитры)
Стиль: связная история с продающей интонацией (как кейноут), без рубленых фраз. Все продукты подаются как готовые (по словам заказчика, 21.12.2026).

| Время | Сцена | Текст |
|---|---|---|
| 0.4–5.3 | Hook: 12 AI-окон → в каждом «?» | Your company already uses AI. But here’s the thing: it has no idea who you are. |
| 5.8–13.2 | Problem: карточки загораются, когда их называют; на «starts from zero» связи рвутся | Your chats live in one tool, your files in another, your email somewhere else. So every time you ask, your AI starts from zero. |
| 13.2–14.1 | Всё втягивается в точку, вспышка, дроп | — |
| 14.4–20.3 | Ядро «YOUR COMPANY» | We turned that around. Wise Data builds the intelligence around your company, not the other way round. |
| 20.7–25.8 | RUN · Your hardware | It starts on your own hardware: your compute, your models, running on infrastructure you own. |
| 26.2–33.9 | REMEMBER · Ghostdrive Enterprise: файлы прилетают, замки закрываются на «open only to…» | Ghostdrive Enterprise becomes your company’s memory. Every file and every piece of knowledge, open only to the people you choose. |
| 34.3–44.4 | WORK · Wise Office: задача идёт по агентам на «research / write / prepare», одобрение на «approves» | Then Wise Office puts that knowledge to work. AI agents research, write and prepare everything for you, and nothing is sent, shared or paid until a person approves it. |
| 44.8–51.5 | TALK · OnWise: офисы других компаний, сообщения | And OnWise connects it all: your people, your AI office, and every company you work with, in one conversation. |
| 52.0–56.9 | Стек из 4 слоёв | Run. Remember. Work. Talk. Four layers, working as one private intelligence. |
| 57.5–61.3 | Иконка, логотип, wisedata.sg | Wise Data. Wisdom that runs. |

## Проверка фактов
- Подписи слоёв и «Wisdom that runs» — с wisedata.sg; «nothing is sent, shared or paid until a person approves it» — по «Sending, sharing, payments … wait for a person».
- OnWise подан как готовый продукт по указанию заказчика (на сайте на 21.12.2026 ещё стоит «In development» — стоит обновить сайт).
- Нет «post-quantum», «unhackable», цифр, клиентов, выдуманного UI.

## Технический отчёт
| Параметр | Значение |
|---|---|
| Разрешение / FPS | 1080 × 1920, 30 fps (1839 кадров) |
| Длительность | 61.3 s |
| Видео | H.264 High, yuv420p, CRF 16 |
| Аудио | AAC 192 kbps, 48 kHz stereo, −13.9 LUFS, true peak −1.47 dB |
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
