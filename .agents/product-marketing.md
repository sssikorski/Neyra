# Product Marketing Context — Wise Data

**Document version:** v2
**Last updated:** 2026-12-21
**Язык:** повествование на русском; готовые формулировки для роликов и страниц — на английском, их можно копировать в скрипт.

**Источники.**
- [SITE]: wisedata.sg и wiseoffice.ai — Home, Office, Agents, Office security, Trust, Pricing, Apps, OnWise, Ghostdrive, Deployment.
- [REF]: справочник «Wise Data собирает приватный AI-офис воедино» от 21.12.2026, в нём матрица конкурентов и таблица «можно / нельзя».
- [DECK]: pitch deck, декабрь 2026, Confidential; отсюда берутся только сегменты и формулировки, без раунда, команды и партнёров.
- [MKT]: отчёт «AI-агенты в бизнесе, 2026».
- [USER]: указания пользователя в этой серии работ.

Цены конкурентов датированы декабрём 2026 и взяты по прайс-листам. Накануне публикации их нужно перепроверить на страницах вендоров.

---

## Positioning (сердце документа)

> **For** companies that cannot afford a leak — law firms, family offices, finance teams, clinics, consultancies and regulated groups in Singapore and Southeast Asia —
> **who** want AI to do real work with their contracts, client files and financials,
> **Wise Data** is a **private AI office**:
> files sealed on the company's own devices, models on hardware it owns, agents that ask a person before anything risky, and a messenger where companies and their AI offices meet.
> **Unlike** cloud suites with AI (vendor holds the keys, AI runs in the vendor's cloud), encrypted suites (private, but no agents and no on-site AI) and public chatbots (fast, but the data leaves),
> **Wise Data** gives you all of it in one office, for **one price for the whole company**.

**Зонтичная фраза (umbrella):** “Use AI at work. Without giving away your company.” [DECK]
**Сайт, hero:** “Agentic intelligence, built around your company.” [SITE]
**Слоган:** “Wisdom that runs.” [SITE]
**Бренд-идея:** “Wise, not only smart. Smart acts. Wise asks.” Три обещания: “Keeps your secrets. / Asks before it acts. / Shows its work.” [SITE]

**Главная драматургия.** Мы не говорим «мы безопаснее всех». Мы говорим «впервые не нужно выбирать между умным AI и контролем над своими данными» [REF]. Конкуренты навязывают этот выбор: в пакетах при включении E2EE отключаются облачные AI-функции, а облачные агенты читают открытый текст на чужих серверах.

---

## Product Overview

**One-liner (EN):** “Wise Data builds a private AI office for your company: your files are encrypted on your own devices, your AI runs on hardware you own, and your agents ask before they act.” [REF, одобрено]

**What it does.** Четыре связанных слоя, у каждого одно общее правило: разрешения, шифрование, журнал действий и одобрение человека работают сквозь все четыре [SITE].

| Слой | Продукт | Суть | Строка сайта |
|---|---|---|---|
| **Run** | Your hardware / Private compute | Модели на устройстве, на сервере клиента или по его собственному API-ключу. Оборудование: Mac mini → NVIDIA DGX Spark → GPU-серверы, всё куплено и принадлежит клиенту | “Deployment, compute and models you own.” |
| **Remember** | Ghostdrive Enterprise | Память компании: файлы режутся на блоки и запечатываются AES-256-GCM на устройстве, хранятся на узлах клиента, читает их только его AI | “Company files and knowledge, under defined access.” |
| **Work** | Wise Office | 16 приложений (Drive, Docs, Notes, Mail, Meet, Sign, Vault, Radar, Terminal, City, Code, Transfer, CRM, Agents + Private compute и Managed deployment) и команда агентов | “Workspace and AI workflows for teams.” |
| **Talk** | OnWise | Мессенджер, где люди, их AI-офисы и другие компании разговаривают в одном чате; пять типов разговоров, deal rooms | “Business communication and coordination.” |

**Product category (полка):** *private AI office* / «приватный AI-офис». Мы не продаёмся как «ещё один чат-бот» и не как «зашифрованный диск». Сайт прямо говорит: “Wise Data is not a generic chatbot placed beside your existing tools.” [SITE]
**Product type:** B2B-подписка на ПО + развёртывание на оборудовании клиента.
**Business model:** одна цена за компанию, а не за человека, оплата годовая [SITE]:
- Team: US$990/мес, до 25 человек.
- Business: US$2,900/мес, до 100 человек.
- Enterprise: US$9,900/мес, до 500 человек.
- Sovereign: от US$40K/мес.

OnWise Free — US$0 через Wise Office, OnWise Pro — US$9.99/мес. Оборудование, работы по развёртыванию и внешние AI-провайдеры оплачиваются отдельно.

**Статус продуктов:** все продукты, включая OnWise, выпущены [USER]. В материалах никаких «in development», «beta», «preview», «early access», «pilot».

---

## Target Audience

**Target companies.** Компании, где утечка стоит дороже всего. Начинаем с Сингапура, затем идут Индонезия и Малайзия [DECK, SITE].
- **Вход:** юридические фирмы (“Privilege that survives AI”) и family offices (“Discretion as a service”). В Сингапуре 2,000+ single family offices [DECK].
- **Расширение:** корпоративные финансы (“Month-end close in days”), затем регулируемые группы — банки, госсектор, здравоохранение (изолированный Sovereign).
- **Также:** клиники, бухгалтерия, консалтинг, агробизнес, основатели (“A chief of staff made of agents. Nothing leaves without you”) [SITE].

**Размер:** от 10–25 человек (Team) до 500 (Enterprise). Точка максимальной выгоды — 40–100 человек.

**Decision-makers:** основатель или managing partner, COO, CFO, IT- или security-руководитель, compliance / DPO.

**Primary use case:** дать сотрудникам AI для настоящей работы с конфиденциальными документами и при этом не отдать эти документы, ключи и промпты чужому облаку.

**Jobs to be done:**
1. «Дайте моим людям AI, но чтобы контракты клиентов не ушли в публичный чат-бот.»
2. «Пусть рутина — отчёты, ревью документов, сверки, follow-up — делается сама, но деньги и письма наружу без меня не уходят.»
3. «Сведите девять сервисов, девять консолей и девять мест утечки в одно, с понятным счётом.»

**Use cases (с сайта, примеры по ролям):**
- Юристы: “Redact a PDF for disclosure: the text under the box is gone”; агенты ревьюят NDA и редлайнят договоры, юрист одобряет.
- Финансы: “Draft the payment instructions. A person approves every payment.”
- HR: “Interview on encrypted video, recorded only if all agree.”
- Руководство: “Turn a 90-page board pack into a two-page brief.”
- IT: “Remove a leaver from a team space. Its key changes.”
- Family office: отчёты и KYC-пакеты из собственных записей офиса.

---

## Personas

| Persona | Cares about | Challenge | Value we promise |
|---|---|---|---|
| **Managing partner / Founder** (decision maker) | Репутация, клиентская тайна, скорость | Люди уже несут контракты в публичный AI, запретить не получается | “Use AI at work. Without giving away your company.” |
| **COO / Head of operations** (champion) | Скорость рутины, меньше ручной работы | Агенты, которые ошибаются или действуют без спроса | План до 6 шагов, ревьюер со шкалой 85/100, деньги и новые получатели ждут человека |
| **CFO** (financial buyer) | Предсказуемый счёт | Растущие счета per-seat + оплата за действия агентов и токены | Одна цена за компанию, compute свой, “the price stays flat” |
| **IT / Security lead** (technical influencer) | Ключи, архитектура, проверяемость | Вендор держит ключи; облачный AI видит открытый текст | AES-256-GCM на устройстве; “we hold no keys”; гибридный ML-KEM при шеринге; опубликованная карта криптографии |
| **Compliance / DPO** | PDPA, MAS, IMDA | Регуляторы требуют человеческого контроля над агентами | Дизайн по принципу IMDA “seek human approval… before specified actions”; помощь с PDPA (без обещания «делаем вас compliant») |

---

## Problems & Pain Points

**Core problem.** AI экономит часы, поэтому сотрудники несут контракты, клиентские файлы и финансы в публичные чат-боты и десяток облачных сервисов. Компания теряет контроль над самыми чувствительными данными, и каждый вендор становится ещё одной дверью внутрь [DECK].

**Why alternatives fall short:**
- **Облачные пакеты с AI** (M365 + Copilot, Google + Gemini). Ключи по умолчанию у вендора, свои ключи — только на верхних тарифах (Microsoft E5, Google Enterprise Plus). AI думает в облаке вендора.
- **Зашифрованные пакеты** (Proton, Tuta, Tresorit). Приватно, но без агентов, которые делают работу, и без AI на своём оборудовании.
- **Публичный AI** (ChatGPT, Claude по подписке). Быстро, но данные уходят.
- **On-prem AI** (Cohere North, Mistral, IBM). Модель в дата-центре после долгой продажи и проекта, но без офиса и мессенджера вокруг.
- **Лоскутный стек из ~9 SaaS.** 9 вендоров, 9 консолей, 9 хранилищ — около US$113–119 на человека в месяц по прайс-листам [REF].

**What it costs them:**
- Средняя утечка данных стоит **$4.99M** (IBM, 2026).
- Каждая четвёртая злонамеренная утечка связана с AI, в среднем **$6M** (IBM, 2026).
- Высокий уровень shadow AI добавлял **$670K** к утечке (IBM, 2025).
- По ASEAN — **S$4.34M** (2024).

**Emotional tension:** страх, что клиентский файл уже лежит в чужом чат-боте и его не вернуть. Недоверие к агенту, который «сам что-то отправит» или «сам заплатит». Усталость от счетов, которые растут каждый год.

**Рыночный фон (средние цифры, говорим как о рынке, а не о себе) [MKT]:**
- 57% сотрудников уже вставляли конфиденциальные данные в публичный AI (TELUS Digital, 2025).
- Около 40% взаимодействий сотрудников с AI содержат чувствительные данные (Cyberhaven, 2026).
- 45–59% сотрудников пользуются неодобренными AI-инструментами. 81% тех, кому работодатель выдал инструменты, всё равно используют неодобренные.
- 40% компаний хотя бы умеренно разрешают AI исполнять решения без одобрения человека, но зрелая модель управления агентами есть только у 21% (Deloitte, 2026). Полный набор контролей — у 5% (BCG, 2026).
- Развёрнутые агенты: 37% предприятий против 17% годом ранее (Gartner, 2026).

---

## Competitive Landscape

**Главный вывод [REF].** Конкуренты сильнее Wise Data по зрелости и масштабу внутри своей категории. Но ни один не объединяет четыре вещи сразу:
1. ключи у клиента по умолчанию;
2. модели на его оборудовании;
3. агентов с обязательным одобрением рискованных действий;
4. канал «офис ↔ офис» между компаниями.

| Тип | Кто | Чем силён (признаём) | Где не дотягивает |
|---|---|---|---|
| **Direct** | Microsoft 365 + Copilot | Самый полный офисный пакет | Свои ключи только с E5; Copilot в облаке Microsoft; 100 человек на E3 + Copilot ≈ $6,900/мес против $2,900 у нас |
| **Direct** | Google Workspace + Gemini | Быстро, просто; для малой команды дешевле нас | Client-side encryption только на Enterprise Plus; Gemini читает документы в облаке Google |
| **Secondary** | Proton, Tuta, Tresorit | Лидеры приватной почты; Tuta первой дала PQ на всех аккаунтах | Нет команды агентов и AI на своём железе; Proton работает на серверах Proton |
| **Secondary** | Cohere North, Mistral, IBM watsonx | Сильны в enterprise on-prem | Только модель после долгой продажи; нет офиса, диска, мессенджера |
| **Secondary** | Slack, Teams, Zoom | Зрелые коммуникации; Zoom с PQ E2EE с 2024 и встречами на 1,000 | Ключи у вендора; при E2EE отключаются облачные AI-функции; агенты не участники разговора |
| **Indirect** | ChatGPT / Claude по подписке | Блестящие модели | Живут в облаке разработчика; чат отвечает, а не делает работу с одобрением |
| **Indirect** | «Запретить AI» / DIY (Nextcloud + open-source LLM) | Дёшево, контроль | Сотрудники всё равно идут в shadow AI; DIY собирает IT-отдел, а не команда, которая ставит всё под ключ |

**Где честно уступаем** (держим в тоне, не прячем):
- редакторы у больших пакетов мощнее;
- у DocuSign больше видов подписи;
- у менеджеров паролей больше админ-инструментов;
- Meet рассчитан на 12 человек;
- SSO, admin console и SLA пока нет;
- сертификатов нет, аудиты планируются к марту 2027.

**Межкомпанийные агенты:** A2A и MCP существуют как стандарты. Готового продукта «AI-офис говорит с AI-офисом другой компании» исследование не нашло. Значит, «не найдено», но не «мы первые в мире».

---

## Differentiation

**Key differentiators:**
1. **Ключи, данные и модели остаются у клиента.** AES-256-GCM на устройстве до отправки; корневой ключ — 32 байта на устройстве, 24 слова восстановления, “never sent to us”. При утечке с наших серверов атакующий получает только шифротекст: у нас нет ключей, базы аккаунтов и админ-доступа.
2. **Агенты спрашивают, прежде чем действовать.** План до 6 шагов, по два параллельно. Ревьюер оценивает работу, всё ниже 85/100 переделывается. Платежи, новые получатели, входы и удаления вне хранилища всегда ждут человека; “always allow” никогда не распространяется на деньги; одна кнопка Stop останавливает всех агентов.
3. **Один офис из четырёх слоёв по одной цене за компанию.** Вместо 9 вендоров, 9 консолей и 9 мест утечки — один офис, один набор ключей, один счёт; “no token bills from us, nothing billed by the gigabyte”.
4. **Офис ↔ офис.** В OnWise ваш AI-офис и офис партнёра согласуют время, документы и шаги; каждая сторона показывает только то, что разрешила; “nothing is agreed or paid until you approve it”.
5. **Пост-квантовая защита там, где это важнее всего** (вторичный, но сильный аргумент). Шеринг и почта Wise ↔ Wise используют гибрид X25519 + ML-KEM-768 (NIST FIPS 203). Записи реестра с 10.12.2026 подписаны ML-DSA-65 + Ed25519. Подача: “designed for the post-quantum transition”, “post-quantum encryption built in” — никогда «fully» или «quantum-proof».

**How we do it differently.** Мы не «добавляем AI в чат» и не «шифруем ваш облачный диск». Мы ставим приватную среду вокруг компании, на её оборудовании, а команда в Сингапуре устанавливает узлы, переносит файлы, настраивает правила одобрения и обучает людей.

**Why that's better.** Сотрудники получают скорость AI, компания сохраняет контроль. Это совпадает с тем, что требуют регуляторы, например принцип IMDA о человеческом одобрении агентов.

**Why customers choose us (гипотеза, проверить в продажах):** «Можно наконец разрешить людям AI, а не запрещать его».

---

## Objections

| Objection | Response |
|---|---|
| «Google / Microsoft дешевле» | Для малой команды — да, мы это признаём. Но свои ключи у Microsoft — это E5, у Google — Enterprise Plus. На 100 человек E3 + Copilot ≈ $6,900/мес против $2,900 у нас, за всю компанию. Мы продаём не «дешевле всех», а один предсказуемый счёт вместо девяти растущих |
| «Своё железо — это дорого и сложно» | Начать можно с Mac mini; для отдела — DGX Spark размером с настольный компьютер. Установку, перенос файлов и обучение делает наша команда в Сингапуре. Оборудование оплачивается отдельно, и это честно говорится |
| «А если агент сделает что-то не то?» | Рискованные действия физически ждут человека; “yes” подписывается на устройстве этого человека; Stop останавливает всех. И мы прямо пишем: “AI output can be wrong. Agents prepare work; an accountable person decides.” |
| «Где сертификаты?» | Пока нет; пентест и ISO 27001 в работе, цель — март 2027. Архитектура такова, что данных клиента у нас нет, а криптография опубликована и проверяема |
| «Что если мы потеряем ключи?» | Честно: если потеряны и слова, и все устройства, никто, включая нас, не откроет данные. Это цена того, что ключи только у вас |
| «Квантовая угроза — это далеко» | Данные, украденные сегодня, можно расшифровать позже (harvest now, decrypt later). NIST, NCSC и CSA Сингапура уже назначили сроки миграции |

**Anti-persona:**
- Команды, которым нужен самый дешёвый офис без требований к данным (Google дешевле).
- Компании, которым обязательно нужны SSO, admin console, SLA или сертификаты уже сегодня.
- Встречи больше 12 человек как ключевой сценарий.
- Те, кто хочет, чтобы агенты платили и отправляли без одобрения.

---

## Switching Dynamics

- **Push:** shadow AI, страх утечки, счета per-seat плюс плата за действия агентов, регуляторное давление (PDPA, MAS, IMDA), громкие утечки у облачных провайдеров.
- **Pull:** AI, который знает бизнес и делает работу; ключи у себя; одна цена; агенты, которые спрашивают; офис ↔ офис.
- **Habit:** все уже живут в M365 / Google, в Slack и Zoom; привычные редакторы.
- **Anxiety:** миграция файлов, своё железо, зрелость молодой компании, отсутствие сертификатов, «а вдруг потеряем ключи».

Как снимать тревогу: managed deployment, честные ограничения, опубликованная криптография, 14 дней на полный возврат.

---

## Customer Language

**Пробел.** Реальных цитат клиентов пока нет: “We do not yet publish customer results” [SITE]. Их нужно собрать на первых внедрениях, и это задача №1 для следующей версии документа.

**How they describe the problem (гипотеза из рынка, не цитаты):** “Our team already pastes contracts into public AI.” / “We can’t let client files leave the firm.”

**Words to use:** private AI office; your keys; sealed on your device; on hardware you own; agents ask before they act; waits for a person; one price for the whole company; designed for the post-quantum transition; hybrid post-quantum encryption for sharing and mail; built on the open-source Ghostdrive protocol; Wise ID.

**Words to avoid (и почему):**
- quantum-proof, fully post-quantum, everything is post-quantum — Wise ID, привязка устройств и транспорт пока классические; Trust Center сам не называет ничего quantum-proof.
- unhackable, 100% secure, military-grade — ничто не доказуемо невзламываемо; “the app is the trusted base”.
- first / only post-quantum office — Tuta, Proton, Zoom, Signal и 1Password уже имеют PQ.
- certified, audited, ISO 27001, SOC 2, makes you compliant — сертификатов нет.
- in development, beta, preview, early access, pilot, waitlist — все продукты выпущены [USER].
- cheaper than everyone, no other costs, free hardware — оборудование и внедрение оплачиваются отдельно.
- Wise Office is open source — открыт только криптографический core.
- «Copilot leaks your data» в настоящем времени — уязвимости исправлены; говорим “had flaws, since patched”.
- Токены, DAO, кошельки, IPFS, testnet, Ghost ID — в публичных материалах не упоминаем.
- Цифры ROI с /apps/ как наши результаты — это отраслевые данные третьих сторон.

**Glossary:**

| Term | Meaning |
|---|---|
| Run / Remember / Work / Talk | Четыре слоя: железо и модели / Ghostdrive / Wise Office / OnWise. Порядок всегда такой |
| Ghostdrive Enterprise | Эксклюзивный корпоративный слой Wise Data на протоколе Ghostdrive. “Ghostdrive is the engine. Wise Data makes it enterprise.” |
| Wise ID | Публичный ключ Ed25519 человека; аккаунта на нашей стороне нет |
| Stop | В Wise Office — мгновенная остановка всех агентов. Не путать с выключателем в OnWise (тот дорабатывает текущую задачу) |
| Sovereign | Изолированное развёртывание для регулируемых организаций, от US$40K/мес |

---

## Brand Values

Кандидаты выведены из того, от чего продукт уже отказался и за что заплатил. Нужно подтверждение команды.

**1. Your keys stay yours.** Мы никогда не получаем ваши ключи и не можем открыть ваши данные.
*Costs us:* мы не можем восстановить доступ, если потеряны слова и все устройства; не можем помочь «сбросить пароль»; не можем продавать облачные AI-функции поверх ваших данных.

**2. Wise asks before it acts.** Деньги, новые получатели, входы и удаления всегда ждут человека.
*Costs us:* агенты медленнее «полностью автономных» конкурентов; “always allow” никогда не распространяется на деньги, даже если клиент просит.

**3. We say exactly what is protected.** Публикуем, что гибридно пост-квантовое, а что ещё классическое.
*Costs us:* не можем написать «fully post-quantum», хотя это продавало бы громче.

**4. One price for the whole company.** Нет счетов за токены и гигабайты.
*Costs us:* при неполной загрузке тарифа клиент платит больше на человека; мы не зарабатываем на росте использования.

**5. Built around your company.** Не чат-бот рядом с вашими инструментами, а среда под ваши процессы, на вашем железе.
*Costs us:* каждое внедрение — работа команды, а не самообслуживание.

**Where each one is enforced:**
1. Office security: “It is never sent to us”; Trust: “No recovery by us.”
2. Agents: “always wait for a person’s yes, and an ‘always allow’ never covers money.”
3. Trust Center: “We do not describe any part of it as quantum-proof.”
4. Pricing: цена за компанию; Apps: “No token bills.”
5. Home: “Wise Data is not a generic chatbot placed beside your existing tools.”

---

## Brand Voice

| Attribute | Means | Doesn't mean | Example line |
|---|---|---|---|
| **Keynote-ясность** | Плавные, связные фразы, одна мысль ведёт к следующей, как у Джобса на сцене | Рубленые обрывки, телеграфный стиль, «Run. Remember.» без связки | “You get AI that truly knows your business, without giving your business away.” |
| **Конкретно** | Цифра, механизм, действие: AES-256-GCM, 85/100, Stop | Абстракции: «инновационная безопасность», «умные решения» | “Anything below eighty-five out of a hundred is redone before you ever see it.” |
| **Уверенно и честно** | Признаём силу конкурента, потом показываем отличие; говорим об ограничениях | Хвастовство, «лучшие в мире», страшилки | “Zoom deserves real credit… Wise Meet is built for the twelve people in the room who matter most.” |
| **Спокойная сила** | Мудрость вместо шума: «Smart acts. Wise asks.» | Агрессия к конкурентам, паника про хакеров | “Any AI can be smart. A wise one knows when to stop and ask you first.” |

**Tone by context:**
- **Social / Reels:** keynote-подача, хук в первые 1–3 секунды цифрой или знакомой болью, одна большая мысль на ролик, финал «Wise Data. Wisdom that runs.»
- **Sales:** цифры и сравнения с датой (“as of December 2026”); цены конкурентов «per person», наши — «for the whole company».
- **Launch:** «доступно сейчас», без статусных меток.
- **Security / Trust:** точные названия алгоритмов и честные оговорки.
- **Support / ошибки:** спокойно, по шагам; не обещать восстановление ключей.

**Terms we own:** private AI office; Smart acts. Wise asks.; Wisdom that runs.; Your office. Your keys.; Think beyond smart.; Run · Remember · Work · Talk.

**Never use:** см. «Words to avoid» выше.

**Правила для экрана и субтитров [USER]:**
- Никогда не переносить одно-два слова на вторую строку.
- Либо одна строка более мелким шрифтом, либо две сбалансированные, не хуже 70/30.

**Визуальная система (wisedata.sg).**
- Тёмный INK #05070D, синий #2C55F0 / #7B97FF, электрический #013FFD, LIVE #2BD576.
- Шрифты: Inter Tight (заголовки), IBM Plex Sans (текст), IBM Plex Mono (подписи).
- Ассеты в `wisedata-reels/brand/`.

---

## Proof Points

**Metrics (наши, проверяемые) [SITE]:**
- Файлы запечатаны AES-256-GCM на устройстве до отправки.
- Корневой ключ — 32 случайных байта, 24 слова, “never sent to us”.
- Шеринг: X25519 + ML-KEM-768 (NIST FIPS 203). Почта Wise ↔ Wise: X-Wing.
- Записи реестра: ML-DSA-65 + Ed25519 с 10.12.2026.
- План агентов: до 6 шагов, по два параллельно; ниже 85/100 — переделка; одна кнопка Stop.
- In our tests:
  - 10,000 файлов отображаются за 8 мс;
  - Meet: 12 человек, 20 fps, 360p;
  - 100 GB за 8 мин 20 с с побайтовой проверкой.
- В браузере работает модель на 560 MB, “nothing leaves”.
- 16 приложений в Wise Office; CEO-агент и 8 департаментов в OnWise.

**Customers / testimonials:** публично нет. Не выдумывать клиентов, логотипы, отзывы и ROI. Примеры с сайта (Tan matter) — только с пометкой “Example” или “Illustrative”.

**Value themes:**

| Theme | Proof |
|---|---|
| Ваши ключи | AES-256-GCM на устройстве; “we hold no keys, no account database, no admin access” |
| Ваше железо | Mac mini / DGX Spark / GPU-серверы клиента; внешние модели “off unless the customer connects one” |
| Агенты спрашивают | /agents: платежи, новые получатели, входы, удаления ждут человека; Stop; соответствие принципу IMDA |
| Офис ↔ офис | OnWise: пять типов разговоров, deal rooms Intro → Terms → Your call → Signed |
| Одна цена | US$990 / 2,900 / 9,900 за компанию; стек из 9 SaaS ≈ $113–119 на человека |
| Пост-квантовый переход | ML-KEM-768 при шеринге и почте; ML-DSA-65 в реестре; сроки NIST, NCSC и CSA |

---

## Goals

**Business goal / conversion action / current metrics:** пробел, нужно от команды. Для Reels сейчас предполагаемое действие — переход на wisedata.sg и запрос доступа.

---

## Learnings

*Решения и проверенные уроки. Новые сверху.*

| Date | Learning | Evidence | Applies to | Status |
|---|---|---|---|---|
| 2026-12-21 | Сценарий каждого ролика сначала идёт на утверждение: текст, самооценка, ожидаемый эффект на аудиторию, риски и варианты | Указание пользователя (Reel 04) | Reels | active |
| 2026-12-21 | В каждом ролике, где данные переходят между сторонами, есть строка про шифрование. OnWise: «every message, call and document in the room is encrypted» (со слов пользователя). PQ — только «every file you share is wrapped in hybrid post-quantum encryption» | Указание пользователя (Reel 04); сайт OnWise: «Files and room memory are encrypted on your devices» | Reels, тексты | active |
| 2026-12-21 | Reels держим в 40–50 с и заканчиваем устным призывом с адресом сайта | Разбор Reel 01 скиллами copy-editing и social (68 с, без CTA); Reel 02 сделан по этому правилу. Данных удержания пока нет | Reels | watch |
| 2026-12-21 | Первый кадр ролика уже содержит объект и заголовок, без тёмного вступления | QA Reel 02: blackdetect нашёл 0.43 с темноты в начале | видео | active |
| 2026-12-21 | Пост-квантовость подаём точно: “post-quantum encryption built in”, “designed for the post-quantum transition”, но не «fully» | Trust Center + запрос пользователя усилить PQ (Reel 01 v4) | все тексты | active |
| 2026-12-21 | Рыночные средние (IBM, TELUS, Deloitte) даём как факт о рынке с источником, а не как результаты Wise Data | Сайт: “We do not yet publish customer results” | Reels, ads, сайт | active |
| 2026-12-21 | Никаких одиночных слов на второй строке субтитров: одна строка или баланс до 70/30 | Указание пользователя (Reel 01 v4) | видео, дизайн | active |
| 2026-12-21 | Озвучка — плавный keynote-стиль Джобса, не рубленые фразы | Указание пользователя (Reel 01 v3) | Reels, VO | active |
| 2026-12-21 | Никаких меток «in development»: все продукты выпущены | Указание пользователя (Reel 01 v3) | все материалы | active |

---

## Открытые вопросы до публикации

1. Валюта биллинга: US$ или S$ — на сайте расходится.
2. Hero «Fully private and post-quantum encrypted» и метки «In development / Early access / Preview» на сайте противоречат роликам. Сайт нужно поправить.
3. Реальные цитаты клиентов и первые результаты внедрений.
4. Бизнес-цели и метрики конверсии для серии Reels.
5. Подтверждение команды: ценности (5 кандидатов выше) и формулировка категории «private AI office».

---

## Changelog
*Newest first.*
- v2 (2026-12-21) — Learnings: длина Reels и CTA (watch), первый кадр без темноты. После Reel 02.
- v1 (2026-12-21) — Initial context: позиционирование, аудитория, конкуренты, отличия, возражения, голос, доказательства и карта формулировок. Собрано из wisedata.sg, справочника по конкурентам, pitch deck и рыночного отчёта по агентам.
