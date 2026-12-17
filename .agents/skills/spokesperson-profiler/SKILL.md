---
name: spokesperson-profiler
description: >-
  Use this skill when researching, profiling, or conducting ethical passive-first OSINT due diligence
  on (1) a spokesperson, executive, public figure, or key person (identity verification, anti-name-collision
  disambiguation, digital identity mapping, published professional/PR contacts, passive reverse-check on
  email/handle/phone metadata, education history including Indonesia PDDikti/ac.id, career map, corporate
  affiliations, public communication style, and PR risk notes), OR (2) an IP address, domain, or digital
  infrastructure (passive ASN/org ownership, RDAP/WHOIS, DNS/reverse DNS, geolocation/hosting, crt.sh
  certificate transparency, and organizational correlation) with mandatory source citations and A-D grading.
---

# Spokesperson, Digital Identity & Passive Infrastructure OSINT Profiler

Panduan kerja OSINT **etis, *passive-first*, \$0 tanpa API key, dan patuh privasi (anti-doxxing)** menggunakan **OpenOSINT** sebagai engine utama ditambah pencarian web pasif (*dorking* & Playbook Sumber Publik Indonesia).

Skill ini mendukung **2 Mode Operasi**:
- **Mode Individu (`person`)** — Profil *spokesperson / key person*, pemetaan identitas digital lintas platform, kontak publik/profesional (PR/humas/agensi/bisnis), *reverse check* pasif atas input email/username/nomor, pendidikan, karier, gaya komunikasi, & due diligence PR.
- **Mode IP / Domain (`infra`)** — Analisis pasif alamat IP, domain, ASN, hosting/geolokasi kasar, DNS/*reverse DNS*, riwayat sertifikat SSL (`crt.sh`), dan korelasi organisasi.

Referensi metodologi yang digabungkan:
- **OpenOSINT** (`openosint` MCP / CLI — *passive by default*, RDAP/WHOIS/DNS/IP, GitHub, GDELT, dorks, entity graph).
- **UseOSINT/Skills** (`find-anyone`, `x-ray-a-company`, `hunt-a-handle`, `what-an-email-reveals`, `recon-a-domain-passively`).
- **smixs/osint-skill** (alur riset bertahap, *Career Map*, analisis gaya komunikasi publik, *Confidence Grading* A–D).
- **Adaptasi Dorking Pasif `Claude-OSINT` + Playbook Publik Indonesia** (PDDikti, `.ac.id`, IDX, SINTA/Scholar, Putusan MA).

---

## Aturan Ketat (Wajib Dipatuhi Tanpa Pengecualian)

1. **Passive-First Only:** Hanya gunakan sumber publik dan tool pasif. DILARANG mengaktifkan `--allow-active` / `OPENOSINT_ALLOW_ACTIVE=1`, melakukan *active port scanning*, subdomain brute-forcing (`search_domain`), active email/username enumeration (`search_email`/`search_username`), melewati login/paywall/CAPTCHA, atau mengirim trafik invasif ke infrastruktur target.
2. **Patuh Privasi & Anti-Doxxing:** Strictly public dan profesional only. DILARANG mencari, mengekstrak, atau mencantumkan data privat non-publik (nomor HP pribadi, alamat rumah pribadi, NIK/KTP, informasi keluarga non-publik, atau data hasil *breach* ilegal).
3. **Zero Fabrication (Anti-Halusinasi):** Dilarang mengarang nama kampus, jurusan, tahun, jabatan, kontak, ASN, kutipan, atau URL. Jika tidak ditemukan, tulis eksplisit: `Tidak ditemukan di sumber publik yang diperiksa (Belum terverifikasi)`.
4. **Wajib Sitasi, Two-Source Rule & Confidence Grade:** Setiap fakta penting wajib mencantumkan Confidence Grade (`[A]`/`[B]`/`[C]`/`[D]`) dan sumber eksplisit (URL langsung atau nama tool OpenOSINT). Terapkan **Two-Source Rule** untuk klaim kritis (kelulusan, jabatan kunci, keterlibatan kasus/risiko PR): verifikasi minimal di 2 sumber independen sebelum memberi Grade `[A]`, dan pisahkan tegas antara Fakta Terverifikasi, Analisis/Inferensi, dan Kesenjangan Data (*Intelligence Gaps*).
5. **Anti Salah-Orang / Salah-Aset:** Selalu lakukan disambiguasi dengan *secondary selectors* sebelum ekspansi riset, dan pisahkan secara eksplisit nama kembar atau handle serupa milik orang lain (*Excluded Collisions*).
6. **Standar Penulisan Anti-Slop (Wajib & Otomatis):** Sebelum menyusun narasi dossier (terutama Ringkasan Eksekutif, Gaya Komunikasi, dan Catatan Risiko PR), wajib baca dan terapkan [antislop-copywriting](../antislop-copywriting/SKILL.md) beserta core-nya di [antislop.md](../antislop-copywriting/references/antislop.md). Hilangkan pola tulisan AI: tanpa buzzword kosong, tanpa em dash (`—`) berlebih (ganti dengan titik, koma, titik dua, atau tanda kurung), tanpa bold mekanis di setiap kata, tanpa emoji di heading, dan tanpa kalimat pembuka/penutup klise atau *filler*. Gunakan kalimat aktif yang padat, langsung ke fakta, dan natural seperti laporan analis riset manusia, sambil tetap mematuhi *Zero Fabrication*.
7. **Auto-Pivot Domain & IP (Wajib Tanpa Bertanya Balik):** Pada riset individu, otomatis kumpulkan domain terkait yang ditemukan (website pribadi, domain email resmi, atau domain utama perusahaan/organisasinya), lalu langsung jalankan lookup pasif berantai (`DNS -> IP -> ASN/Owner -> Hosting/Geolokasi Kasar -> RDAP/WHOIS -> crt.sh`) dan masukkan hasilnya ke dossier tanpa meminta alamat IP ke pengguna.
8. **Auto-Export PDF & Format Balasan Akhir (Wajib & Otomatis):** Setiap kali selesai menyimpan `dossiers/<slug>-<YYYY-MM-DD>.md`, langsung jalankan skrip PDF exporter tanpa menunggu diminta, pastikan file `.pdf` berhasil terbuat, lalu di balasan akhir cukup berikan ringkasan eksekutif singkat (3-5 baris) disertai tautan ke file `.md` dan `.pdf`.

---

## Referensi Pendukung (Baca Sesuai Mode)

- **Standar Penulisan Anti-Slop (Wajib Dibaca):** [antislop-copywriting](../antislop-copywriting/SKILL.md) dan core [antislop.md](../antislop-copywriting/references/antislop.md)
- **Executive & Stakeholder Briefing (Anthropic):** [account-research](../account-research/SKILL.md) (riset mendalam perusahaan/akun dengan sitasi per baris) dan [call-prep](../call-prep/SKILL.md) (persiapan *executive briefing* / *meeting prep* sebelum wawancara atau negosiasi)
- **Analisis Gaya Komunikasi Berbasis Transkrip (Composio):** [meeting-insights-analyzer](../meeting-insights-analyzer/SKILL.md) (gunakan bila tersedia transkrip wawancara/podcast/keynote `.txt`/`.md`/`.vtt`/`.srt` untuk memetakan pola bicara, nada, dan bukti kutipan bertanda waktu)
- **Disambiguasi, Corporate X-Ray & Skala Grading A–D:** [verification-and-grading.md](./references/verification-and-grading.md)
- **Identitas Digital (`hunt-a-handle`, `what-an-email-reveals`, Metadata Nomor) & Mode IP/Domain (`infra` + `crt.sh`):** [digital-identity-and-infra.md](./references/digital-identity-and-infra.md)
- **Pola Dorking Pasif & Playbook Publik Indonesia:** [dorking-and-id-playbook.md](./references/dorking-and-id-playbook.md) (termasuk PDDikti, `.ac.id`, Garuda, IDX, AHU, LPSE/Inaproc, PSE Kominfo, Putusan MA/SIPP, dan Wayback Machine)
- **Parser 18-Digit NIP ASN/PNS Publik:** [parse_nip_asn.py](./scripts/parse_nip_asn.py) — gunakan bila NIP 18 digit pejabat/ASN/dosen PTN tercantum terbuka di dokumen resmi untuk decode tanggal lahir, usia, TMT CPNS, dan masa kerja secara deterministik (`.\.venv\Scripts\python.exe .\.agents\skills\spokesperson-profiler\scripts\parse_nip_asn.py <nip>`)
- **Template Baku Dossier (Mode Individu 7 Seksi & Mode IP/Domain 5 Seksi):** [dossier-template.md](./references/dossier-template.md)
- **Skrip Ekspor PDF Profesional (Wajib Dijalankan Otomatis di Akhir Riset):** [export_dossier_pdf.py](./scripts/export_dossier_pdf.py) — jalankan otomatis setelah menyimpan Markdown:
  `.\.venv\Scripts\python.exe .\.agents\skills\spokesperson-profiler\scripts\export_dossier_pdf.py dossiers\<slug>-<YYYY-MM-DD>.md`

---

## Penggunaan Engine OpenOSINT (Mode Pasif)

Utamakan **OpenOSINT MCP Server** (`openosint_openosint`) bila aktif di sesi. Jika belum dimuat, gunakan CLI fallback lokal workspace (tetap tanpa `--allow-active`):

```powershell
.\.venv\Scripts\openosint.exe dorks "Target"
.\.venv\Scripts\openosint.exe rdap "example.com"
.\.venv\Scripts\openosint.exe whois "example.com"
.\.venv\Scripts\openosint.exe dns "example.com"
.\.venv\Scripts\openosint.exe ip "8.8.8.8"
.\.venv\Scripts\openosint.exe github "username"
.\.venv\Scripts\openosint.exe gdelt "Target"
```

**Tool MCP Pasif Utama (\$0 Tanpa API Key):**
- `generate_dorks` — pola Google dork pasif untuk nama, email, handle, atau domain.
- `search_rdap`, `search_whois`, `search_dns`, `search_ip` — investigasi pasif domain, IP, ASN, MX/SPF/DMARC, dan geolokasi kasar.
- `search_github` — pemetaan akun developer, repositori publik, dan korelasi email commit publik.
- `search_gdelt_geo` — pemantauan berita global/regional via GDELT.
- `graph_export`, `graph_neighbors`, `graph_review_candidates` — tinjau korelasi entitas OpenOSINT (bila tersedia).

**Tool MCP Tambahan di Workspace (Gunakan Bila Aktif di Sesi):**
- **LinkedIn MCP (`linkedin`):** Gunakan untuk menarik data profil profesional terstruktur (`get_person_profile` — pendidikan, riwayat karier, proyek, dan postingan terbaru) serta halaman perusahaan target secara langsung (membutuhkan sesi login LinkedIn lokal pengguna).
- **Wayback Machine MCP (`wayback-machine`):** Gunakan pada Phase 4 & Alur B untuk mencari arsip CDX, mengambil snapshot historis halaman bio/*Leadership*/domain target, dan membandingkan perubahan profil lama vs. saat ini (tanpa API key).

---

## Routing Mode Otomatis (Phase 0)

Deteksi tipe input dari user sebelum memulai:
- **Input berupa Nama Tokoh / Spokesperson** (atau disertai email/username/nomor untuk dicocokkan ke individu) → Jalankan **Alur Mode Individu (`person`)**.
- **Input berupa IP Address, Domain, atau Subdomain** → Jalankan **Alur Mode IP / Domain (`infra`)**.
- **Input Campuran** (mis. tokoh + domain perusahaan) → Jalankan Mode Individu dan sematkan hasil pasif domain pada bagian Afiliasi/Identitas Digital (atau buat dossier `infra` terpisah bila diminta).

---

## Alur A — Mode Individu (`person`)

### Phase 0 — Penguncian Target, Selector & Reverse Input
1. Catat **Nama Lengkap** dan seluruh **Secondary Selectors** (perusahaan, jabatan, bidang, kota/negara). Jika nama umum tanpa selector, tanyakan minimal 1 selector terlebih dahulu.
2. **Jika input awal berupa email, username/handle, atau nomor telepon:** Jalankan protokol **Reverse Check Pasif** di [digital-identity-and-infra.md](./references/digital-identity-and-infra.md) terlebih dahulu untuk memverifikasi afiliasi domain, jejak handle, atau metadata nomor guna mengonfirmasi identitas target.
3. Aktifkan **Playbook Publik Indonesia** secara otomatis bila target WNI, berkarier di Indonesia, atau berafiliasi dengan entitas Indonesia.

### Phase 1 — Disambiguasi & Broad Recon (`find-anyone`)
1. Jalankan OpenOSINT `generate_dorks` + pencarian web pasif (`"Nama" + <selector>`).
2. Tetapkan **profil jangkar primer** dan catat semua **Excluded Collisions** (nama/akun kembar bukan target).

### Phase 2 — Identitas Digital & Kontak Publik/Profesional (`hunt-a-handle` + `what-an-email-reveals`)
Baca [digital-identity-and-infra.md](./references/digital-identity-and-infra.md).
1. **Pemetaan Akun Lintas Platform:** Cari & verifikasi konsistensi akun resmi (LinkedIn, X, Instagram, Threads, YouTube, GitHub, situs personal) dengan bukti *cross-link* (tautan balik antar-bio, domain resmi, atau commit email).
2. **Kontak Profesional/Resmi yang Dipublikasikan:** Cari email kerja resmi, kontak PR/humas/agensi/manajemen, nomor kantor resmi, atau halaman kontak resmi dari website korporasi, siaran pers, profil LinkedIn, atau direktori publik.
3. **Auto-Pivot Domain & IP (Otomatis Tanpa Bertanya Balik):** Kumpulkan seluruh domain terkait yang ditemukan (website pribadi, domain email resmi, atau domain utama perusahaan/organisasi target). Langsung jalankan rantai lookup pasif: `search_dns` (A/AAAA/MX/NS/TXT/SPF/DMARC) -> ambil IP dari record `A`/`AAAA` dan jalankan `search_ip` (ASN, pemilik jaringan, hosting/provider, geolokasi kasar, PTR) -> `search_rdap` & `search_whois` -> cek sertifikat/subdomain pasif `crt.sh`. Masukkan hasilnya ke Seksi 2 (Identitas Digital) dan Seksi 4 (Afiliasi Korporasi) tanpa meminta alamat IP ke pengguna. Analisis metadata nomor hanya untuk nomor publik/resmi yang dipublikasikan. Jangan mencantumkan data privat non-publik.

### Phase 3 — Latar Belakang Pendidikan
Baca [dorking-and-id-playbook.md](./references/dorking-and-id-playbook.md).
1. Verifikasi riwayat pendidikan dari bio resmi, PDF/Annual Report, profil institusi, dan wawancara.
2. **Playbook ID:** Periksa **PDDikti**, repositori kampus (`site:ac.id` — pisahkan mahasiswa/alumni vs objek penelitian/pembicara), serta **SINTA / Google Scholar**.

### Phase 4 — Peta Karier & Afiliasi Organisasi/Perusahaan (`Career Map` + `x-ray-a-company`)
Baca [verification-and-grading.md](./references/verification-and-grading.md).
1. Susun **Career Map kronologis** (periode, jabatan, entitas *brand* vs badan hukum, status).
2. Lakukan *Corporate X-Ray* pasif pada organisasi/perusahaan utama: cek `site:idx.co.id` (jika emiten), struktur grup/afiliasi, dan infrastruktur domain resmi via OpenOSINT (`search_rdap`, `search_whois`, `search_dns`).
3. **Cek Arsip Historis (*Wayback Machine* — `web.archive.org`):** Bila ditemukan halaman bio resmi, halaman *Leadership/About* perusahaan, atau situs personal yang sudah berubah/dihapus, periksa snapshot historisnya di `web.archive.org` (sesuai panduan di [dorking-and-id-playbook.md](./references/dorking-and-id-playbook.md)) untuk melacak perubahan jabatan, afiliasi lama, atau pernyataan yang pernah dihapus, serta catat tanggal snapshot-nya.

### Phase 5 — Jejak Publik, Wawancara & Gaya Komunikasi
1. Kumpulkan 3–6 sumber kutipan langsung/wawancara/podcast/pidato.
2. Analisis secara objektif berbasis bukti teks: tema kunci, gaya retorika/nada, respons terhadap isu kritis, dan rekomendasi *media briefing/engagement* (tanpa diagnosis psikologis klinis).

### Phase 6 — Catatan Risiko PR / Due Diligence, Penulisan Anti-Slop & Auto-Export PDF
1. Cek *adverse media*, klarifikasi resmi, sanksi regulator, dan (untuk target Indonesia) Direktori Putusan MA (`site:putusan3.mahkamahagung.go.id` dengan anti salah-orang ketat) serta LHKPN publik bila pejabat negara.
2. Tulis seluruh narasi dossier mengikuti standar [antislop-copywriting](../antislop-copywriting/SKILL.md) (padat, aktif, natural, tanpa buzzword/em dash berlebih/bold mekanis/emoji/filler, tetap *Zero Fabrication*).
3. Simpan dossier ke `dossiers/<slug-nama>-<YYYY-MM-DD>.md` mengikuti Template Mode Individu (7 Seksi) di [dossier-template.md](./references/dossier-template.md).
4. **Auto-Export PDF (Wajib):** Langsung jalankan:
   ```powershell
   .\.venv\Scripts\python.exe .\.agents\skills\spokesperson-profiler\scripts\export_dossier_pdf.py dossiers\<slug-nama>-<YYYY-MM-DD>.md
   ```
   Pastikan file `.pdf` berhasil terbuat, lalu balas pengguna dengan ringkasan eksekutif singkat (3-5 baris) ditambah tautan file `.md` dan `.pdf`.

---

## Alur B — Mode IP / Domain / Infrastruktur Digital (`infra`)

Baca prosedur lengkap di [digital-identity-and-infra.md](./references/digital-identity-and-infra.md) bagian *Mode Infrastruktur Digital Pasif*.

1. **Kepemilikan & Registrasi Pasif:**
   - Untuk **Domain:** Jalankan OpenOSINT `search_rdap`, `search_whois`, `search_dns`, lalu pivot IP hasil record `A`/`AAAA` ke `search_ip`.
   - Untuk **IP Address:** Jalankan OpenOSINT `search_ip`, cek RDAP/WHOIS blok IP (ASN & organisasi pemilik), dan lakukan *reverse DNS* (PTR) pasif.
2. **Geolokasi Kasar & Hosting/Provider:** Petakan negara/kota kasar, ASN, nama ISP/cloud/CDN (mis. Cloudflare, AWS, GCP, lokal ID), serta catatan bila IP berada di balik CDN/reverse proxy.
3. **Domain, Subdomain & Sertifikat SSL Terkait (`crt.sh`):**
   - Kueri *Certificate Transparency* (`crt.sh`) secara pasif untuk melihat riwayat penerbitan sertifikat SSL/TLS, SANs, dan subdomain publik historis/aktif.
   - Lengkapi dengan dork pasif (`site:<domain>` via `generate_dorks` & `search_web`) — **tanpa active port scan atau subdomain brute-force**.
4. **Korelasi Organisasi, Arsip Historis & Reputasi Publik:**
   - Hubungkan domain/IP dengan badan hukum/organisasi pemilik, MX/SPF/DMARC (*email posture* pasif), situs resmi, riwayat tampilan domain di **Wayback Machine (`web.archive.org`)** (untuk melihat kepemilikan atau isi situs historis), pemberitaan publik (`search_gdelt_geo` / `search_web`), serta catatan keamanan pasif yang tampak di DNS/CT log.
5. **Simpan Dossier & Auto-Export PDF (Wajib):** Tulis narasi mengikuti standar [antislop-copywriting](../antislop-copywriting/SKILL.md), simpan ke `dossiers/<slug-ip-atau-domain>-<YYYY-MM-DD>.md` mengikuti Template Mode IP / Domain (5 Seksi) di [dossier-template.md](./references/dossier-template.md), lalu langsung jalankan `export_dossier_pdf.py` untuk menghasilkan file `.pdf`. Di balasan akhir, berikan ringkasan eksekutif singkat (3-5 baris) + tautan `.md` dan `.pdf`.

---

## Checklist Verifikasi Sebelum Menyerahkan Dossier

- [ ] Seluruh langkah 100% *passive-first* (tanpa `--allow-active`, tanpa port scan, tanpa brute-force, tanpa data privat/breach ilegal).
- [ ] Narasi dossier sudah mematuhi `antislop-copywriting` (padat, aktif, tanpa buzzword kosong, tanpa em dash berlebih, tanpa bold mekanis, tanpa emoji di heading, tanpa filler, tetap *Zero Fabrication*).
- [ ] Untuk Mode Individu: 7 seksi baku terisi dan auto-pivot domain -> DNS -> IP -> ASN/Hosting -> RDAP/WHOIS -> `crt.sh` sudah dijalankan otomatis tanpa bertanya balik.
- [ ] Untuk Mode IP / Domain: 5 seksi baku terisi (ASN/RDAP/WHOIS, geolokasi/hosting, `crt.sh`, dan korelasi organisasi).
- [ ] Setiap klaim faktual memiliki Confidence Grade (`[A]`–`[D]`) dan sumber/tool eksplisit; data yang tidak ditemukan ditandai jujur sebagai belum terverifikasi.
- [ ] File `.md` tersimpan di `dossiers/` dan file `.pdf` sudah otomatis dibuat serta diverifikasi berhasil oleh `export_dossier_pdf.py`.
- [ ] Balasan akhir ke pengguna ringkas (3-5 baris ringkasan eksekutif) + tautan file `.md` dan `.pdf`.
