# OSINT Spokesperson & Key Person Profiling — Notes & Next Steps

> **Tujuan:** Membangun AI Agent OSINT & People Profiling yang fokus pada riset profil, latar belakang, identitas, pendidikan, riwayat karier, afiliasi bisnis/organisasi, serta rekam jejak publik seorang **spokesperson / key person** secara etis, *passive-first* (hanya data publik), dan selalu mencantumkan sumber terverifikasi.

---

## 1. Ringkasan Riset Tool, Agent Skill & MCP (GitHub + Threads)

Semua skill dan engine utama di bawah ini **gratis (open source)** dan bisa dijalankan mulai dari biaya **$0** (API eksternal seperti Exa/Apify bersifat opsional).

### A. Stack Utama yang Dipilih (4 Pilar)

| Pilar / Peran | Repositori | Perkiraan Star | Fungsi Utama untuk Study Case |
| :--- | :--- | :--- | :--- |
| **1. Mesin OSINT & MCP Utama** | [OpenOSINT/OpenOSINT](https://github.com/OpenOSINT/OpenOSINT) | ~2.100+ ⭐ | 21 *public-source tools*, **Entity Correlation Graph (auto-pivot)** username → email → domain, MCP server, Claude Code plugin, *passive by default*, **no API keys to start**, export Markdown/PDF. |
| **2. Dossier Individu & Gaya Komunikasi** | [smixs/osint-skill](https://github.com/smixs/osint-skill) | ~179 ⭐ | Metodologi *dossier* individu bertahap (Phase 0–6), **Career Map**, **Psychoprofile / analisis gaya komunikasi**, *Confidence Grading* (A–D), dan *budget guard*. |
| **3. Anti Salah-Orang & Due Diligence** | [UseOSINT/Skills](https://github.com/UseOSINT/Skills) | ~79 ⭐ | Protokol **anti nama kembar** (`find-anyone` dengan *multi-selector corroboration*), bedah perusahaan/afiliasi (`x-ray-a-company`), dan standar *passive-first* siap kutip. |
| **4. Dorking & Sumber Publik Indonesia** | [elementalsouls/Claude-OSINT](https://github.com/elementalsouls/Claude-OSINT) + Playbook ID | ~3.200+ ⭐ | Mengambil pola **People & Document Dorking** (tanpa modul *bug bounty/offensive*), ditambah playbook sumber publik Indonesia (**PDDikti**, repositori `.ac.id`, **IDX Annual Report**, **SINTA/Scholar**, **Putusan MA**). |

### B. Referensi Tambahan & Alternatif
* **Exa MCP** (`https://mcp.exa.ai/mcp`) — *People search* (`category:people`, 400M+ profil profesional) untuk mencari bio, pendidikan, karier, dan wawancara secara akurat.
* **Apify MCP** (`https://mcp.apify.com`) — Opsional (ada *free tier* ~$5/bulan) untuk ekstraksi LinkedIn & media sosial lebih dalam.
* **Tavily / Firecrawl** — Pencarian web mendalam & ekstraksi artikel/biografi ke Markdown (tersedia juga di Antigravity Marketplace).
* **[Doble-2/osint-d2](https://github.com/Doble-2/osint-d2)** (~274 ⭐) — Alternatif CLI agent mandiri dengan filter anti-nama-kembar + profiling 6 dimensi + output PDF & Obsidian Canvas.
* **[soxoj/maigret](https://github.com/soxoj/maigret)** (~41.000+ ⭐) — *Dossier builder* username lintas 3.000–6.000+ situs (engine non-LLM).
* **[aditzeb/osint-toolkit](https://github.com/aditzeb/osint-toolkit)** — Referensi suite Windows lokal Indonesia (sumber inspirasi pola dork PDDikti & MA).

---

## 2. Playbook Dorking & Sumber Publik Indonesia (Referensi Cepat)

Gunakan pola pencarian pasif berikut saat memverifikasi tokoh/spokesperson:

* **CV / Bio Resmi & Laporan Tahunan (PDF):**
  `"Nama Lengkap" ("profil" OR "biografi" OR "direksi" OR "komisaris") filetype:pdf`
* **LinkedIn & Afiliasi Organisasi:**
  `site:linkedin.com/in/ "Nama Lengkap" "Nama Perusahaan/Bidang"`
* **Pendidikan Tinggi Indonesia (PDDikti):**
  `site:pddikti.kemdiktisaintek.go.id "Nama Lengkap"` atau `site:pddikti.kemdikbud.go.id "Nama Lengkap"`
* **Repositori Kampus (Skripsi / Tesis / Disertasi / Alumni):**
  `"Nama Lengkap" site:ac.id ("skripsi" OR "tesis" OR "disertasi" OR "alumni")`
* **Laporan Tahunan Emiten BEI/IDX (Eksekutif Tbk):**
  `site:idx.co.id "Nama Lengkap" filetype:pdf`
* **Publikasi Akademik / Peneliti:**
  `site:sinta.kemdikbud.go.id "Nama Lengkap"` atau pencarian Google Scholar.
* **Due Diligence Publik (Putusan MA):**
  `site:putusan3.mahkamahagung.go.id "Nama Lengkap" "Nama Perusahaan"`

---

## 3. Rencana Langkah Selanjutnya (Roadmap)

1. **Tahap 1 — Pilih Environment:** Tentukan apakah dipasang di **Claude Code**, **Antigravity** (disarankan jadikan folder `D:\Personal\Project\osint-profile` sebagai workspace), atau keduanya; mulai dari mode **$0** dulu atau sekalian pasang **Exa MCP**.
2. **Tahap 2 — Instalasi OpenOSINT:** Cek prasyarat (Python 3.10+, Node.js), pasang `OpenOSINT/OpenOSINT` sebagai MCP server / Claude Code plugin, dan uji mode *passive-first*.
3. **Tahap 3 — Buat Skill Gabungan `spokesperson-profiler`:** Gabungkan protokol anti salah-orang (`UseOSINT`), *Career Map* + gaya komunikasi + *Confidence Grading* (`smixs`), pola dorking (`Claude-OSINT`), dan playbook publik Indonesia (PDDikti, `.ac.id`, IDX, MA).
4. **Tahap 4 — Test Run:** Uji coba pada 1 nama tokoh/spokesperson nyata, evaluasi akurasi dan sumbernya, lalu tentukan apakah perlu tambah Exa MCP / Apify.

---

## 4. Master Prompt Siap Copy-Paste (Untuk Sesi Baru di Antigravity / Claude Code)

Salin seluruh isi blok di bawah ini dan tempel di sesi baru:

```markdown
# Konteks & Tujuan
Saya ingin membangun, menginstal, dan menguji setup **AI Agent OSINT & People Profiling** yang fokus pada *study case* mencari profil, latar belakang, identitas, pendidikan, riwayat karier, afiliasi bisnis/organisasi, serta rekam jejak publik dari seorang **spokesperson / key person** (etis, berbasis data publik / *passive-first*, dan wajib mencantumkan sumber).

Catatan lengkap diskusi sebelumnya tersimpan di `D:\Personal\Project\osint-profile\OSINT-Spokesperson-Plan.md` (silakan baca jika perlu referensi tambahan).

# Stack Utama yang Dipilih (Gratis / Open Source, Bisa Mulai Tanpa API Key)
1. **OpenOSINT (`https://github.com/OpenOSINT/OpenOSINT`) — Mesin OSINT & MCP Utama**
   - ~2.100+ stars, *passive by default*, **no API keys to start**.
   - Menyediakan **21 public-source tools** (username/email/domain/phone/breach/dorks), **Entity Correlation Graph dengan auto-pivot**, MCP server, CLI/REPL, Claude Code plugin, serta export laporan Markdown/PDF.
2. **smixs/osint-skill (`https://github.com/smixs/osint-skill`) — Metodologi Dossier Individu**
   - Fokus pada struktur *dossier* tokoh: *Career Map*, *Psychoprofile* / analisis gaya komunikasi publik, dan *Confidence Grading* (A/B/C/D).
3. **UseOSINT/Skills (`https://github.com/UseOSINT/Skills`) — Verifikasi Identitas & Due Diligence**
   - Fokus pada protokol anti salah-orang / nama kembar (`find-anyone`) dan cek afiliasi korporasi (`x-ray-a-company`).
4. **Adaptasi Pola Dorking dari `elementalsouls/Claude-OSINT` (`https://github.com/elementalsouls/Claude-OSINT`) + Playbook Publik Indonesia**
   - Ambil hanya pola *People, Organization, & Document Dorking* (jangan pasang modul *offensive/bug bounty* yang tidak relevan).
   - Playbook Indonesia (aktif otomatis untuk target berbasis Indonesia): **PDDikti** (`pddikti.kemdiktisaintek.go.id` / `pddikti.kemdikbud.go.id`), repositori kampus (`site:ac.id` untuk skripsi/tesis/disertasi/alumni), **IDX Annual Report** (`site:idx.co.id filetype:pdf`), **SINTA / Google Scholar**, dan **Direktori Putusan MA** (`putusan3.mahkamahagung.go.id`).
5. **Pengayaan Opsional:**
   - **Exa MCP (`https://mcp.exa.ai/mcp`)** → untuk *people search* (`category:people`) guna mencari bio, pendidikan, karier, dan wawancara publik.
   - **Apify MCP (`https://mcp.apify.com`)** → opsional (*free tier* ~$5/bulan) untuk ekstraksi LinkedIn / medsos lebih dalam.

# Plan Eksekusi Bertahap (Kerjakan Urut & Konfirmasi per Tahap)

## Tahap 1 — Klarifikasi Target Environment
Tanyakan singkat kepada saya sebelum mulai:
- Apakah kita akan memasang setup ini di **Claude Code**, **Antigravity**, atau **keduanya**?
- Apakah kita mulai dari mode **$0 tanpa API key** (`OpenOSINT` + web search bawaan) dulu, atau sekalian menambahkan **Exa MCP**?

## Tahap 2 — Instalasi OpenOSINT (MCP / Plugin / CLI)
- Cek prasyarat lingkungan (Python 3.10+, Node.js, dll.).
- Instal dan konfigurasikan **OpenOSINT** (`https://github.com/OpenOSINT/OpenOSINT`) sesuai environment pilihan di Tahap 1 (Claude Code plugin `/plugin marketplace add OpenOSINT/OpenOSINT` dan/atau koneksi MCP server-nya).
- Verifikasi bahwa tool OpenOSINT berjalan normal dalam mode *passive-first*.

## Tahap 3 — Pasang & Gabungkan Skill `spokesperson-profiler`
- Pasang referensi skill dari `UseOSINT/Skills` dan `smixs/osint-skill` (atau gabungkan inti terbaiknya) menjadi 1 skill rapi bernama `spokesperson-profiler` (`SKILL.md`) yang memanfaatkan **OpenOSINT** sebagai engine utama.
- Pastikan skill `spokesperson-profiler` memuat:
  - Protokol disambiguasi agar tidak tertukar orang (*name-collision check*).
  - Pengecekan afiliasi organisasi/perusahaan (`x-ray-a-company`).
  - Adaptasi pola *People & Document Dorking* dari `Claude-OSINT` (bio PDF, LinkedIn, wawancara, laporan tahunan).
  - Playbook sumber publik Indonesia (PDDikti, `site:ac.id`, IDX `filetype:pdf`, SINTA/Scholar, Putusan MA).
  - *Career Map*, analisis gaya komunikasi/posisi publik, dan *Confidence Grading* (A/B/C/D) pada setiap fakta.
  - Aturan ketat: hanya sumber publik (*passive-first*), dilarang mengarang fakta, wajib sertakan URL/sumber untuk setiap klaim, dan tandai data yang belum terverifikasi.

## Tahap 4 — Uji Coba Langsung (Test Run)
- Minta saya memasukkan **1 nama tokoh / spokesperson** (+ kata kunci perusahaan/bidang jika namanya umum, atau handle/email publik jika ada).
- Jalankan riset menggunakan **OpenOSINT + skill `spokesperson-profiler`** dan simpan hasilnya sebagai file *dossier* Markdown di folder project dengan struktur:
  1. **Ringkasan Eksekutif & Identitas Terverifikasi** (termasuk verifikasi anti salah-orang)
  2. **Latar Belakang Pendidikan** (institusi, jurusan, tahun — lengkap dengan grade A–D & sumber, termasuk PDDikti/ac.id bila Indonesia)
  3. **Peta Karier & Afiliasi Organisasi/Perusahaan**
  4. **Jejak Digital & Keterkaitan Entitas** (hasil auto-pivot OpenOSINT: akun resmi, domain, publikasi)
  5. **Gaya Komunikasi, Wawancara & Posisi Publik**
  6. **Catatan Risiko PR / Due Diligence** (jika ada isu/kontroversi publik)
  7. **Daftar Sumber & Tingkat Kredibilitas**
- Setelah test selesai, evaluasi hasilnya bersama (apakah perlu tambah Exa MCP / Apify LinkedIn atau penyesuaian format laporan).

Mulai sekarang dari **Tahap 1**.
```
