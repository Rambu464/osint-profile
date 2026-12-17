# Template Baku Dossier OSINT (Mode Individu & Mode IP/Domain)

Simpan hasil riset sebagai file Markdown di folder `dossiers/`:
- **Target Individu:** `dossiers/<slug-nama>-<YYYY-MM-DD>.md`
- **Target IP / Domain:** `dossiers/<slug-ip-atau-domain>-<YYYY-MM-DD>.md`

---

## Template 1 — Target Individu (Spokesperson / Key Person — 7 Seksi)

```markdown
# OSINT Spokesperson Dossier: <Nama Lengkap Target>

- **Tanggal Penyusunan:** <YYYY-MM-DD>
- **Peran / Afiliasi Utama:** <Jabatan & Nama Entitas Legal>
- **Mode & Lingkup:** Individu (`person`) — Passive-First Public OSINT ($0 / OpenOSINT + Public Web Sources)
- **Playbook Indonesia:** <Aktif / Tidak Aktif>
- **Ringkasan Tingkat Keyakinan Keseluruhan:** <Tinggi / Sedang / Terbatas>

> **Catatan Etika & Privasi:** Dossier ini disusun semata-mata dari sumber terbuka publik (*passive-first*, anti-doxxing). Setiap klaim diberi *Confidence Grade* (`[A]` Terkonfirmasi Primer, `[B]` Sangat Mungkin, `[C]` Indikatif/Perlu Verifikasi, `[D]` Belum Terverifikasi/Konflik) beserta sumbernya. Data privat non-publik (nomor HP pribadi, alamat rumah, NIK/KTP, atau data *breach* ilegal) tidak dikumpulkan.

---

## 1. Identitas Terverifikasi & Disambiguasi

### Ringkasan Eksekutif
<2–4 kalimat padat: siapa target, peran utama saat ini, latar belakang kunci, dan sorotan utama bagi tim komunikasi/due diligence.>

### Identitas Publik Terverifikasi
| Atribut | Temuan | Grade | Sumber |
| :--- | :--- | :---: | :--- |
| Nama Lengkap & Variasi Penulisan | ... | `[A]` | [Sumber](URL) |
| Jabatan & Entitas Utama Saat Ini | ... | `[A]` | [Sumber](URL) |
| Domisili Kerja / Wilayah Operasi | ... | `[A]` | [Sumber](URL) |
| Bidang Keahlian / Fokus Industri | ... | `[B]` | [Sumber](URL) |

### Verifikasi Anti Salah-Orang (*Disambiguation & Name-Collision Check*)
- **Secondary Selectors Pengunci:** <daftar selector pengunci identitas target>
- **Profil Jangkar Primer:** <URL situs resmi/laporan tahunan/portal resmi>
- **Entitas Bernama Sama yang Dieksklusi (*Excluded Collisions*):** <sebutkan jika ada orang/akun lain bernama sama yang dipisahkan, atau nyatakan tidak ditemukan ambiguitas signifikan>

---

## 2. Identitas Digital & Kontak Publik/Profesional

### Akun & Handle Publik Resmi Lintas Platform (`hunt-a-handle` — Pasif)
| Platform / Aset | Handle / Domain / URL | Bukti Verifikasi / Konsistensi | Grade | Sumber / Tool |
| :--- | :--- | :--- | :---: | :--- |
| Website Resmi / Personal | ... | ... | `[A]` | OpenOSINT `rdap`/`dns` |
| LinkedIn | ... | ... | `[A]`/`[B]` | ... |
| X (Twitter) | ... | ... | `[B]` | ... |
| Instagram / Threads | ... | ... | `[A]`/`[B]` | ... |
| YouTube / GitHub | ... | ... | `[A]`/`[B]` | OpenOSINT `search_github` |

### Kontak Profesional / Resmi yang Dipublikasikan (*Strictly Public Only*)
| Jenis Kontak | Nilai / Kanal Resmi | Konteks Publikasi (Situs Resmi / Siaran Pers / Agensi) | Grade | Sumber |
| :--- | :--- | :--- | :---: | :--- |
| Email Kerja / Business Inquiry | ... | ... | `[A]`/`[B]` | ... |
| Kontak PR / Humas / Agensi / Manajemen | ... | ... | `[A]`/`[B]` | ... |
| Telepon Kantor Resmi / Kanal Kontak Web | ... | ... | `[A]`/`[B]` | ... |

### Verifikasi Balik Pasif (*Reverse Check* & Korelasi OpenOSINT)
- **Analisis Domain Email / Situs (`what-an-email-reveals` + OpenOSINT):** <ringkasan RDAP/WHOIS/DNS: registrar, MX/provider email, SPF/DMARC, dan korelasi lintas platform>
- **Metadata Nomor / Handle Input (jika diberikan user):** <kode negara, tipe saluran/prefix operator jika nomor; konsistensi lintas platform jika handle; atau tulis "Tidak ada input kontak/handle khusus dari pengguna">
- **Pivot & Kesenjangan Data:** <ringkasan hasil `generate_dorks`, `search_gdelt_geo`, `search_github`, serta kanal yang tidak dipublikasikan secara terbuka>

---

## 3. Latar Belakang Pendidikan

| Jenjang | Institusi | Program Studi / Bidang | Periode / Tahun Lulus | Grade | Sumber |
| :--- | :--- | :--- | :--- | :---: | :--- |
| S3 / S2 / S1 / SMA | ... | ... | ... | `[A]` | [Sumber](URL) |

**Catatan Verifikasi Sumber Publik Indonesia (jika aktif):**
- **PDDikti:** <Hasil pemeriksaan atau status verifikasi>
- **Repositori Kampus (`site:ac.id`):** <Skripsi/Tesis/Disertasi/Alumni/Dosen vs objek penelitian/pembicara>
- **SINTA / Google Scholar:** <SINTA ID / publikasi ilmiah atau status pemeriksaan>

---

## 4. Peta Karier & Afiliasi Organisasi/Perusahaan

### Career Map (Kronologis — Terbaru ke Terlama)
| Periode | Jabatan / Peran | Entitas / Organisasi (*Brand* & Badan Hukum) | Status | Grade | Sumber |
| :--- | :--- | :--- | :--- | :---: | :--- |
| 20XX–Sekarang | ... | ... | Aktif | `[A]` | [Sumber](URL) |
| 20XX–20XX | ... | ... | Mantan | `[B]` | [Sumber](URL) |

### Bedah Afiliasi Korporasi Utama (`x-ray-a-company` — Pasif)
- **Nama Badan Hukum & Status (Tbk / Non-Tbk):** ... `[A]`
- **Struktur Grup / Induk-Anak / Investasi Publik:** ... `[A]`/`[B]`
- **Afiliasi Organisasi / Asosiasi / Dewan Penasihat:** ... `[A]`/`[B]`
- **Pemeriksaan IDX (`site:idx.co.id`) & Infrastruktur Domain Perusahaan (OpenOSINT):** ... `[A]`/`[B]`

---

## 5. Jejak Publik, Wawancara & Gaya Komunikasi

### Tema & Pesan Kunci yang Konsisten
- <Tema 1 + kutipan/ringkasan pernyataan publik + Grade & Sumber>
- <Tema 2 + kutipan/ringkasan pernyataan publik + Grade & Sumber>

### Gaya Komunikasi & Framing Publik
- **Nada & Gaya Retorika:** <berbasis bukti wawancara/pidato/konten publik>
- **Respons terhadap Isu / Pertanyaan Kritis:** <observasi berbasis bukti>
- **Implikasi Praktis untuk Engagement / Media Briefing:** <rekomendasi objektif>

### Daftar Wawancara / Penampilan Publik Utama
1. **<Judul / Acara / Media>** (<Tanggal/Tahun>) — <Ringkasan pernyataan kunci> `[A]`/`[B]` — [Sumber](URL)

---

## 6. Catatan Risiko PR / Due Diligence

- **Adverse Media / Kontroversi Publik (Berimbang):** <Fakta + klarifikasi resmi, atau nyatakan bersih/tidak ditemukan isu signifikan> `[A]`/`[B]`
- **Penapisan Regulasi / Sanksi / Kepatuhan:** <Temuan publik atau "Tidak ditemukan catatan sanksi publik"> `[A]`/`[B]`
- **Direktori Putusan MA (Playbook ID, jika aktif):** <Status pemeriksaan + penegasan anti salah-orang> `[B]`
- **Catatan Risiko Komunikasi / Teknis Domain:** <Mis. risiko ketersediaan, sensitivitas relasi media, atau postur DMARC/SPF domain resmi>

---

## 7. Daftar Sumber & Tingkat Kredibilitas (Grade A–D)

| No | Sumber / Judul / Platform | Jenis Sumber | URL / Tool OpenOSINT | Grade | Catatan |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | ... | Primer (Portal Resmi / Registry / SINTA / IDX) | ... | `A` | ... |
| 2 | ... | Engine OSINT Pasif | OpenOSINT (`rdap`, `whois`, `dns`, `github`, `gdelt`, `dorks`) | `A` | ... |
| 3 | ... | Media Arus Utama / Wawancara | ... | `A` / `B` | ... |
```

---

## Template 2 — Target IP Address / Domain / Infrastruktur Digital (`infra` — 5 Seksi)

```markdown
# OSINT Infrastructure Dossier: <IP Address atau Domain Target>

- **Tanggal Penyusunan:** <YYYY-MM-DD>
- **Target Utama:** `<IP / Domain>`
- **Mode & Lingkup:** Infrastruktur Digital (`infra`) — Passive-First Public OSINT ($0 / OpenOSINT + Public Registries + `crt.sh`)
- **Ringkasan Tingkat Keyakinan Keseluruhan:** <Tinggi / Sedang / Terbatas>

> **Catatan Etika & Metodologi:** Dossier ini disusun 100% secara **pasif** menggunakan registri publik (RDAP/WHOIS, DNS/PTR, ASN/ipinfo, *Certificate Transparency* `crt.sh`, dan indeks pencarian publik). Tidak dilakukan *active port scanning*, *vulnerability probing*, maupun pengiriman trafik invasif ke target.

---

## 1. Ringkasan & Kepemilikan (ASN / Org / RDAP / WHOIS)

### Ringkasan Eksekutif
<2–3 kalimat padat mengenai entitas pemilik/pengelola IP atau domain, fungsi infrastruktur yang tampak, dan korelasinya dengan organisasi terkait.>

### Data Kepemilikan & Registrasi Pasif
| Atribut | Temuan | Grade | Sumber / Tool |
| :--- | :--- | :---: | :--- |
| Target (Domain / IP) | `...` | `[A]` | Input / OpenOSINT |
| Organisasi Pemilik / Entitas | ... | `[A]`/`[B]` | RDAP / WHOIS / `search_ip` |
| ASN & Nama Jaringan | `AS...` — ... | `[A]` | OpenOSINT `search_ip` / RDAP |
| Registrar & Status Domain *(jika domain)* | ... | `[A]` | OpenOSINT `search_rdap` / `search_whois` |
| Tanggal Dibuat / Diperbarui / Kedaluwarsa | ... | `[A]` | OpenOSINT `search_rdap` / `search_whois` |
| Nameservers (`NS`) | ... | `[A]` | OpenOSINT `search_dns` |

---

## 2. Geolokasi & Hosting / Provider

| Atribut | Temuan | Grade | Sumber / Tool |
| :--- | :--- | :---: | :--- |
| Alamat IP Resolusi (`A` / `AAAA`) | ... | `[A]` | OpenOSINT `search_dns` |
| Reverse DNS (`PTR`) | ... | `[A]` | OpenOSINT `search_ip` / DNS PTR |
| Geolokasi Kasar (Kota / Region / Negara) | ... | `[A]` | OpenOSINT `search_ip` |
| Penyedia Hosting / Cloud / CDN | ... | `[A]` | OpenOSINT `search_ip` / `search_dns` |
| Penyedia Email (`MX`) & Layanan Terintegrasi (`SPF`/`TXT`) | ... | `[A]` | OpenOSINT `search_dns` |

- **Catatan CDN / Proxy / Shared Hosting:** <Jelaskan jika IP adalah edge CDN seperti Cloudflare/CloudFront/Akamai sehingga lokasi fisik server asal tidak sama dengan geolokasi IP>

---

## 3. Domain, Subdomain & Sertifikat SSL Terkait (`crt.sh`)

### Temuan Certificate Transparency (`crt.sh`)
- **Ringkasan Riwayat Sertifikat SSL/TLS:** <Otoritas penerbit/CA utama, rentang waktu aktif, pola wildcard/SAN> `[A]`
- **Subdomain & Hostname Publik yang Teridentifikasi (Pasif):**

| Subdomain / SAN | Sumber Penemuan (`crt.sh` / DNS / Dork Pasif) | Indikasi Fungsi Publik | Grade |
| :--- | :--- | :--- | :---: |
| `www.<domain>` | `crt.sh`, `search_web` | Situs utama | `[A]` |
| `...` | `crt.sh` | ... | `[A]`/`[B]` |

---

## 4. Korelasi Organisasi & Reputasi Publik

- **Korelasi Entitas / Aset Terkait:** <Kaitan dengan badan hukum resmi, situs lain yang berbagi pasangan Cloudflare NS/TXT verification, repositori GitHub, atau dokumen resmi perusahaan> `[A]`/`[B]`
- **Postur Kebersihan Email & DNS (Observasi Pasif):** <Status SPF (`~all` vs `-all`), DMARC (`none` / `quarantine` / `reject`), dan catatan keamanan pasif lainnya tanpa probing aktif> `[A]`
- **Reputasi Publik & Pemberitaan (`search_gdelt_geo` / `search_web`):** <Ada/tidaknya insiden publik, pemberitaan media arus utama, atau catatan kepatuhan terkait domain/organisasi> `[B]`

---

## 5. Daftar Sumber & Tingkat Kredibilitas (Grade A–D)

| No | Sumber / Registri / Tool | Jenis Sumber | Referensi / Query | Grade | Catatan |
| :-: | :--- | :--- | :--- | :---: | :--- |
| 1 | OpenOSINT (`search_rdap`, `search_whois`, `search_dns`, `search_ip`) | Engine OSINT Pasif | ... | `A` | ... |
| 2 | Certificate Transparency (`crt.sh`) | Log Sertifikat Publik | `crt.sh/?q=%25.<domain>` | `A` | ... |
| 3 | Pencarian Web Pasif & Media | Verifikasi Organisasi / Reputasi | ... | `A` / `B` | ... |
```
