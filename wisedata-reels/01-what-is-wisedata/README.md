# Reel 01 — What Is WiseData?

**Формат:** WISE DATA EXPLAINED · Instagram Reels · 9:16
**Файл:** `WiseData_Reel01_What-Is-WiseData_1080x1920.mp4`

## Episode brief

| | |
|---|---|
| PRODUCT | WiseData (экосистема) |
| TOPIC | Что такое WiseData и чем она отличается от набора разрозненных AI-инструментов |
| TARGET AUDIENCE | CEO / Founder / владелец бизнеса |
| MAIN PROBLEM | AI-инструменты компании разрознены и не знают её контекста |
| CORE MESSAGE | WiseData builds a private AI environment around your company. |
| HOW IT WORKS | Четыре слоя вокруг компании: RUN (Infrastructure) → REMEMBER (Ghostdrive) → WORK (Wise Office) → TALK (OnWise) |
| DURATION | 24 s |
| LANGUAGE | English (экранный текст) |
| VOICEOVER | Нет — история читается визуально + звуковой дизайн |
| TONE | Минималистичный, спокойный, премиальный |
| CTA | wisedata.sg |

## Визуальная метафора

Разрозненные инструменты «втягиваются» в одну точку — **компанию**. Из неё вырастает ядро
«YOUR COMPANY», и вокруг него последовательно строятся четыре кольца — буквально
«AI-среда, построенная вокруг вашей компании». Внешнее кольцо (TALK) тянет связи к другим
компаниям. В финале кольца сжимаются в знак, и появляется бренд.

Ядро — единый визуальный якорь: оно в одной точке (540, 800) с 7.6 s до 20.6 s, поэтому ролик
читается как одна непрерывная композиция без монтажных скачков.

## Раскадровка

| Время | Сцена | Что происходит | Текст на экране |
|---|---|---|---|
| 0.0–3.1 | Hook | Мигающий курсор, две строки появляются по очереди | Your company uses AI. / Does your AI know **your company**? |
| 3.0–7.1 | Problem | 6 карточек-инструментов, пунктирные связи рвутся (×), карточки расползаются | Separate tools. / Separate data. / No shared context. |
| 7.0–8.0 | Переход | Карточки втягиваются в центр и превращаются в синюю точку, вспышка | — |
| 8.0–9.2 | Mechanism | Точка вырастает в ядро «YOUR COMPANY» | WiseData builds a private AI / environment around **your company**. |
| 9.2–11.4 | Слой 1 | Кольцо RUN, узлы-«чипы» | 01 · RUN — Infrastructure — Company-controlled hardware, / compute and private models. |
| 11.4–13.6 | Слой 2 | Кольцо REMEMBER, узлы-файлы | 02 · REMEMBER — Ghostdrive — Encrypted company files / and approved knowledge. |
| 13.6–15.8 | Слой 3 | Кольцо WORK, пульсирующие агенты | 03 · WORK — Wise Office — AI agents carry out tasks. / Important actions wait for approval. |
| 15.8–18.0 | Слой 4 | Кольцо TALK + связи к трём внешним компаниям | 04 · TALK — OnWise — People, AI offices and companies / in one conversation. · `IN DEVELOPMENT` |
| 18.0–20.7 | Result | Волна подсветки по слоям, сигналы идут от ядра наружу | Four layers. / One private **ecosystem**. |
| 20.6–24.0 | Brand | Кольца сжимаются в знак, бренд, CTA | WiseData / Private AI, built around your company. / wisedata.sg |

## Звук

Оригинальный синтезированный звук (`sound.py`, без сторонней музыки): тихий эмбиент-пэд,
клики появления карточек (панорамированы по сторонам), глухие тики «разрывов», нарастающий
whoosh + удар при сборке в точку, четыре восходящих колокольных тона на каждый слой,
шиммер на результате, финальный аккорд. Громкость нормализована до −16 LUFS.

## Проверка фактов

- Формулировки слоёв взяты из ТЗ (сайт WiseData: Run / Remember / Work / Talk).
- OnWise помечен **IN DEVELOPMENT** — не обещаем доступность.
- Wise Office: «Important actions wait for approval» — соответствует описанию подтверждения человеком.
- Нет выдуманных цифр, клиентов, интерфейсов. Карточки в сцене 2 — обобщённые инструменты без брендов.
- Нет заявлений «unhackable» / «quantum-proof».
- Интерфейс продукта не показывается — только концептуальная схема.

## Технический отчёт

| Параметр | Значение |
|---|---|
| Разрешение | 1080 × 1920 (9:16) |
| FPS | 30 (720 кадров) |
| Длительность | 24.00 s |
| Видео | H.264 High, yuv420p, CRF 15 |
| Аудио | AAC-LC 192 kbps, 48 kHz stereo, −15.8 LUFS integrated |
| Размер | ~4.4 MB |
| QA | blackdetect — чёрных кадров нет; freezedetect — замёрзших участков нет; ключевые тексты в safe-зоне (y 250–1550) |

## Пересборка

```bash
python3 sound.py                 # out/audio.wav
node render.mjs                  # out/video_silent.mp4 (Chromium + ffmpeg)
node render.mjs --stills 5,14.8  # отдельные кадры для проверки
ffmpeg -i out/video_silent.mp4 -i out/audio.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:a aac -b:a 192k -movflags +faststart -shortest \
  WiseData_Reel01_What-Is-WiseData_1080x1920.mp4
```

`scene.html` можно открыть в браузере — анимация проигрывается в цикле как превью.
