# Wise Office для агентов: концепт и изменения на сайте

Отчёт для основателей Wise Data. 14 декабря 2026.

## 1. Что я понял

Wise Office больше не набор приложений, где работает человек. Это рабочее место для агентов. Человек общается с одним агентом, остальное делается внутри.

| Слой | Что это | Роль |
|---|---|---|
| **OnWise** | Агент-исполнитель | Принимает задачу от человека, понимает компанию, раздаёт работу агентам отделов, собирает результат, просит одобрение |
| **Wise Office** | Приватная зашифрованная операционная среда компании | Инструменты, которыми пользуются агенты: Drive, Docs, Sign, Meet, Vault, Radar, City. Работает на узле в офисе клиента (DGX Spark) |
| **Ghostdrive** | Технология | Zero-knowledge шифрование, постквантовая криптография, ключи у клиента. Фундамент, на котором стоят оба слоя выше |

Путь клиента: оплатил, узел установлен, рассказал OnWise о компании, подключил источники данных или перетащил файлы в Drive. Дальше OnWise сам планирует и выполняет работу.

Коротко: **приватный офис, которым управляет ваш агент.** Человек ставит задачи и одобряет важное, офисом он не пользуется.

## 2. Что я думаю

**Концепт сильный и попадает в рынок.**

- Gartner прогнозирует: к концу 2026 года 40% корпоративных приложений получат агентов, а к 2028 году треть пользовательских сценариев перейдёт из обычных приложений в агентские интерфейсы.
- Рынок уже это закладывает. В феврале 2026 года софтверные компании за неделю потеряли больше US$1 трлн капитализации, Salesforce объявил «Headless 360».
- Стартапы «agentic OS» привлекают деньги: Eragon US$12M при оценке US$100M, Airrived US$6.1M seed. Почти все они облачные. Наша ниша свободна: **агентская ОС, которая работает в офисе клиента и зашифрована так, что даже мы ничего не видим.** Чем больше компания доверяет агентам, тем важнее, где лежат её секреты. Это наш главный аргумент.

**Пять мест, где концепт легко сформулировать неправильно.**

1. **«Человек не соприкасается с офисом» нельзя писать буквально.** Регулируемые клиенты (юристы, финансы, госсектор) и сингапурская рамка IMDA для агентского ИИ требуют, чтобы человек оставался ответственным. Правильно так: человек не *работает* в офисе, он им *руководит*. Одобрения платежей, отправок новым адресатам и удалений остаются, это наше преимущество. Текущий слоган «Smart acts. Wise asks.» сюда идеально ложится, его оставляем.
2. **«SaaS умирает» не пишем на сайте как факт.** Это спорный тезис: Deloitte, например, называет его преждевременным. К тому же он нарушает наше правило уважения к конкурентам. Для питча инвесторам он годится как рыночный контекст со ссылкой на источник. На сайт выносим позитивную формулировку: «Software built for agents, not for clicks».
3. **«Уже всё засетаплено» должно быть точным.** Узел нужно поставить и подключить, сейчас сайт честно пишет «our team helps your IT start your company's node». Формулировка: «Arrives set up. We install it, you brief OnWise».
4. **Имена путают.** На сайте сейчас нет OnWise вообще, зато есть Wise Agents и Wise Terminal, которые делают ту же работу. Предлагаю: OnWise станет единственным лицом продукта, Wise Agents превратятся в «агентов отделов» внутри OnWise, а Wise Terminal станет каналом, где с OnWise говорят (или войдёт в OnWise).
5. **«OS» нужна как метафора, а не как технический термин.** Иначе ИТ-директор спросит про ядро и драйверы. Лучше «the private office your agents run» или «an encrypted operating layer for your company».

## 3. Изменения на сайте wiseoffice.ai

### 3.1 Hero

Сейчас: «The office that thinks with you. Agents research and draft from your company's files…»

Предлагаю (на выбор):

- **«One agent runs your office. Privately.»**
- **«Brief OnWise. It runs the office.»**
- **«The private office your AI runs.»**

Подзаголовок: *«Tell OnWise about your company or connect your files. It plans the work, hands it to department agents and asks you before anything leaves. Everything stays encrypted, on hardware in your office.»*

Кнопки: «Book a demo» и «Meet OnWise».

Строку брендов под kicker (WISEDATA, WISE AGENTS, WISE TERMINAL…) убрать. Она показывает девять приложений как девять продуктов, а это противоречит идее «одно окно».

### 3.2 Демо в hero

Сейчас пять шагов Researcher → Writer → Reviewer. Переделать в **дерево делегирования**: человек пишет одну фразу, OnWise разбивает её на задачи для Legal, Finance и Sales, агенты отделов работают параллельно, в конце одна карточка «Ready for you. Nothing has been sent». Так концепт виден за пять секунд без текста.

### 3.3 Новая секция «Three layers» (вместо или перед «One place for your work»)

Простая схема без градиентов и свечения, серыми блоками:

- **You.** Brief and approve.
- **OnWise.** The executive agent. Plans, delegates, reports.
- **Department agents.** Legal, finance, people, sales, IT.
- **Wise Office.** Drive, Docs, Sign, Meet, Vault, Radar. The tools your agents use.
- **Ghostdrive.** Zero-knowledge, post-quantum encryption underneath everything.

### 3.4 Новая секция «Start in three steps»

1. **We set up your node.** Wise Office arrives installed on hardware in your office.
2. **Brief OnWise.** Describe your company, connect your data sources or drop your files into Drive.
3. **OnWise starts working.** It takes on the routine and asks you before anything that matters.

### 3.5 Секция продуктов

Переименовать «One place for your work» в **«What OnWise works with»** и переписать описания с точки зрения агента:

- *Wise Drive.* Where OnWise reads and files your company's knowledge.
- *Wise Docs.* Where agents draft and edit Word, Excel and PDF.
- *Wise Sign.* Agents prepare the envelope. A person signs.
- *Wise Meet.* Meetings your agents can brief you before and summarise after.
- *Wise Vault.* Secrets agents can use without ever seeing them.
- *Wise Radar.* Watches for leaks and new devices, and tells OnWise first.
- *Wise City.* Teach OnWise new skills, block by block.

Секцию опустить ниже: сначала агент и путь клиента, потом инструменты.

### 3.6 Остальное

- **Навигация:** PRODUCTS → HOW IT WORKS, добавить ONWISE.
- **«Hand over the routine. Ask in plain words»** оставить, назвать **«What OnWise hands to each department»**.
- **Новая таблица «What OnWise does alone, and what waits for you»** рядом с таблицей «What we can see». Это прямой ответ на главный страх клиентов.
- **Блок безопасности:** добавить строку «Built on Ghostdrive: zero-knowledge, post-quantum encryption».
- **FAQ:** добавить вопросы «Does my team need to learn new software?», «What does OnWise do on day one?», «What can't OnWise do without a person?».
- **Тарифы** не трогаем. «Agents need Solo or Membership Plus» стоит переписать в «OnWise needs Solo or Membership Plus».

## 4. Что ещё поменять вслед за сайтом

- **Deck и one-pager для Antler:** kicker «Sovereign AI office. Post-quantum cybersecurity.» можно оставить, но слайд «Product» перестроить на три слоя.
- **Число продуктов:** в деке «16 products», на сайте 9. В новой логике продукт один (OnWise в Wise Office), а остальное инструменты. Цифру 16 лучше убрать.
- **Инвесторам:** «SaaS was built for people who click. We build the private office that agents run» хорошо работает как тезис питча, со ссылкой на Gartner.

## 5. Вопросы к основателям

1. OnWise уже можно показать вживую как агента, раздающего задачи отделам? Если нет, демо на сайте должно быть помечено «Example», как сейчас.
2. Wise Agents и Wise Terminal остаются отдельными продуктами или входят в OnWise?
3. Пишем «OnWise» везде латиницей в одно слово? Я исхожу из этого.
4. Можно ли упоминать Ghostdrive на сайте до подписания лицензии?

## Источники

- [Gartner: 40% of enterprise apps will feature task-specific AI agents by 2026](https://www.gartner.com/en/newsroom/press-releases/2025-08-26-gartner-predicts-40-percent-of-enterprise-apps-will-feature-task-specific-ai-agents-by-2026-up-from-less-than-5-percent-in-2025)
- [Forrester: SaaS as we know it is dead](https://www.forrester.com/blogs/saas-as-we-know-it-is-dead-how-to-survive-the-saas-pocalypse)
- [Computerworld: Deloitte calls the SaaS-is-dead narrative premature](https://www.computerworld.com/article/4131921)
- [Mayfield: Salesforce Headless 360](https://www.mayfield.com/?p=6406)
- [TechCrunch: Eragon raises US$12M for an agentic OS](https://techcrunch.com/2026/03/18/this-startup-wants-to-make-enterprise-software-look-more-like-a-prompt/)
- [SiliconANGLE: Airrived raises US$6.1M seed](https://siliconangle.com/2026/02/03/airrived-says-agentic-ais-breakthrough-moment-arrived-raising-6-1m-seed-funding)
- [Citi Ventures: The agentic company](https://www.citi.com/ventures/perspectives/opinion/agentic-company-startups-role-enterprise-success.html)
- [wiseoffice.ai](https://wiseoffice.ai), текущая версия на 14 декабря 2026
