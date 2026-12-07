"""Localised overview pages for wisedata.sg, rendered by build_i18n.py.

Twelve language versions are planned: English (the site), Korean, Simplified Chinese, Japanese, Spanish, French,
Brazilian Portuguese, Indonesian, German (Germany), Austrian German, Ukrainian and Arabic. Each page is a faithful summary of
the English home page and Trust Center: the same claims and the same limits, and no new ones.
The English pages remain the reference and the legal pages stay in English; each page says so.

These texts are written for review by a native-speaking professional before they are relied on in a market
(see compliance/localisation-review.md)."""

CO_LINE = 'Wise Data Pte. Ltd., UEN 202317584K, 883 North Bridge Road, #17-05, Southbank, Singapore 198785.'
MAIL = 'be@wisedata.sg'


def page(sections):
    return [(i, h, b) for i, h, b in sections]


def ul(items):
    return '<ul>\n' + '\n'.join('<li>%s</li>' % i for i in items) + '\n</ul>'


def build(a):
    """a: the translated pieces of one language, in the same order as the English page."""
    about = '<p>%s</p>\n%s' % (a['about_p'], ul(a['about_ul']))
    infra = '<p>%s</p>' % a['infra_p']
    crypto = '%s\n<p>%s</p>' % (ul(a['crypto_ul']), a['crypto_p'])
    gov = ul(a['gov_ul'])
    status = '<div class="box"><p>%s</p></div>\n<p>%s</p>\n<p>%s</p>' % (a['status_box'], a['status_region'], a['status_goal'])
    contact = ('<p>%s: <a href="/#h-contact">%s</a> · %s: <a href="/#gov">%s</a> · %s: <a href="mailto:%s">%s</a> (%s). %s</p>\n'
               '<p>%s <a href="/legal/">%s</a></p>') % (
        a['c_biz'], a['c_biz_l'], a['c_gov'], a['c_gov_l'], a['c_docs'], MAIL, MAIL, a['c_subj'], a['c_lang'], CO_LINE, a['c_legal'])
    return page([('about', a['h_about'], about), ('infra', a['h_infra'], infra), ('crypto', a['h_crypto'], crypto),
                 ('gov', a['h_gov'], gov), ('status', a['h_status'], status), ('contact', a['h_contact'], contact)])


def lang(code, html_lang, hreflang, native, title, seo_title, desc, eyebrow, meta, contents, a):
    return {'html_lang': html_lang, 'hreflang': hreflang, 'native': native, 'title': title, 'seo_title': seo_title,
            'desc': desc, 'eyebrow': eyebrow, 'meta': meta, 'contents': contents, 'sections': build(a)}


LANGS = {}

LANGS['ko'] = lang('ko', 'ko', 'ko-KR', '한국어',
 '안전한 인텔리전스. 당신의 통제 아래.',
 'Wise Data | 포스트 퀀텀 시대를 위한 프라이빗 AI 및 암호 인프라',
 '고객이 소유한 하드웨어 위에 구축하는 프라이빗 AI 환경과 암호 기반. 정보를 보호하고, AI 에이전트를 통제하며, 포스트 퀀텀 전환을 준비합니다.',
 'Wise Data · 한국어', 'Wise Data Pte. Ltd. · 싱가포르 · 한국어 개요. 영어 원문이 기준입니다.', '목차',
 dict(
  h_about='우리가 하는 일',
  about_p='Wise Data는 포스트 퀀텀 시대로의 전환을 위한 프라이빗 AI 환경과 암호 기반을 구축합니다. 조직이 민감한 정보를 보호하고, 스스로 통제하는 인프라 안에서 AI를 운영하며, 핵심 시스템을 차세대 암호 보안에 대비하도록 돕습니다.',
  about_ul=['<b>정보 보호.</b> 데이터가 기기를 떠나기 전에 기기에서 암호화하고, 키를 관리하며, 접근을 통제합니다.',
            '<b>AI 통제.</b> 프라이빗 AI, 권한이 정해진 에이전트, 민감한 작업에 대한 사람의 승인.',
            '<b>암호 체계 준비.</b> 구현된 범위에서의 하이브리드 포스트 퀀텀 보호와, 표준에 따른 전환을 위한 암호 민첩성.'],
  h_infra='고객의 인프라',
  infra_p='소프트웨어는 고객이 직접 선택하고 비용을 부담하며 소유하는 하드웨어에서 실행됩니다. 입문용 워크로드에는 Apple Mac mini, 더 강력한 로컬 모델에는 NVIDIA DGX Spark, 또는 여러 대의 GPU 서버를 사용할 수 있습니다. Wise Data는 소프트웨어와 설정을 제공하며, 고객 데이터를 호스팅하거나 컴퓨팅 자원을 임대하지 않습니다.',
  h_crypto='솔직하게 설명하는 암호 체계',
  crypto_ul=['콘텐츠는 기기에서 AES-256-GCM으로 암호화됩니다. 키는 기기에서 생성되며 Wise Data에 전달되지 않습니다.',
             '지원되는 봉인 공유 흐름에서 X25519와 ML-KEM-768(NIST FIPS 203)을 결합한 하이브리드 키 설정을 사용합니다.',
             '서명은 Ed25519로, 고전 암호 방식입니다. 포스트 퀀텀 서명(ML-DSA)은 계획 중이며 아직 구현되지 않았습니다.',
             '당사 릴레이는 연결 메타데이터를 볼 수 있으나 콘텐츠는 볼 수 없습니다.'],
  crypto_p='이 시스템은 포스트 퀀텀 전환을 염두에 두고 설계되었다고 설명합니다. 어느 부분도 “양자 컴퓨터에 안전하다”고 표현하지 않습니다.',
  h_gov='정부 및 공공 부문을 위해',
  gov_ul=['<b>기관 간 문서 교환:</b> 문서는 전송 전에 발신자의 기기에서 봉인됩니다.',
          '<b>폐쇄형 아카이브의 AI:</b> 기관 자체 하드웨어의 로컬 모델이 문서를 읽습니다. 기관이 외부 AI 서비스를 연결하지 않는 한 외부로 전송되는 것은 없습니다.',
          '<b>초안까지만, 결정은 사람이:</b> 에이전트는 준비만 하며, 결정과 서명은 책임 있는 담당자에게 남습니다.',
          '<b>국내 운영:</b> 모든 것이 기관의 자체 시설 또는 데이터센터에서 실행됩니다.'],
  h_status='인증·감사 현황',
  status_box='현재 Wise Data는 독립적인 보안 인증을 보유하고 있지 않으며, 완료된 독립 감사도 없습니다. 프로그램은 시작되었습니다. 침투 테스트와 ISO/IEC 27001 준비를 진행 중입니다.',
  status_region='각 시장의 개인정보 보호 및 공공 부문 보안 요건은 현지 법률 자문과 함께 시장별로 평가할 예정입니다. 언급된 프레임워크는 평가 대상일 뿐, 준수를 주장하는 것이 아닙니다.',
  status_goal='저희의 목표는 기술·법률 실사에 저희를 초대하실 수 있을 만큼 충분한 근거를 제공하는 것입니다. 자세한 내용은 <a href="/trust/">Trust Center</a>(영어)를 참조하세요.',
  h_contact='문의',
  c_biz='기업', c_biz_l='문의 양식', c_gov='정부 및 공공 부문', c_gov_l='공공 부문 양식', c_docs='문서 및 설문',
  c_subj='제목에 “Due diligence”를 적어 주세요', c_lang='업무 언어는 영어입니다.', c_legal='법적 고지(영어)'))

LANGS['zh'] = lang('zh', 'zh-CN', 'zh-CN', '简体中文',
 '安全的智能，由您掌控。',
 'Wise Data | 面向后量子时代的私有 AI 与密码基础设施',
 '在您自有的硬件上部署私有 AI 环境与密码基础。保护信息，管控 AI 智能体，为后量子迁移做好准备。',
 'Wise Data · 简体中文', 'Wise Data Pte. Ltd. · 新加坡 · 中文概览。以英文版本为准。', '目录',
 dict(
  h_about='我们做什么',
  about_p='Wise Data 为向后量子时代的过渡部署私有 AI 环境与密码基础。我们帮助组织保护敏感信息，在自己掌控的基础设施内运行 AI，并让关键系统为下一代密码安全做好准备。',
  about_ul=['<b>保护信息。</b>数据离开设备前先在设备上加密，并提供密钥管理和受控访问。',
            '<b>管控 AI。</b>私有 AI、权限明确的智能体，以及对敏感操作的人工批准。',
            '<b>准备密码体系。</b>在已实现的范围内提供混合后量子保护，并具备密码敏捷性，以便按标准迁移。'],
  h_infra='您的基础设施',
  infra_p='软件运行在客户自行选择、出资并拥有的硬件上：入门级负载可用 Apple Mac mini，更强的本地模型可用 NVIDIA DGX Spark，也可使用多台 GPU 服务器。Wise Data 提供软件与部署，不托管客户数据，也不出租算力。',
  h_crypto='如实说明的密码技术',
  crypto_ul=['内容在设备上使用 AES-256-GCM 加密；密钥在设备上生成，从不传到 Wise Data。',
             '在受支持的密封共享流程中，使用 X25519 与 ML-KEM-768（NIST FIPS 203）的混合密钥建立。',
             '签名使用 Ed25519，属于经典算法。后量子签名（ML-DSA）已列入计划，尚未实现。',
             '我们的中继只能看到连接元数据，看不到内容。'],
  crypto_p='我们将该系统描述为“为后量子过渡而设计”，不会把其中任何部分称为“绝对量子安全”。',
  h_gov='面向政府与公共部门',
  gov_ul=['<b>机构间文件交换：</b>文件在发送前先在发送方设备上密封。',
          '<b>封闭档案上的 AI：</b>机构自有硬件上的本地模型读取档案。除非机构自行接入外部 AI 服务，否则不会向外部发送任何内容。',
          '<b>只起草，不决定：</b>智能体负责准备；决定和签署仍由负责的人员作出。',
          '<b>境内运行：</b>一切都运行在机构自己的场地或数据中心内。'],
  h_status='认证与审计现状',
  status_box='目前 Wise Data 尚未持有任何独立的安全认证，也没有完成任何独立审计。相关工作已经启动：渗透测试和 ISO/IEC 27001 的准备正在进行。',
  status_region='各市场的数据保护与公共部门安全要求，将与当地法律顾问一起逐个市场评估。文中提到的框架是评估目标，并非合规声明。',
  status_goal='我们的目标是提供足够的证据，让您邀请我们参加完整的技术与法律尽职调查。详情见 <a href="/trust/">Trust Center</a>（英文）。',
  h_contact='联系我们',
  c_biz='企业', c_biz_l='咨询表单', c_gov='政府与公共部门', c_gov_l='公共部门表单', c_docs='文件与问卷',
  c_subj='请在主题中注明“Due diligence”', c_lang='我们的工作语言为英语。', c_legal='法律声明（英文）'))

LANGS['ja'] = lang('ja', 'ja', 'ja-JP', '日本語',
 '安全なインテリジェンスを、あなたの管理下に。',
 'Wise Data | ポスト量子時代のためのプライベートAIと暗号基盤',
 'お客様が所有するハードウェア上に、プライベートAI環境と暗号基盤を構築。情報を保護し、AIエージェントを統制し、ポスト量子への移行に備えます。',
 'Wise Data · 日本語', 'Wise Data Pte. Ltd. · シンガポール · 日本語の概要。英語版が正本です。', '目次',
 dict(
  h_about='私たちの取り組み',
  about_p='Wise Dataは、ポスト量子時代への移行に向けて、プライベートAI環境と暗号基盤を構築します。機密情報の保護、自社が管理するインフラ内でのAI運用、そして重要なシステムの次世代暗号セキュリティへの備えを支援します。',
  about_ul=['<b>情報を守る。</b>データが端末を離れる前に端末上で暗号化し、鍵管理とアクセス制御を行います。',
            '<b>AIを統制する。</b>プライベートAI、権限を定めたエージェント、機微な操作に対する人間の承認。',
            '<b>暗号に備える。</b>実装済みの範囲でのハイブリッドなポスト量子保護と、標準に沿った移行のための暗号アジリティ。'],
  h_infra='お客様のインフラ',
  infra_p='ソフトウェアは、お客様が選び、費用を負担し、所有するハードウェア上で動作します。エントリー向けのワークロードにはApple Mac mini、より高性能なローカルモデルにはNVIDIA DGX Spark、または複数のGPUサーバーを利用できます。Wise Dataはソフトウェアとセットアップを提供し、お客様のデータをホストせず、計算資源の貸し出しも行いません。',
  h_crypto='率直に説明する暗号技術',
  crypto_ul=['コンテンツは端末上でAES-256-GCMにより暗号化されます。鍵は端末で生成され、Wise Dataには渡りません。',
             '対応する封印共有のフローでは、X25519とML-KEM-768（NIST FIPS 203）を組み合わせたハイブリッド鍵確立を使用します。',
             '署名にはEd25519を使用しており、これは従来型の方式です。ポスト量子署名（ML-DSA）は計画段階で、未実装です。',
             '当社のリレーが見られるのは接続メタデータであり、コンテンツではありません。'],
  crypto_p='本システムは、ポスト量子への移行を見据えて設計されたものと説明しています。どの部分も「量子コンピューターに対して安全」とは表現しません。',
  h_gov='政府・公共部門向け',
  gov_ul=['<b>機関間の文書交換：</b>文書は送信前に、送信者の端末上で封印されます。',
          '<b>閉じたアーカイブ上のAI：</b>機関自身のハードウェア上のローカルモデルが文書を読みます。機関が外部のAIサービスを接続しない限り、外部には何も送られません。',
          '<b>AIは起案まで、決定は人：</b>エージェントが準備し、決定と署名は責任ある担当者が行います。',
          '<b>国内での運用：</b>すべて機関自身の施設またはデータセンター内で動作します。'],
  h_status='保証・監査の現状',
  status_box='現在、Wise Dataは独立したセキュリティ認証を取得しておらず、完了した独立監査もありません。取り組みは開始しており、ペネトレーションテストとISO/IEC 27001の準備を進めています。',
  status_region='各市場の個人情報保護および公共部門のセキュリティ要件は、現地の法律顧問とともに市場ごとに評価します。挙げているフレームワークは評価の対象であり、準拠を主張するものではありません。',
  status_goal='私たちの目標は、技術面・法務面の詳細なデューデリジェンスに私たちをお招きいただけるだけの根拠をお示しすることです。詳細は<a href="/trust/">Trust Center</a>（英語）をご覧ください。',
  h_contact='お問い合わせ',
  c_biz='企業のお客様', c_biz_l='お問い合わせフォーム', c_gov='政府・公共部門', c_gov_l='公共部門向けフォーム', c_docs='資料・質問票',
  c_subj='件名に「Due diligence」とご記入ください', c_lang='業務言語は英語です。', c_legal='法的通知（英語）'))

LANGS['es'] = lang('es', 'es-ES', 'es-ES', 'Español',
 'Inteligencia segura. Bajo su control.',
 'Wise Data | IA privada y criptografía para la era poscuántica',
 'Entornos de IA privada y bases criptográficas sobre hardware de su propiedad. Proteja la información, gobierne los agentes de IA y prepare la migración poscuántica.',
 'Wise Data · Español', 'Wise Data Pte. Ltd. · Singapur · Resumen en español. Prevalece la versión en inglés.', 'Contenido',
 dict(
  h_about='Qué hacemos',
  about_p='Wise Data implanta entornos de IA privada y bases criptográficas para la transición a la era poscuántica. Ayudamos a las organizaciones a proteger la información sensible, ejecutar la IA dentro de una infraestructura que controlan y preparar sus sistemas críticos para la próxima generación de seguridad criptográfica.',
  about_ul=['<b>Proteger la información.</b> Cifrado en el dispositivo antes de que los datos salgan de él, gestión de claves y acceso controlado.',
            '<b>Gobernar la IA.</b> IA privada, agentes con permisos definidos y aprobación humana para las acciones sensibles.',
            '<b>Preparar la criptografía.</b> Protección poscuántica híbrida donde está implementada y agilidad criptográfica para migrar conforme a estándares.'],
  h_infra='Su infraestructura',
  infra_p='El software funciona en hardware que el cliente elige, financia y posee: un Apple Mac mini para cargas de entrada, un NVIDIA DGX Spark para modelos locales más capaces o varios servidores con GPU. Wise Data aporta el software y la puesta en marcha; no aloja datos de clientes ni alquila capacidad de cómputo.',
  h_crypto='Criptografía, descrita con honestidad',
  crypto_ul=['El contenido se cifra en el dispositivo con AES-256-GCM; las claves se crean allí y nunca llegan a Wise Data.',
             'Establecimiento híbrido de claves X25519 con ML-KEM-768 (NIST FIPS 203) en los flujos compatibles de uso compartido sellado.',
             'Las firmas son Ed25519, es decir, clásicas. Las firmas poscuánticas (ML-DSA) están previstas, no implementadas.',
             'Nuestro servidor de retransmisión (relay) ve metadatos de conexión, no el contenido.'],
  crypto_p='Describimos el sistema como diseñado para la transición poscuántica. Ninguna parte se presenta como «a prueba de ordenadores cuánticos».',
  h_gov='Para administraciones y sector público',
  gov_ul=['<b>Intercambio entre organismos:</b> los documentos se sellan en el dispositivo del remitente antes de enviarse.',
          '<b>IA sobre archivos cerrados:</b> un modelo local, en el hardware de la institución, lee los expedientes. Nada se envía a un servicio de IA externo, salvo que la institución conecte uno.',
          '<b>Borradores, no decisiones:</b> los agentes preparan; las decisiones y las firmas siguen en manos de un responsable.',
          '<b>Dentro del país:</b> todo funciona en las instalaciones o el centro de datos de la propia institución.'],
  h_status='Estado de las auditorías',
  status_box='Wise Data no cuenta hoy con ninguna certificación independiente de seguridad y no hay ninguna auditoría independiente terminada. El programa ha empezado: se prepara una prueba de penetración y la certificación ISO/IEC 27001.',
  status_region='Los requisitos locales de protección de datos y de seguridad en el sector público se evaluarán mercado a mercado con asesoría jurídica local. Los marcos citados son objetivos de evaluación, no declaraciones de cumplimiento.',
  status_goal='Nuestro objetivo es darle pruebas suficientes para que nos invite a una diligencia debida técnica y jurídica completa. Detalles en el <a href="/trust/">Trust Center</a> (en inglés).',
  h_contact='Contacto',
  c_biz='Empresas', c_biz_l='formulario de consulta', c_gov='Administraciones y sector público', c_gov_l='formulario para el sector público', c_docs='Documentos y cuestionarios',
  c_subj='indique «Due diligence» en el asunto', c_lang='Nuestro idioma de trabajo es el inglés.', c_legal='Aviso legal (en inglés)'))

LANGS['fr'] = lang('fr', 'fr-FR', 'fr-FR', 'Français',
 'Une intelligence sûre. Sous votre contrôle.',
 'Wise Data | IA privée et cryptographie pour l’ère post-quantique',
 'IA privée et fondations cryptographiques sur votre propre matériel. Protégez l’information, encadrez les agents d’IA, préparez la migration post-quantique.',
 'Wise Data · Français', 'Wise Data Pte. Ltd. · Singapour · Présentation en français. La version anglaise fait foi.', 'Sommaire',
 dict(
  h_about='Ce que nous faisons',
  about_p='Wise Data met en place des environnements d’IA privée et des fondations cryptographiques pour la transition vers l’ère post-quantique. Nous aidons les organisations à protéger les informations sensibles, à faire fonctionner l’IA dans une infrastructure qu’elles maîtrisent et à préparer leurs systèmes critiques à la prochaine génération de sécurité cryptographique.',
  about_ul=['<b>Protéger l’information.</b> Chiffrement sur l’appareil avant que les données ne le quittent, gestion des clés et accès contrôlé.',
            '<b>Encadrer l’IA.</b> IA privée, agents aux permissions définies et validation humaine des actions sensibles.',
            '<b>Préparer la cryptographie.</b> Protection post-quantique hybride là où elle est mise en œuvre, et agilité cryptographique pour migrer selon les normes.'],
  h_infra='Votre infrastructure',
  infra_p='Le logiciel fonctionne sur du matériel que le client choisit, finance et possède : un Apple Mac mini pour les charges d’entrée de gamme, un NVIDIA DGX Spark pour des modèles locaux plus puissants, ou plusieurs serveurs GPU. Wise Data fournit le logiciel et la mise en place ; elle n’héberge pas les données des clients et ne loue pas de puissance de calcul.',
  h_crypto='La cryptographie, décrite honnêtement',
  crypto_ul=['Le contenu est chiffré sur l’appareil avec AES-256-GCM ; les clés y sont créées et n’atteignent jamais Wise Data.',
             'Établissement de clés hybride X25519 avec ML-KEM-768 (NIST FIPS 203) dans les flux de partage scellé pris en charge.',
             'Les signatures sont en Ed25519, donc classiques. Les signatures post-quantiques (ML-DSA) sont prévues, non mises en œuvre.',
             'Notre relais voit des métadonnées de connexion, pas le contenu.'],
  crypto_p='Nous décrivons le système comme conçu pour la transition post-quantique. Aucune de ses parties n’est présentée comme « à l’épreuve du quantique ».',
  h_gov='Pour l’administration et le secteur public',
  gov_ul=['<b>Échanges entre administrations :</b> les documents sont scellés sur l’appareil de l’expéditeur avant d’être transmis.',
          '<b>IA sur archives fermées :</b> un modèle local, sur le matériel de l’institution, lit les dossiers. Rien n’est envoyé à un service d’IA externe, sauf si l’institution en connecte un.',
          '<b>Préparer, pas décider :</b> les agents préparent ; les décisions et les signatures restent à un responsable.',
          '<b>Sur le territoire :</b> tout fonctionne dans les locaux ou le centre de données de l’institution.'],
  h_status='État des audits',
  status_box='Wise Data ne détient aujourd’hui aucune certification de sécurité indépendante, et aucun audit indépendant n’est achevé. Le programme est lancé : un test d’intrusion est en préparation, de même que la certification ISO/IEC 27001.',
  status_region='Les exigences locales de protection des données et de sécurité du secteur public seront évaluées marché par marché, avec un conseil juridique local. Les référentiels cités sont des cibles d’évaluation, non des déclarations de conformité.',
  status_goal='Notre objectif est de vous donner assez d’éléments pour nous inviter à un audit préalable (due diligence) technique et juridique complet. Détails dans le <a href="/trust/">Trust Center</a> (en anglais).',
  h_contact='Contact',
  c_biz='Entreprises', c_biz_l='formulaire de demande', c_gov='Administrations et secteur public', c_gov_l='formulaire dédié', c_docs='Documents et questionnaires',
  c_subj='mentionnez « Due diligence » en objet', c_lang='Notre langue de travail est l’anglais.', c_legal='Mentions légales (en anglais)'))

LANGS['pt-br'] = lang('pt-br', 'pt-BR', 'pt-BR', 'Português (Brasil)',
 'Inteligência segura. Sob o seu controle.',
 'Wise Data | IA privada e criptografia para a era pós-quântica',
 'Ambientes de IA privada e bases criptográficas em hardware de sua propriedade. Proteja informações, governe agentes de IA e prepare a migração pós-quântica.',
 'Wise Data · Português', 'Wise Data Pte. Ltd. · Singapura · Resumo em português. Prevalece a versão em inglês.', 'Conteúdo',
 dict(
  h_about='O que fazemos',
  about_p='A Wise Data implanta ambientes de IA privada e bases criptográficas para a transição à era pós-quântica. Ajudamos organizações a proteger informações sensíveis, executar IA dentro de uma infraestrutura que controlam e preparar sistemas críticos para a próxima geração de segurança criptográfica.',
  about_ul=['<b>Proteger a informação.</b> Criptografia no dispositivo antes de os dados saírem dele, gestão de chaves e acesso controlado.',
            '<b>Governar a IA.</b> IA privada, agentes com permissões definidas e aprovação humana para ações sensíveis.',
            '<b>Preparar a criptografia.</b> Proteção pós-quântica híbrida onde implementada e agilidade criptográfica para migrar conforme os padrões.'],
  h_infra='Sua infraestrutura',
  infra_p='O software roda em hardware que o cliente escolhe, financia e possui: um Apple Mac mini para cargas de entrada, um NVIDIA DGX Spark para modelos locais mais capazes ou vários servidores com GPU. A Wise Data fornece o software e a implantação; não hospeda dados de clientes nem aluga capacidade de processamento.',
  h_crypto='Criptografia, descrita com honestidade',
  crypto_ul=['O conteúdo é criptografado no dispositivo com AES-256-GCM; as chaves são criadas lá e nunca chegam à Wise Data.',
             'Estabelecimento híbrido de chaves X25519 com ML-KEM-768 (NIST FIPS 203) nos fluxos de compartilhamento lacrado compatíveis.',
             'As assinaturas são Ed25519, ou seja, clássicas. Assinaturas pós-quânticas (ML-DSA) estão planejadas, não implementadas.',
             'Nosso servidor de retransmissão (relay) vê metadados de conexão, não o conteúdo.'],
  crypto_p='Descrevemos o sistema como projetado para a transição pós-quântica. Nenhuma parte é apresentada como “à prova de computação quântica”.',
  h_gov='Para governo e setor público',
  gov_ul=['<b>Troca entre órgãos:</b> os documentos são lacrados no dispositivo do remetente antes de serem enviados.',
          '<b>IA em arquivos fechados:</b> um modelo local, no hardware da instituição, lê os processos. Nada é enviado a um serviço de IA externo, a menos que a instituição conecte um.',
          '<b>Minutas, não decisões:</b> os agentes preparam; decisões e assinaturas permanecem com um responsável.',
          '<b>Dentro do país:</b> tudo funciona nas instalações ou no data center da própria instituição.'],
  h_status='Situação das auditorias',
  status_box='Hoje a Wise Data não possui certificação independente de segurança, e nenhuma auditoria independente foi concluída. O programa começou: um teste de invasão (pentest) está sendo preparado, assim como a certificação ISO/IEC 27001.',
  status_region='Os requisitos locais de proteção de dados e de segurança no setor público serão avaliados mercado a mercado, com assessoria jurídica local. Os frameworks citados são objetos de avaliação, não declarações de conformidade.',
  status_goal='Nosso objetivo é oferecer evidências suficientes para que você nos convide a uma due diligence técnica e jurídica completa. Detalhes no <a href="/trust/">Trust Center</a> (em inglês).',
  h_contact='Contato',
  c_biz='Empresas', c_biz_l='formulário de contato', c_gov='Governo e setor público', c_gov_l='formulário para o setor público', c_docs='Documentos e questionários',
  c_subj='indique “Due diligence” no assunto', c_lang='Nosso idioma de trabalho é o inglês.', c_legal='Aviso legal (em inglês)'))

LANGS['id'] = lang('id', 'id-ID', 'id-ID', 'Bahasa Indonesia',
 'Kecerdasan yang aman. Di bawah kendali Anda.',
 'Wise Data | AI privat dan kriptografi untuk era pasca-kuantum',
 'Lingkungan AI privat dan fondasi kriptografi di perangkat keras milik Anda sendiri. Lindungi informasi, atur agen AI, dan siapkan migrasi pasca-kuantum.',
 'Wise Data · Bahasa Indonesia', 'Wise Data Pte. Ltd. · Singapura · Ringkasan dalam bahasa Indonesia. Yang berlaku adalah versi bahasa Inggris.', 'Isi',
 dict(
  h_about='Apa yang kami lakukan',
  about_p='Wise Data menyiapkan lingkungan AI privat dan fondasi kriptografi untuk transisi ke era pasca-kuantum. Kami membantu organisasi melindungi informasi sensitif, menjalankan AI di dalam infrastruktur yang mereka kendalikan, dan menyiapkan sistem penting untuk keamanan kriptografi generasi berikutnya.',
  about_ul=['<b>Lindungi informasi.</b> Enkripsi di perangkat sebelum data meninggalkannya, pengelolaan kunci, dan akses yang terkendali.',
            '<b>Atur AI.</b> AI privat, agen dengan izin yang ditetapkan, dan persetujuan manusia untuk tindakan sensitif.',
            '<b>Siapkan kriptografi.</b> Perlindungan pasca-kuantum hibrida di bagian yang sudah diterapkan, dan kelincahan kriptografi untuk migrasi berbasis standar.'],
  h_infra='Infrastruktur Anda',
  infra_p='Perangkat lunak berjalan di perangkat keras yang dipilih, didanai, dan dimiliki pelanggan: Apple Mac mini untuk beban kerja awal, NVIDIA DGX Spark untuk model lokal yang lebih besar, atau beberapa server GPU. Wise Data menyediakan perangkat lunak dan pemasangan, tidak menyimpan data pelanggan, dan tidak menyewakan daya komputasi.',
  h_crypto='Kriptografi, dijelaskan apa adanya',
  crypto_ul=['Konten dienkripsi dengan AES-256-GCM di perangkat; kunci dibuat di sana dan tidak pernah sampai ke Wise Data.',
             'Pertukaran kunci hibrida X25519 dengan ML-KEM-768 (NIST FIPS 203) pada alur berbagi tersegel yang didukung.',
             'Tanda tangan digital menggunakan Ed25519, yang bersifat klasik. Tanda tangan pasca-kuantum (ML-DSA) direncanakan, belum diterapkan.',
             'Server relay kami melihat metadata koneksi, bukan isi konten.'],
  crypto_p='Kami menyebut sistem ini dirancang untuk transisi pasca-kuantum. Tidak ada bagiannya yang kami sebut “tahan kuantum”.',
  h_gov='Untuk pemerintah dan sektor publik',
  gov_ul=['<b>Pertukaran antarinstansi:</b> dokumen disegel di perangkat pengirim sebelum dikirim.',
          '<b>AI pada arsip tertutup:</b> model lokal di perangkat keras instansi membaca berkas. Tidak ada yang dikirim ke layanan AI luar kecuali instansi menghubungkannya.',
          '<b>Draf, bukan keputusan:</b> agen menyiapkan; keputusan dan tanda tangan tetap pada pejabat yang bertanggung jawab.',
          '<b>Di dalam negeri:</b> semuanya berjalan di gedung atau pusat data milik instansi sendiri.'],
  h_status='Status audit',
  status_box='Saat ini Wise Data belum memiliki sertifikasi keamanan independen, dan belum ada audit independen yang selesai. Programnya sudah dimulai: uji penetrasi sedang disiapkan, begitu pula sertifikasi ISO/IEC 27001.',
  status_region='Untuk Indonesia, kami akan menilai: UU Pelindungan Data Pribadi (UU PDP), pendaftaran Penyelenggara Sistem Elektronik (PSE) bila berlaku, dan persyaratan SPBE untuk sistem pemerintahan berbasis elektronik. Penilaian dahulu, lalu nasihat hukum setempat. Kerangka yang disebut adalah sasaran penilaian, bukan klaim kepatuhan.',
  status_goal='Tujuan kami adalah memberi cukup bukti agar Anda mengundang kami ke uji tuntas teknis dan hukum secara penuh. Rincian ada di <a href="/trust/">Trust Center</a> (bahasa Inggris).',
  h_contact='Kontak',
  c_biz='Perusahaan', c_biz_l='formulir permintaan', c_gov='Pemerintah dan sektor publik', c_gov_l='formulir pemerintah', c_docs='Dokumen dan kuesioner',
  c_subj='tulis “Due diligence” pada subjek', c_lang='Bahasa kerja kami adalah bahasa Inggris.', c_legal='Informasi hukum (bahasa Inggris)'))

_DE = dict(
  h_about='Was wir tun',
  about_p='Wise Data richtet private KI-Umgebungen und kryptografische Grundlagen für den Übergang in die Post-Quanten-Ära ein. Wir helfen Organisationen, sensible Informationen zu schützen, KI innerhalb ihrer eigenen Infrastruktur zu betreiben und kritische Systeme auf die nächste Generation kryptografischer Sicherheit vorzubereiten.',
  about_ul=['<b>Informationen schützen.</b> Verschlüsselung auf dem Gerät, bevor Daten es verlassen, Schlüsselverwaltung und kontrollierter Zugriff.',
            '<b>KI steuern.</b> Private KI, Agenten mit festgelegten Berechtigungen und menschliche Freigabe für sensible Aktionen.',
            '<b>Kryptografie vorbereiten.</b> Hybrider Post-Quanten-Schutz, wo implementiert, und kryptografische Agilität für die Migration nach Standards.'],
  h_infra='Ihre Infrastruktur',
  infra_p='Die Software läuft auf Hardware, die der Kunde auswählt, finanziert und besitzt: ein Apple Mac mini für den Einstieg, eine NVIDIA DGX Spark für leistungsfähigere lokale Modelle oder mehrere GPU-Server. Wise Data liefert Software und Einrichtung, hostet keine Kundendaten und vermietet keine Rechenleistung.',
  h_crypto='Kryptografie, ehrlich beschrieben',
  crypto_ul=['Inhalte werden mit AES-256-GCM auf dem Gerät verschlüsselt; die Schlüssel entstehen dort und erreichen Wise Data nie.',
             'Hybride Schlüsselvereinbarung X25519 mit ML-KEM-768 (NIST FIPS 203) in unterstützten Abläufen für versiegelte Freigaben.',
             'Signaturen sind Ed25519 und damit klassisch. Post-Quanten-Signaturen (ML-DSA) sind geplant, nicht umgesetzt.',
             'Unser Relay-Server sieht Verbindungsmetadaten, keine Inhalte.'],
  crypto_p='Wir beschreiben das System als für den Post-Quanten-Übergang ausgelegt. Kein Teil davon wird als „quantensicher“ bezeichnet.',
  h_gov='Für Verwaltung und öffentlichen Sektor',
  gov_ul=['<b>Behördenübergreifender Austausch:</b> Dokumente werden auf dem Gerät des Absenders versiegelt, bevor sie übertragen werden.',
          '<b>KI auf geschlossenen Archiven:</b> Ein lokales Modell auf der Hardware der Institution liest Akten. Nichts geht an einen externen KI-Dienst, sofern die Institution keinen anbindet.',
          '<b>Entwürfe, keine Entscheidungen:</b> Agenten bereiten vor; Entscheidungen und Unterschriften bleiben bei einer verantwortlichen Person.',
          '<b>Betrieb im Inland:</b> Alles läuft in den Räumen oder im Rechenzentrum der Institution.'],
  h_status='Stand der Prüfungen',
  status_box='Wise Data hat derzeit keine unabhängige Sicherheitszertifizierung, und kein unabhängiges Audit ist abgeschlossen. Das Programm hat begonnen: Ein Penetrationstest wird vorbereitet, ebenso die Zertifizierung nach ISO/IEC 27001.',
  status_goal='Unser Ziel ist, Ihnen genug Belege zu geben, um uns zu einer vollständigen technischen und rechtlichen Due Diligence einzuladen. Details im <a href="/trust/">Trust Center</a> (Englisch).',
  h_contact='Kontakt',
  c_biz='Unternehmen', c_biz_l='Anfrageformular', c_gov='Behörden und öffentlicher Sektor', c_gov_l='Formular für Behörden', c_docs='Unterlagen und Fragebögen',
  c_subj='bitte „Due diligence“ in den Betreff schreiben', c_lang='Unsere Arbeitssprache ist Englisch.', c_legal='Impressum und rechtliche Hinweise (Englisch)')

LANGS['de'] = lang('de', 'de-DE', 'de-DE', 'Deutsch (Deutschland)',
 'Sichere Intelligenz. Unter Ihrer Kontrolle.',
 'Wise Data | Private KI und Kryptografie für die Post-Quanten-Ära',
 'Private KI-Umgebungen und kryptografische Grundlagen auf Hardware, die Ihnen gehört. Informationen schützen, KI-Agenten steuern, die Post-Quanten-Migration vorbereiten.',
 'Wise Data · Deutsch', 'Wise Data Pte. Ltd. · Singapur · Übersicht auf Deutsch. Maßgeblich ist die englische Fassung.', 'Inhalt',
 dict(_DE, status_region='Für die EU prüfen wir als Nächstes: die DSGVO einschließlich Übermittlungsgarantien, die Anforderungen, die Kunden nach der NIS-2-Richtlinie an Lieferanten weitergeben, und die Einordnung nach der KI-Verordnung (EU AI Act). Erst die Bewertung, dann lokale Rechtsberatung. Rahmenwerke sind Ziele der Prüfung, keine Konformitätsaussagen.'))

LANGS['de-at'] = lang('de-at', 'de-AT', 'de-AT', 'Deutsch (Österreich)',
 'Sichere Intelligenz. Unter Ihrer Kontrolle.',
 'Wise Data Österreich | Private KI und Post-Quanten-Kryptografie',
 'Private KI und kryptografische Grundlagen auf Ihrer eigenen Hardware – für Bund, Länder, Gemeinden und Unternehmen in Österreich.',
 'Wise Data · Österreich', 'Wise Data Pte. Ltd. · Singapur · Übersicht für Österreich. Maßgeblich ist die englische Fassung.', 'Inhalt',
 dict(_DE,
  h_gov='Für Bund, Länder, Gemeinden und öffentliche Einrichtungen',
  gov_ul=['<b>Austausch zwischen Dienststellen:</b> Dokumente werden auf dem Gerät des Absenders versiegelt, bevor sie übertragen werden.',
          '<b>KI auf geschlossenen Aktenbeständen:</b> Ein lokales Modell auf der Hardware der Dienststelle liest Akten. Nichts geht an einen externen KI-Dienst, sofern die Dienststelle keinen anbindet.',
          '<b>Entwürfe, keine Entscheidungen:</b> Agenten bereiten vor; Entscheidungen und Unterschriften bleiben bei der verantwortlichen Person.',
          '<b>Betrieb im Inland:</b> Alles läuft in den Räumen oder im Rechenzentrum der Dienststelle.'],
  status_region='Für Österreich prüfen wir als Nächstes: die DSGVO einschließlich Übermittlungsgarantien (Aufsicht: Datenschutzbehörde), die Anforderungen, die Kunden nach dem NISG 2026 an Lieferanten weitergeben, die Einordnung nach der KI-Verordnung (EU AI Act) und die Unterlagen, die Vergabeverfahren verlangen. Erst die Bewertung, dann Beratung durch österreichische Juristinnen und Juristen. Rahmenwerke sind Ziele der Prüfung, keine Konformitätsaussagen.',
  c_gov='Bund, Länder, Gemeinden und öffentlicher Sektor', c_gov_l='Formular für den öffentlichen Sektor'))

LANGS['ar'] = lang('ar', 'ar', 'ar', 'العربية',
 'ذكاء آمن. تحت سيطرتك.',
 'Wise Data | ذكاء اصطناعي خاص وبنية تحتية للتشفير لعصر ما بعد الكم',
 'بيئات ذكاء اصطناعي خاصة وأسس تشفير على أجهزة تملكها. احمِ المعلومات، وأدِر وكلاء الذكاء الاصطناعي، واستعد للانتقال إلى عصر ما بعد الكم.',
 'Wise Data · العربية', '<bdi>Wise Data Pte. Ltd.</bdi> · سنغافورة · ملخص بالعربية. النسخة الإنجليزية هي المرجع.', 'المحتويات',
 dict(
  h_about='ماذا نفعل',
  about_p='تقوم Wise Data بإعداد بيئات ذكاء اصطناعي خاصة وأسس تشفير للانتقال إلى عصر ما بعد الكم. نساعد المؤسسات على حماية المعلومات الحساسة، وتشغيل الذكاء الاصطناعي داخل بنية تحتية تتحكم بها، وإعداد أنظمتها الحرجة للجيل القادم من أمن التشفير.',
  about_ul=['<b>حماية المعلومات.</b> تشفير على الجهاز قبل أن تغادره البيانات، وإدارة المفاتيح، ووصول خاضع للرقابة.',
            '<b>إدارة الذكاء الاصطناعي.</b> ذكاء اصطناعي خاص، ووكلاء بصلاحيات محددة، وموافقة بشرية على الإجراءات الحساسة.',
            '<b>الاستعداد في مجال التشفير.</b> حماية هجينة لما بعد الكم حيثما طُبِّقت، ومرونة تشفيرية للانتقال وفق المعايير.'],
  h_infra='بنيتك التحتية',
  infra_p='يعمل البرنامج على أجهزة يختارها العميل ويموّلها ويملكها: Apple Mac mini لأحمال العمل الأولية، أو NVIDIA DGX Spark لنماذج محلية أقدر، أو عدة خوادم GPU. تقدّم Wise Data البرنامج والإعداد، ولا تستضيف بيانات العملاء ولا تؤجّر قدرات حوسبة.',
  h_crypto='التشفير، موصوفًا بصدق',
  crypto_ul=['يُشفَّر المحتوى على الجهاز باستخدام AES-256-GCM؛ وتُنشأ المفاتيح هناك ولا تصل أبدًا إلى Wise Data.',
             'آلية هجينة لإنشاء المفاتيح باستخدام X25519 مع ML-KEM-768 (‏NIST FIPS 203) في مسارات المشاركة المختومة المدعومة.',
             'التوقيعات بخوارزمية Ed25519 وهي كلاسيكية. أما التوقيعات الخاصة بما بعد الكم (ML-DSA) فمخطَّط لها ولم تُنفَّذ بعد.',
             'يرى خادم الترحيل (relay) لدينا البيانات الوصفية للاتصال، لا المحتوى.'],
  crypto_p='نصف النظام بأنه مصمَّم للانتقال إلى عصر ما بعد الكم. ولا نصف أي جزء منه بأنه «محصَّن ضد الحوسبة الكمية».',
  h_gov='للجهات الحكومية والقطاع العام',
  gov_ul=['<b>تبادل الوثائق بين الجهات:</b> تُختم الوثائق على جهاز المرسِل قبل إرسالها.',
          '<b>ذكاء اصطناعي على أرشيفات مغلقة:</b> نموذج محلي على أجهزة الجهة نفسها يقرأ الملفات. لا يُرسَل شيء إلى خدمة ذكاء اصطناعي خارجية ما لم تربط الجهة خدمة بنفسها.',
          '<b>مسودات لا قرارات:</b> يُعدّ الوكلاء المسودات؛ أما القرارات والتوقيعات فتبقى بيد مسؤول مختص.',
          '<b>داخل البلد:</b> يعمل كل شيء في مقار الجهة أو مركز بياناتها.'],
  h_status='حالة التدقيق والاعتماد',
  status_box='لا تحمل Wise Data حاليًا أي شهادة أمنية مستقلة، ولم يكتمل أي تدقيق مستقل. وقد بدأ البرنامج: يجري الإعداد لاختبار اختراق ولشهادة ISO/IEC 27001.',
  status_region='سيجري تقييم متطلبات حماية البيانات وأمن القطاع العام المحلية سوقًا بسوق بالتعاون مع مستشار قانوني محلي. الأطر المذكورة أهداف للتقييم وليست ادعاءً بالامتثال.',
  status_goal='هدفنا أن نقدّم أدلة كافية تدفعكم إلى دعوتنا لإجراء العناية الواجبة (due diligence) التقنية والقانونية الكاملة. التفاصيل في <a href="/trust/">Trust Center</a> (بالإنجليزية).',
  h_contact='اتصل بنا',
  c_biz='الشركات', c_biz_l='نموذج الاستفسار', c_gov='الجهات الحكومية والقطاع العام', c_gov_l='نموذج القطاع العام', c_docs='الوثائق والاستبيانات',
  c_subj='اكتبوا «Due diligence» في عنوان الرسالة', c_lang='لغة العمل لدينا هي الإنجليزية.', c_legal='الإشعار القانوني (بالإنجليزية)'))

LANGS['uk'] = lang('uk', 'uk', 'uk-UA', 'Українська',
 'Безпечний інтелект. Під вашим контролем.',
 'Wise Data | Приватний ШІ та криптографія для постквантової епохи',
 'Приватні середовища ШІ та криптографічні основи на обладнанні, яке належить вам. Захищайте інформацію, керуйте ШІ-агентами та готуйтеся до постквантового переходу.',
 'Wise Data · Українська', 'Wise Data Pte. Ltd. · Сінгапур · Огляд українською. Переважну силу має англійська версія.', 'Зміст',
 dict(
  h_about='Що ми робимо',
  about_p='Wise Data розгортає приватні середовища ШІ та криптографічні основи для переходу до постквантової епохи. Ми допомагаємо організаціям захищати чутливу інформацію, запускати ШІ в інфраструктурі, яку вони контролюють, і готувати критичні системи до наступного покоління криптографічного захисту.',
  about_ul=['<b>Захист інформації.</b> Шифрування на пристрої до того, як дані його залишать, керування ключами та контрольований доступ.',
            '<b>Контроль над ШІ.</b> Приватний ШІ, агенти з визначеними правами та затвердження людиною чутливих дій.',
            '<b>Готовність криптографії.</b> Гібридний постквантовий захист там, де його реалізовано, і криптографічна гнучкість для переходу відповідно до стандартів.'],
  h_infra='Ваша інфраструктура',
  infra_p='Програмне забезпечення працює на обладнанні, яке клієнт обирає, оплачує і яким володіє: Apple Mac mini для початкових навантажень, NVIDIA DGX Spark для потужніших локальних моделей або кілька GPU-серверів. Wise Data надає програмне забезпечення та налаштування, не розміщує дані клієнтів у себе й не здає в оренду обчислювальні потужності.',
  h_crypto='Криптографія без перебільшень',
  crypto_ul=['Вміст шифрується на пристрої за допомогою AES-256-GCM; ключі створюються там само й ніколи не потрапляють до Wise Data.',
             'Гібридне встановлення ключів X25519 разом з ML-KEM-768 (NIST FIPS 203) у підтримуваних сценаріях запечатаного обміну.',
             'Підписи — Ed25519, тобто класичні. Постквантові підписи (ML-DSA) заплановано, але ще не реалізовано.',
             'Наш ретрансляційний сервер (relay) бачить метадані з’єднань, але не вміст.'],
  crypto_p='Ми описуємо систему як спроєктовану для постквантового переходу. Жодну її частину ми не називаємо «стійкою до квантових комп’ютерів».',
  h_gov='Для держави та публічного сектору',
  gov_ul=['<b>Обмін між установами:</b> документи запечатуються на пристрої відправника до надсилання.',
          '<b>ШІ на закритих архівах:</b> локальна модель на обладнанні установи читає справи. Нічого не надсилається до зовнішнього сервісу ШІ, якщо установа сама його не підключить.',
          '<b>Чернетки, а не рішення:</b> агенти готують; рішення та підписи залишаються за відповідальною посадовою особою.',
          '<b>Усередині країни:</b> усе працює в приміщеннях або центрі обробки даних самої установи.'],
  h_status='Стан аудитів',
  status_box='Наразі Wise Data не має жодної незалежної сертифікації безпеки, і жоден незалежний аудит не завершено. Програму розпочато: готуються тест на проникнення та сертифікація за ISO/IEC 27001.',
  status_region='Місцеві вимоги щодо захисту даних і безпеки публічного сектору ми оцінюватимемо для кожного ринку окремо разом із місцевими юристами. Згадані стандарти — це цілі оцінювання, а не заяви про відповідність.',
  status_goal='Наша мета — надати достатньо доказів, щоб ви запросили нас до повної технічної та юридичної перевірки (due diligence). Подробиці — у <a href="/trust/">Trust Center</a> (англійською).',
  h_contact='Контакти',
  c_biz='Бізнес', c_biz_l='форма запиту', c_gov='Держава та публічний сектор', c_gov_l='форма для публічного сектору', c_docs='Документи та опитувальники',
  c_subj='вкажіть «Due diligence» у темі листа', c_lang='Наша робоча мова — англійська.', c_legal='Правова інформація (англійською)'))

RTL = {'ar'}

# Order of the language switcher and footer after English; the two German variants stay side by side
ORDER = ['de', 'de-at', 'id', 'zh', 'ja', 'ko', 'fr', 'es', 'pt-br', 'uk', 'ar']
