# Protokol Verifikasi Identitas, Corporate X-Ray & Confidence Grading

Referensi ini mengadaptasi praktik terbaik dari **UseOSINT/Skills** (`find-anyone`, `x-ray-a-company`) dan **smixs/osint-skill** (*Confidence Grading*).

---

## 1. Protokol Anti Salah-Orang / Name-Collision Check (`find-anyone`)

Kesalahan terbesar dalam *people profiling* adalah menganggap sebuah nama itu unik, lalu menggabungkan data dari 2–3 orang berbeda (atau kerabat dengan nama mirip) ke dalam satu profil.

### Aturan Disambiguasi Wajib
1. **Bind-Before-Collect (Kunci Selector Dulu):**
   Sebelum menarik fakta, wajib ikat nama target dengan minimal **1–2 Secondary Selectors**:
   - Organisasi / perusahaan / instansi saat ini atau sebelumnya.
   - Bidang industri / jabatan spesifik.
   - Lokasi geografis utama (kota/negara).
   - Institusi pendidikan atau tahun kelulusan yang sudah diketahui.
   - Handle resmi, domain personal/kantor, atau email publik resmi.
2. **Uji Konsistensi Linimasa (Timeline Sanity Check):**
   - Cocokkan tahun lulus S1/S2 dengan awal karier (cegah tertukar antara senior/junior atau generasi berbeda).
   - Cocokkan lokasi kota kampus/kantor dengan mobilitas karier.
3. **Larangan Circular Corroboration:**
   - Situs agregator profil/direktori yang saling menyalin (*scraping*) dari satu sumber yang sama **dihitung sebagai 1 sumber lemah**, bukan konfirmasi independen.
   - Konfirmasi sejati (*independent corroboration*) membutuhkan akar sumber berbeda, misalnya: **Laporan Tahunan IDX** + **PDDikti** + **Siaran Pers Perusahaan / Media Arus Utama**.
4. **Pisahkan Excluded Collisions:**
   - Jika selama pencarian muncul individu lain dengan nama identical/mirip (mis. di perusahaan/kota lain atau tercantum di Putusan MA tapi ternyata orang berbeda), catat secara eksplisit di bagian *Verifikasi Anti Salah-Orang* agar tidak tercampur.

---

## 2. Bedah Afiliasi Perusahaan / Organisasi (`x-ray-a-company`)

Ketika memetakan afiliasi bisnis atau organisasi seorang spokesperson, terapkan 4 lapis pemeriksaan pasif berikut:

### Layer 1 — Identitas Legal vs Nama Merek (*Brand*)
- Bedakan nama merek/produk dari nama badan hukum resminya (mis. *PT ... Tbk*, *PT ...*, *Yayasan ...*, *Inc.*, *Pte. Ltd.*).
- Catat kode saham (jika Tbk), sektor industri, kantor pusat, dan status aktif.

### Layer 2 — Struktur Grup & Peran Eksekutif Target
- Identifikasi induk perusahaan, anak usaha, atau afiliasi grup konglomerasi bila publik.
- Pastikan peran tepat target: apakah **Direksi / Komisaris** (tercatat di akta/laporan tahunan), **Pejabat Eksekutif** (VP, SVP, Head, Corporate Secretary, Juru Bicara), **Founder/Pemegang Saham**, atau **Advisor / Pengurus Asosiasi**.

### Layer 3 — Verifikasi Infrastruktur Digital Pasif (OpenOSINT)
Gunakan OpenOSINT secara pasif pada domain resmi organisasi atau situs personal target:
- `search_rdap` / `openosint rdap <domain>` — tanggal registrasi, registrar, status domain.
- `search_whois` / `openosint whois <domain>` — informasi registrasi publik.
- `search_dns` / `openosint dns <domain>` — record MX/TXT/SPF/DMARC (memverifikasi validitas infrastruktur email resmi organisasi, tanpa DKIM probing aktif).

### Layer 4 — Penapisan Reputasi & Kepatuhan Publik
- Cek berita media arus utama & GDELT (`search_gdelt_geo`) untuk sanksi regulator, gugatan hukum besar, pergantian manajemen mendadak, atau isu ESG/PR.
- Untuk entitas Indonesia: cek keterbukaan informasi IDX (`site:idx.co.id`), siaran pers OJK/KPPU/Kementerian terkait bila relevan, dan Putusan MA (`putusan3.mahkamahagung.go.id`).

---

## 3. Skala Confidence Grading (A / B / C / D)

Setiap fakta kunci dalam dossier **wajib** diberi label tingkat keyakinan berikut:

| Grade | Label | Kriteria Bukti | Cara Penyajian di Dossier |
| :--- | :--- | :--- | :--- |
| **`[A]`** | **Confirmed (Terkonfirmasi Primer)** | Didukung dokumen primer/resmi (PDDikti, Annual Report IDX/SEC, situs resmi perusahaan/institusi, akta/pengumuman regulator) **ATAU** ≥2 sumber independen kredibel non-sirkular yang cocok dengan selector target. | Tulis sebagai fakta terverifikasi beserta URL/sumbernya. |
| **`[B]`** | **Probable (Sangat Mungkin)** | Didukung 1 sumber kredibel mapan (media arus utama bereputasi, wawancara langsung, profil konferensi resmi, profil LinkedIn terverifikasi milik target) dan konsisten dengan linimasa/selector, namun belum terkonfirmasi dokumen primer kedua. | Tulis dengan atribusi jelas ("Menurut [Sumber]...") + URL. |
| **`[C]`** | **Possible (Indikatif / Perlu Verifikasi)** | Sumber tunggal sekunder (agregator, blog pihak ketiga, kutipan tak langsung), atau ada detail parsial (mis. institusi disebut tapi tahun/jurusan tidak jelas). | Tandai eksplisit *"perlu verifikasi lanjutan"* + URL. |
| **`[D]`** | **Unverified / Conflicting** | Belum terverifikasi, bersumber lemah, terdapat kontradiksi antar-sumber, atau masih ada risiko ambiguitas nama kembar. | Jangan jadikan kesimpulan pasti; jelaskan konflik atau tulis *"belum terverifikasi"*. |

### Contoh Penerapan Inline
- `S1 Teknik Industri, Institut Teknologi Bandung (lulus 2008) [A]` — Sumber: PDDikti & Laporan Tahunan PT X Tbk 2024.
- `VP Corporate Communications PT X (2021–sekarang) [A]` — Sumber: Siaran Pers Resmi PT X & wawancara Kompas.
- `Sebelumnya bekerja sebagai Senior Analyst di Konsultan Y (sekitar 2012–2015) [B]` — Sumber: Profil LinkedIn resmi & bio pembicara Konferensi Z.
- `Riwayat perkara hukum: Tidak ditemukan perkara terverifikasi yang mengarah ke target di Direktori Putusan MA [B]` — Catatan: ditemukan 1 putusan dengan nama mirip di kota berbeda, dieksklusi karena tidak cocok selector.
