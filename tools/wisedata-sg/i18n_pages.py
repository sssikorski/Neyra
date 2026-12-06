"""German (Austria and the EU) and Indonesian overview pages for wisedata.sg, rendered by build_i18n.py.
Each is a faithful summary of the English home page and Trust Center: same claims, same limits, no new ones.
The English pages remain the reference; each page says so."""

LANGS = {
 'de': {
  'html_lang': 'de',
  'hreflang': 'de',
  'title': 'Sichere Intelligenz. Unter Ihrer Kontrolle.',
  'seo_title': 'Wise Data | Private KI und kryptografische Infrastruktur für die Post-Quanten-Ära',
  'desc': 'Private KI-Umgebungen und kryptografische Grundlagen auf Hardware, die Ihnen gehört. Informationen schützen, KI-Agenten steuern, die Post-Quanten-Migration vorbereiten.',
  'eyebrow': 'Wise Data · Deutsch',
  'meta': 'Wise Data Pte. Ltd. · Singapur · Übersicht auf Deutsch. Maßgeblich ist die englische Fassung.',
  'contents': 'Inhalt',
  'sections': [
   ('ansatz', 'Worum es geht', """
<p>Wise Data richtet private KI-Umgebungen und kryptografische Grundlagen für den Übergang in die Post-Quanten-Ära ein.
Wir helfen Organisationen, sensible Informationen zu schützen, KI innerhalb ihrer eigenen Infrastruktur zu betreiben und
kritische Systeme auf die nächste Generation kryptografischer Sicherheit vorzubereiten.</p>
<ul>
<li><b>Informationen schützen.</b> Verschlüsselung auf dem Gerät, bevor Daten es verlassen, Schlüsselverwaltung und kontrollierter Zugriff.</li>
<li><b>KI steuern.</b> Private KI, Agenten mit festgelegten Berechtigungen und menschliche Freigabe für sensible Aktionen.</li>
<li><b>Kryptografie vorbereiten.</b> Hybrider Post-Quanten-Schutz, wo implementiert, und kryptografische Agilität für die Migration nach Standards.</li>
</ul>"""),
   ('betrieb', 'Ihre Infrastruktur', """
<p>Die Software läuft auf Hardware, die der Kunde auswählt, finanziert und besitzt: ein Apple Mac mini für den Einstieg,
eine NVIDIA DGX Spark für leistungsfähigere lokale Modelle oder mehrere GPU-Server. Wise Data liefert Software und
Einrichtung, hostet keine Kundendaten und vermietet keine Rechenleistung.</p>"""),
   ('krypto', 'Kryptografie, ehrlich beschrieben', """
<ul>
<li>Inhalte werden mit AES-256-GCM auf dem Gerät verschlüsselt; die Schlüssel entstehen dort und erreichen Wise Data nie.</li>
<li>Hybride Schlüsselvereinbarung X25519 mit ML-KEM-768 (NIST FIPS 203) in unterstützten Freigabe-Abläufen.</li>
<li>Signaturen sind Ed25519 und damit klassisch. Post-Quanten-Signaturen (ML-DSA) sind geplant, nicht umgesetzt.</li>
<li>Unser Relay sieht Verbindungsmetadaten, keine Inhalte.</li>
</ul>
<p>Wir beschreiben das System als für den Post-Quanten-Übergang ausgelegt. Kein Teil davon wird als „quantensicher“ bezeichnet.</p>"""),
   ('verwaltung', 'Für Verwaltung und öffentlichen Sektor', """
<ul>
<li><b>Behördenübergreifender Austausch:</b> Dokumente werden auf dem Gerät des Absenders versiegelt, bevor sie übertragen werden.</li>
<li><b>KI auf geschlossenen Archiven:</b> Ein lokales Modell auf der Hardware der Institution liest Akten. Nichts geht an einen externen KI-Dienst, sofern die Institution keinen anbindet.</li>
<li><b>Entwürfe, keine Entscheidungen:</b> Agenten bereiten vor; Entscheidungen und Unterschriften bleiben bei einer verantwortlichen Person.</li>
<li><b>Betrieb im Inland:</b> Alles läuft in den Räumen oder im Rechenzentrum der Institution.</li>
</ul>"""),
   ('stand', 'Stand der Prüfungen', """
<div class="box"><p>Wise Data hat derzeit keine unabhängige Sicherheitszertifizierung, und kein unabhängiges Audit ist abgeschlossen.
Das Programm hat begonnen: Ein Penetrationstest wird vorbereitet, ebenso ISO/IEC 27001.</p></div>
<p>Für die EU und Österreich prüfen wir als Nächstes: DSGVO einschließlich Übermittlungsgarantien, die Anforderungen,
die Kunden nach dem NISG 2026 an Lieferanten weitergeben, und die Einordnung nach dem EU AI Act. Erst die Bewertung,
dann lokale Rechtsberatung. Rahmenwerke sind Ziele der Prüfung, keine Konformitätsaussagen.</p>
<p>Unser Ziel ist, Ihnen genug Belege zu geben, um uns zu einer vollständigen technischen und rechtlichen Due Diligence einzuladen.
Details im <a href="/trust/">Trust Center</a> (Englisch).</p>"""),
   ('kontakt', 'Kontakt', """
<p>Unternehmen: <a href="/#h-contact">Anfrageformular</a> · Behörden und öffentlicher Sektor: <a href="/#gov">Formular für Behörden</a>
· Unterlagen und Fragebögen: <a href="mailto:procurement@wisedata.sg">procurement@wisedata.sg</a>.
Unsere Arbeitssprache ist Englisch.</p>
<p>Wise Data Pte. Ltd., UEN 202317584K, 883 North Bridge Road, #17-05, Southbank, Singapur 198785.
<a href="/legal/">Impressum und rechtliche Hinweise</a> (Englisch).</p>"""),
  ],
 },
 'id': {
  'html_lang': 'id',
  'hreflang': 'id',
  'title': 'Kecerdasan yang aman. Di bawah kendali Anda.',
  'seo_title': 'Wise Data | AI privat dan infrastruktur kriptografi untuk era pasca-kuantum',
  'desc': 'Lingkungan AI privat dan fondasi kriptografi di perangkat keras milik Anda sendiri. Lindungi informasi, atur agen AI, dan siapkan migrasi pasca-kuantum.',
  'eyebrow': 'Wise Data · Bahasa Indonesia',
  'meta': 'Wise Data Pte. Ltd. · Singapura · Ringkasan dalam Bahasa Indonesia. Versi bahasa Inggris yang berlaku.',
  'contents': 'Isi',
  'sections': [
   ('pendekatan', 'Apa yang kami lakukan', """
<p>Wise Data menyiapkan lingkungan AI privat dan fondasi kriptografi untuk transisi ke era pasca-kuantum. Kami membantu
organisasi melindungi informasi sensitif, menjalankan AI di dalam infrastruktur yang mereka kendalikan, dan menyiapkan
sistem penting untuk generasi berikutnya keamanan kriptografi.</p>
<ul>
<li><b>Lindungi informasi.</b> Enkripsi di perangkat sebelum data meninggalkannya, pengelolaan kunci, dan akses yang terkendali.</li>
<li><b>Atur AI.</b> AI privat, agen dengan izin yang ditetapkan, dan persetujuan manusia untuk tindakan sensitif.</li>
<li><b>Siapkan kriptografi.</b> Perlindungan pasca-kuantum hibrida di bagian yang sudah diterapkan, dan kelincahan kriptografi untuk migrasi berbasis standar.</li>
</ul>"""),
   ('infrastruktur', 'Infrastruktur Anda', """
<p>Perangkat lunak berjalan di perangkat keras yang dipilih, didanai, dan dimiliki pelanggan: Apple Mac mini untuk tahap awal,
NVIDIA DGX Spark untuk model lokal yang lebih besar, atau beberapa server GPU. Wise Data menyediakan perangkat lunak dan
pemasangan, tidak menyimpan data pelanggan, dan tidak menyewakan daya komputasi.</p>"""),
   ('kriptografi', 'Kriptografi, dijelaskan apa adanya', """
<ul>
<li>Konten dienkripsi dengan AES-256-GCM di perangkat; kunci dibuat di sana dan tidak pernah sampai ke Wise Data.</li>
<li>Pertukaran kunci hibrida X25519 dengan ML-KEM-768 (NIST FIPS 203) pada alur berbagi yang didukung.</li>
<li>Tanda tangan digital menggunakan Ed25519, yang bersifat klasik. Tanda tangan pasca-kuantum (ML-DSA) direncanakan, belum diterapkan.</li>
<li>Relay kami melihat metadata koneksi, bukan isi.</li>
</ul>
<p>Kami menyebut sistem ini dirancang untuk transisi pasca-kuantum. Tidak ada bagiannya yang kami sebut „tahan kuantum“.</p>"""),
   ('pemerintah', 'Untuk pemerintah dan sektor publik', """
<ul>
<li><b>Pertukaran antarinstansi:</b> dokumen disegel di perangkat pengirim sebelum dikirim.</li>
<li><b>AI pada arsip tertutup:</b> model lokal di perangkat keras instansi membaca berkas. Tidak ada yang dikirim ke layanan AI luar kecuali instansi menghubungkannya.</li>
<li><b>Draf, bukan keputusan:</b> agen menyiapkan; keputusan dan tanda tangan tetap pada pejabat yang bertanggung jawab.</li>
<li><b>Di dalam negeri:</b> semuanya berjalan di gedung atau pusat data milik instansi sendiri.</li>
</ul>"""),
   ('status', 'Status audit', """
<div class="box"><p>Saat ini Wise Data belum memiliki sertifikasi keamanan independen, dan belum ada audit independen yang selesai.
Programnya sudah dimulai: uji penetrasi sedang disiapkan, begitu pula persiapan ISO/IEC 27001.</p></div>
<p>Untuk Indonesia, kami akan menilai: UU Pelindungan Data Pribadi (UU PDP), pendaftaran Penyelenggara Sistem Elektronik (PSE)
bila berlaku, dan persyaratan SPBE untuk sistem pemerintahan berbasis elektronik. Penilaian dahulu, lalu nasihat hukum
setempat. Kerangka yang disebut adalah sasaran penilaian, bukan klaim kepatuhan.</p>
<p>Tujuan kami adalah memberi cukup bukti agar Anda mengundang kami ke uji tuntas teknis dan hukum secara penuh.
Rincian ada di <a href="/trust/">Trust Center</a> (bahasa Inggris).</p>"""),
   ('kontak', 'Kontak', """
<p>Perusahaan: <a href="/#h-contact">formulir permintaan</a> · Pemerintah dan sektor publik: <a href="/#gov">formulir pemerintah</a>
· Dokumen dan kuesioner: <a href="mailto:procurement@wisedata.sg">procurement@wisedata.sg</a>.
Bahasa kerja kami adalah bahasa Inggris.</p>
<p>Wise Data Pte. Ltd., UEN 202317584K, 883 North Bridge Road, #17-05, Southbank, Singapura 198785.
<a href="/legal/">Informasi hukum</a> (bahasa Inggris).</p>"""),
  ],
 },
}
