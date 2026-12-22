/* Diagnosis keywords for the other site languages (de, fr, es, pt, id, uk, ru, zh, ja, ko, ar).
   `d` is in the same order as DOMAINS in diag.js. No \b here: it only understands Latin ASCII words,
   so the stems are kept long enough not to fire inside ordinary English. */
window.DG_KW={
unit:{de:'Personen',fr:'personnes',es:'personas',pt:'pessoas',id:'orang',uk:'людей',zh:'人',ja:'名',ko:'명',ar:'شخص'},
d:[
/* contract review */
/vertrag|verträg|klausel|anwalt|kanzlei|rechtsabteilung|contrats|juridique|avocat|contrato|cláusula|clausula|abogad|jurídic|advogad|kontrak|perjanjian|klausul|pengacara|договор|договір|контракт|юрист|юридич|合同|合约|条款|律师|法务|契約|条項|弁護士|法務|계약|조항|변호사|법무|عقود|العقد|عقد |محام|قانوني/i,
/* month-end and reporting */
/rechnung|buchhalt|abschluss|abgleich|steuer(n|erklär|berat)|finanzabteilung|factur|facture|comptabil|rapprochement|clôture|contabil|conciliaci|conciliação|impuesto|imposto|notas? fiscais|faktur|akuntansi|keuangan|pembukuan|pajak|рахунк|рахунок|счет|счёт|бухгалт|сверк|звірк|финанс|фінанс|налог|податк|发票|财务|对账|记账|月结|报税|请求书|請求書|経理|財務|照合|決算|税務|송장|청구서|회계|재무|대사|결산|세금|فاتورة|فواتير|محاسب|المالية|مطابقة|الضرائب/i,
/* client engagements */
/mandant|steuerberat|clients comptables|cabinet comptable|despacho contable|escritório de contabilidade|klien akuntansi|бухгалтерськ\S* фірм|бухгалтерск\S* фирм|代理记账|会计师事务所|会計事務所|顧問先|회계법인|기장 대행|مكتب محاسبة/i,
/* leadership briefings */
/vorstand|geschäftsführ|aufsichtsrat|lagebericht|conseil d.administration|direction générale|junta directiva|dirección general|diretoria|conselho de administração|direksi|dewan komisaris|керівництв|руководств|совет директоров|рада директорів|董事会|管理层|领导层|周报|简报|取締役会|経営陣|経営層|週報|이사회|경영진|주간 보고|مجلس الإدارة|القيادة|التنفيذيين|تقرير أسبوعي/i,
/* finding information */
/suchen|wissensmanagement|richtlinie|verstreut|cherch|introuvable|dispers|politiques internes|buscar|dispersa|encontrar|política interna|procurar|espalhad|mencari|kebijakan|tersebar|пошук|поиск|шука|регламент|розкидан|разбросан|查找|搜索|制度|分散|知识库|探す|検索|規程|散在|ナレッジ|검색|규정|흩어|지식|البحث|سياسات|مبعثرة|متناثرة/i,
/* sales and proposals */
/vertrieb|angebotserstell|angebote|ausschreibung|propositions commerciales|appels? d.offres|devis|prospection|ventas|propuestas|licitaci|cotizaci|vendas|propostas|licitaç|orçament|penjualan|proposal|penawaran|tender|продаж|коммерческ\S* предложен|комерційн\S* пропозиц|тендер|销售|商机|投标|报价|营业|営業|提案|見積|入札|영업|제안서|입찰|견적|المبيعات|عروض|مناقصات/i,
/* internal requests */
/genehmig|beschaffung|einkauf|lieferant|urlaubsantr|personalabteilung|logistik|demandes internes|approvisionnement|fournisseur|validation des demandes|ressources humaines|solicitudes|aprobaci|proveedor|recursos humanos|solicitaç|aprovaç|fornecedor|permintaan|persetujuan|pemasok|pengadaan|заявк|погодженн|согласован|закуп|постачальник|поставщик|кадров|审批|采购|供应商|人事|招聘|申请|承認|調達|仕入|稟議|採用|승인|구매|공급업체|인사|채용|물류|طلبات|اعتماد|المشتريات|الموردين|الموارد البشرية/i,
/* follow-ups */
/besprechung|protokoll|nachfass|posteingang|réunion|compte.rendu|relance|boîte mail|reuniones|reunión|seguimiento|correos|reuniões|reunião|acompanhamento|e-?mails|rapat|notulen|tindak lanjut|зустріч|нарад|встреч|совещан|протокол|пошт|почт|переписк|会议|纪要|跟进|邮件|聊天|会議|議事録|フォロー|メール|회의|후속|이메일|메일|اجتماع|محاضر|متابعة|البريد/i,
/* sensitive data */
/vertraulich|datenschutz|dsgvo|passwort|passwörter|patient|confidentiel|rgpd|mot de passe|confidencial|privacidad|contraseñ|privacidade|senha|paciente|rahasia|kata sandi|pasien|конфіденц|конфиденц|парол|персональн|пацієнт|пациент|保密|机密|隐私|密码|患者|病历|機密|個人情報|パスワード|診療|기밀|개인정보|비밀번호|환자|سرية|الخصوصية|كلمات المرور|المرضى|البيانات الشخصية/i
],
pain:/stunde|langsam|manuell|von hand|dauert|verzöger|fehler|heure|lent|manuel|à la main|erreur|retard|hora|lento|a mano|manual|demora|atraso|à mão|berjam|lambat|terlambat|kesalahan|годин|часы|часов|вручну|вручную|ручн|повільн|медленн|помилк|ошибк|затрим|小时|手工|手动|人工|延误|缓慢|出错|错误|耗时|時間|手作業|手入力|遅|ミス|시간|수작업|수기|지연|느리|실수|오류|ساعة|ساعات|يدوي|بطيء|تأخ|أخطاء|تستغرق/i,
own:/eigene[rn]? (server|hardware|modell)|serveurs? (internes|à nous)|sur site|servidor(es)? propio|servidor(es)? próprio|server sendiri|власн\S* сервер|собственн\S* сервер|自有服务器|本地模型|自社サーバー|オンプレ|자체 서버|온프레미스|خوادمنا|في مقرنا/i,
iso:/ohne internet|abgeschottet|behörde|ministerium|sans internet|isolé|ministère|sin internet|aislad|ministerio|sem internet|isolad|ministério|tanpa internet|terisolasi|kementerian|без інтернет|без интернет|ізольован|изолирован|міністерств|министерств|госучрежден|物理隔离|断网|政府|央行|ネット接続なし|閉域|省庁|망분리|정부|부처|بدون إنترنت|معزول|حكوم|وزارة|البنك المركزي/i,
people:/(\d[\d.,]*)\s*[-‐]?\s*(?:köpf|mitarbeit|personen|leute|beschäftigt|personnes|salariés|employés|collaborateurs|personas|empleados|trabajadores|pessoas|funcionários|colaboradores|orang|karyawan|pegawai|человек|сотрудник|працівник|співробітник|осіб|людей|人|名|명|موظف|شخص|أشخاص)/i
};
