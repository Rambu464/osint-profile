# Panduan Identitas Digital, Kontak Publik/Profesional & Mode IP/Domain (`infra`)

Referensi ini mengadaptasi prosedur **passive-first** dari **UseOSINT/Skills** (`hunt-a-handle`, `what-an-email-reveals`, metadata nomor publik, dan `recon-a-domain-passively`) agar berjalan pada biaya **\$0 tanpa API key** dan **patuh privasi (anti-doxxing)**.

---

## 1. Pemetaan Identitas Digital & Handle (`hunt-a-handle` — Mode Pasif)

Tujuan: memetakan dan memverifikasi konsistensi akun/handle publik resmi lintas platform (**LinkedIn, X, Instagram, Threads, YouTube, GitHub, situs personal**) tanpa menjalankan enumerasi aktif yang bising (*no Sherlock/active scraping*).

### Langkah Kerja Pasif
1. **Ekstrak Handle Jangkar:** Ambil handle resmi dari situs web target, bio kanal utama, siaran pers, atau input user.
2. **Pencarian Lintas Platform Pasif:**
   - Gunakan OpenOSINT `generate_dorks` pada nama dan handle target.
   - Jalankan OpenOSINT `search_github` untuk mengecek handle developer & repositori publik (termasuk korelasi email commit publik jika ada).
   - Jalankan `search_web` selektif untuk platform prioritas:
     - `site:linkedin.com/in/`
     - `site:x.com OR site:twitter.com`
     - `site:instagram.com` dan `site:threads.net`
     - `site:youtube.com`
     - Situs personal / halaman profil resmi perusahaan.
3. **Verifikasi Konsistensi (Anti Handle-Collision):**
   Handle yang sama di dua platform **belum tentu milik orang yang sama** (terutama handle pendek/umum). Beri Grade `[A]` hanya jika ada **bukti pengikat lintas-platform**:
   - Tautan timbal balik (*bidirectional link* — mis. situs resmi menautkan IG/X/YouTube dan sebaliknya).
   - Domain resmi atau email kerja/commit yang sama (`admin@domain.com` di GitHub cocok dengan domain resmi).
   - Kesamaan bio, jabatan, afiliasi perusahaan, dan linimasa aktivitas.
   - Jika handle cocok tapi belum ada bukti silang → beri Grade `[C]` (*indikatif/perlu verifikasi*) atau pisahkan sebagai *Excluded Collision*.

---

## 2. Kontak Publik/Profesional & Analisis Email (`what-an-email-reveals` — Mode Pasif)

Tujuan: menemukan kontak profesional/resmi yang memang dipublikasikan untuk keperluan media/bisnis, serta memverifikasi email secara pasif apabila diberikan sebagai input awal (*reverse check*).

### A. Mencari Kontak Resmi yang Dipublikasikan
Cari hanya pada kanal yang secara sadar dipublikasikan untuk publik:
- Halaman **Contact / Press / Media / About** di situs resmi target atau perusahaannya.
- **Siaran pers (*press release*)** resmi yang mencantumkan narahubung humas / *Corporate Communications* / *Corporate Secretary*.
- Bio resmi YouTube/Instagram/LinkedIn yang mencantumkan email *business inquiry*, manajemen talenta, atau agensi.
- Laporan tahunan / direktori asosiasi / brosur konferensi resmi.

> **Batasan Anti-Doxxing:** DILARANG mencantumkan email personal non-publik, nomor HP pribadi, alamat rumah, atau data hasil *data breach* ilegal. Jika kontak resmi tidak ditemukan secara publik, tulis eksplisit: *"Kontak profesional tidak dipublikasikan secara terbuka pada sumber yang diperiksa."*

### B. Analisis Pasif Email (`what-an-email-reveals`) & Reverse Check
Apabila user memasukkan alamat email sebagai input awal (atau ditemukan email bisnis/PR publik):
1. **Klasifikasi Struktur Alamat:**
   - **Corporate/Custom Domain** (`nama@perusahaan.co.id`, `pr@brand.com`): menunjukkan afiliasi organisasi langsung; periksa juga pola penamaan (`first.last@`, role-based `media@`/`corsec@`/`admin@`).
   - **Freemail** (`@gmail.com`, `@yahoo.com`, `@outlook.com`): tidak membuktikan afiliasi korporasi; pisahkan bagian *local-part* (sebelum `@`) sebagai kandidat handle untuk diuji secara pasif (`hunt-a-handle`).
2. **Analisis Domain Email via OpenOSINT (Pasif):**
   - `search_rdap` & `search_whois` pada domain email → pemilik/registrar, usia domain, negara.
   - `search_dns` pada domain email → **MX records** (penyedia email: Google Workspace, Microsoft 365, Zoho, Proton, dll.), **SPF** (layanan pihak ketiga terintegrasi seperti Freshdesk, Zendesk, Mailchimp), dan **DMARC** (postur anti-spoofing).
3. **Korelasi Publik Pasif:**
   - Cek `search_github` pada alamat email (untuk melihat apakah muncul di publik commit history).
   - Cek `search_web` dengan `"email@domain.com"` (exact match) untuk melihat apakah email itu muncul di siaran pers resmi, PDF laporan tahunan, situs kampus, atau direktori bisnis.
   - **Jangan** jalankan `search_email` (holehe — aktif/noisy) dan **jangan** gunakan data kebocoran ilegal.

---

## 3. Verifikasi Metadata Nomor Telepon Publik/Resmi (Pasif)

Hanya digunakan untuk **nomor kantor/humas/agensi yang dipublikasikan secara terbuka** atau **nomor yang diberikan user sebagai input *reverse check***:

1. **Parsing Metadata Struktural (100% Offline/Pasif — Tanpa Menghubungi Nomor):**
   - **Kode Negara (E.164):** mis. `+62` (Indonesia), `+65` (Singapura), `+1` (AS/Kanada), dll.
   - **Tipe Saluran & Kode Wilayah/Prefix (contoh Indonesia `+62`):**
     - **Fixed-line / Telepon Kantor (PSTN):** kode area geografis (mis. `021` Jakarta/Jabodetabek, `022` Bandung, `031` Surabaya, `0411` Makassar, `024` Semarang, `061` Medan) atau nomor layanan korporasi (`1500xxx`, `0800-1-xxx` bebas pulsa).
     - **Seluler / Mobile:** prefix operator seluler Indonesia (mis. `0811`/`0812`/`0813`/`0821`/`0822`/`0852`/`0853` Telkomsel; `0814`/`0815`/`0816`/`0855`/`0856`/`0857`/`0858` Indosat Ooredoo Hutchison; `0817`/`0818`/`0819`/`0859`/`0877`/`0878` XL Axiata; `0895`/`0896`/`0897`/`0898`/`0899` Tri/IOH; `0881`–`0889` Smartfren; `0831`/`0838` Axis).
     - *Catatan:* Sejak regulasi/konsolidasi operator dan penggunaan WhatsApp Business, prefix operator menunjukkan **alokasi blok awal** (bukan lokasi realtime pengguna).
2. **Pencarian Konteks Publik Pasif (`search_web`):**
   - Cari format standar nomor tersebut dalam tanda kutip (`"021-..."` atau `"+62 21 ..."` atau `"08..."` hanya bila itu input user) untuk memeriksa apakah nomor tercantum pada **situs resmi perusahaan, siaran pers, kontak humas, atau direktori bisnis resmi**.
3. **Batasan Etis Ketat:**
   - **DILARANG** mencari nomor HP pribadi target dari situs agregator kontak/caller-ID non-resmi atau kebocoran data.
   - Jika input user ternyata nomor seluler yang tidak dipublikasikan di kanal resmi mana pun, laporkan hanya **metadata struktural (negara, tipe nomor, alokasi prefix operator)** dan nyatakan: *"Tidak ditemukan publikasi resmi terkait nomor ini di sumber terbuka."*

---

## 4. Mode IP Address / Domain / Infrastruktur Digital (`infra` — `recon-a-domain-passively`)

Prosedur pasif penuh untuk memetakan kepemilikan, hosting, sertifikat SSL, dan korelasi organisasi dari sebuah **IP Address** atau **Domain**.

### A. Pengumpulan Data Pasif (OpenOSINT + Public Registries)
1. **Jika Input adalah Domain (`example.com`):**
   - **RDAP & WHOIS:** `search_rdap` dan `search_whois` → registrar, tanggal registrasi/kadaluwarsa/pembaruan, nameserver, negara/organisasi (jika tidak diredaksi ICANN).
   - **DNS Enumeration Pasif:** `search_dns` → `A`, `AAAA`, `NS`, `MX`, `TXT` (SPF, verifikasi domain Google/Microsoft/Meta/Atlassian, layanan pihak ketiga), `SOA`, dan `DMARC`. *(DKIM selector probing tetap nonaktif).*
   - **Pivot ke IP:** Ambil alamat IP dari record `A`/`AAAA` (atau MX jika self-hosted) lalu jalankan `search_ip`.
2. **Jika Input adalah IP Address (`x.x.x.x`):**
   - **Geolokasi Kasar, ASN & Hosting:** Jalankan OpenOSINT `search_ip` (via `ipinfo.io` pasif) untuk memperoleh ASN, nama organisasi/ISP/cloud, kota/region/negara kasar, dan hostname PTR (*reverse DNS*).
   - **RDAP / WHOIS Blok IP (Pasif):** Jika perlu verifikasi pemilik blok IP/netblock (APNIC/ARIN/RIPE/IDNIC), lakukan pencarian pasif pada RDAP publik atau `search_web` `"AS<nomor>"` / `"<IP>"`.
   - **Reverse DNS (PTR):** Verifikasi hostname PTR dari hasil `search_ip` atau resolver DNS publik (`Resolve-DnsName -Type PTR <IP>` — query ke DNS resolver, tidak menyentuh host target).
   - **Catatan CDN / Shared Hosting:** Jika IP milik Cloudflare, Fastly, Akamai, AWS CloudFront, atau shared hosting, **wajib nyatakan eksplisit** bahwa geolokasi IP mencerminkan edge/datacenter penyedia CDN/hosting, bukan lokasi fisik kantor target.

### B. Certificate Transparency (`crt.sh`) & Subdomain Pasif
Untuk memetakan domain/subdomain dan riwayat sertifikat SSL/TLS **tanpa menyentuh server target**:
1. **Pencarian Web Pasif `crt.sh`:**
   - Jalankan `search_web` dengan `site:crt.sh "<domain>"` atau `"<domain>" certificate transparency subdomains`.
2. **Query Pasif API Publik `crt.sh` (Opsional via PowerShell/Python jika diperlukan detail lengkap):**
   - `crt.sh` adalah log publik *Certificate Transparency* pihak ketiga (bukan server target). Pengambilan daftar sertifikat JSON dari `https://crt.sh/?q=%25.<domain>&output=json` bersifat 100% pasif terhadap target (memerlukan izin jaringan bila dijalankan dari CLI).
   - Ekstrak: daftar unik `name_value` (subdomain/SANs), penerbit sertifikat (*Issuer*, mis. Let's Encrypt, DigiCert, Sectigo, Google Trust Services), rentang tanggal terbit (*not_before* / *not_after*), serta petunjuk lingkungan (`mail.`, `portal.`, `api.`, `investor.`, `sso.`, dll.).
3. **Dorking Subdomain & Aset Publik Pasif:**
   - `site:*.<domain> -www` (via `search_web`) untuk melihat subdomain yang terindeks mesin pencari.
   - `site:<domain> filetype:pdf` untuk menemukan profil perusahaan, laporan tahunan, atau dokumen resmi penguat korelasi organisasi.

### C. Korelasi Organisasi & Reputasi Publik
1. Cocokkan hasil RDAP/WHOIS, ASN, TXT verification records, MX provider, dan daftar subdomain `crt.sh` dengan badan hukum/organisasi pemilik.
2. Cek kesamaan pasangan **Cloudflare Nameserver** atau pola TXT/MX bila membandingkan dua domain (korelasi infrastruktur pasif).
3. Cek pemberitaan & reputasi publik organisasi/domain melalui `search_gdelt_geo` dan `search_web` (adverse media, insiden publik, atau catatan kepatuhan yang dilaporkan media).
4. **DILARANG:** Active port scan (`nmap`/TCP connect), banner grabbing langsung ke port target, brute-force direktori/subdomain, atau *vulnerability scanning*.
