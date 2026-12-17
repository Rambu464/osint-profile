# Pola Dorking Pasif (People, Kontak, Infra) + Playbook Publik Indonesia

Referensi ini mengadaptasi pola *People, Organization, Document, Contact & Passive Domain Dorking* yang **strictly passive** (terinspirasi dari `elementalsouls/Claude-OSINT` & `UseOSINT/Skills`, tanpa modul offensive/bug bounty) serta **Playbook Sumber Publik Indonesia**.

---

## 1. Pola People, Organization & Document Dorking (Global & Umum)

Ganti `<Nama>` dengan nama lengkap dalam tanda kutip, dan `<Selector>` dengan perusahaan, instansi, jabatan, atau bidang target.

### A. Bio Resmi, CV & Dokumen Korporasi (PDF/PPT/DOC)
```text
"<Nama>" "<Selector>" ("profil" OR "biografi" OR "profile" OR "biography" OR "curriculum vitae") filetype:pdf
"<Nama>" ("direksi" OR "komisaris" OR "board of directors" OR "management" OR "executive") filetype:pdf
"<Nama>" "<Selector>" (filetype:pdf OR filetype:pptx OR filetype:docx)
"<Nama>" ("annual report" OR "laporan tahunan" OR "prospektus" OR "prospectus") filetype:pdf
```

### B. Identitas Digital, Profil Profesional & Afiliasi Organisasi (`hunt-a-handle`)
```text
site:linkedin.com/in/ "<Nama>" "<Selector>"
site:linkedin.com/posts/ "<Nama>" "<Selector>"
("<Nama>" OR "<Handle>") (site:x.com OR site:twitter.com OR site:instagram.com OR site:threads.net OR site:youtube.com)
site:github.com ("<Nama>" OR "<Handle>")
"<Nama>" ("chief" OR "director" OR "vp" OR "head of" OR "spokesperson" OR "juru bicara" OR "corporate secretary" OR "founder" OR "commissioner") "<Selector>"
```

### C. Kontak Publik / Profesional / PR / Agensi (`what-an-email-reveals` — Anti-Doxxing)
Hanya untuk menelusuri kontak resmi yang **memang dipublikasikan secara terbuka**:
```text
"<Nama>" ("media contact" OR "press contact" OR "narahubung" OR "humas" OR "corporate secretary" OR "business inquiry" OR "management")
"<Selector>" ("press release" OR "siaran pers") ("@" OR "telp" OR "telepon" OR "contact")
site:<domain-perusahaan> ("contact" OR "kontak" OR "media" OR "press" OR "investor" OR "hubungi")
"<email-resmi-atau-input>" -site:pastebin.com
```

### D. Wawancara, Pidato, Opini & Gaya Komunikasi Publik
```text
"<Nama>" "<Selector>" ("wawancara" OR "interview" OR "mengatakan" OR "menjelaskan" OR "ujar")
"<Nama>" "<Selector>" (site:youtube.com OR "podcast" OR "keynote" OR "panelist" OR "speaker")
"<Nama>" ("opini" OR "kolom" OR "editorial" OR "byline") "<Selector>"
```

### E. Penapisan Risiko PR / Kontroversi Publik (*Adverse Media*)
```text
"<Nama>" "<Selector>" ("klarifikasi" OR "bantah" OR "kontroversi" OR "gugatan" OR "sanksi" OR "dipanggil" OR "diperiksa")
"<Nama>" "<Selector>" ("lawsuit" OR "investigation" OR "controversy" OR "fine" OR "resigned" OR "sanction")
```

### F. Dorking Infrastruktur Digital Pasif (Mode IP / Domain `infra`)
```text
site:<domain> -www
site:<domain> filetype:pdf
site:crt.sh "<domain>"
"<domain>" ("WHOIS" OR "RDAP" OR "ASN" OR "official website" OR "situs resmi")
"<IP-address>" OR "AS<ASN-number>" ("peering" OR "network" OR "organization" OR "abuse")
```

### G. Arsip Historis & Perubahan Bio/Jabatan (*Wayback Machine* — Pasif)
Gunakan untuk melacak halaman profil/leadership lama, afiliasi yang pernah dihapus, atau perubahan isi situs resmi target/perusahaan:
```text
site:web.archive.org "<Nama>" "<Selector>"
site:web.archive.org "<domain-personal-atau-perusahaan>" ("about" OR "team" OR "leadership" OR "management" OR "direksi" OR "komisaris")
site:web.archive.org "<URL-halaman-profil-atau-siaran-pers>"
```
- **Cek API CDX Pasif (opsional via URL publik, tanpa API key):**
  `https://web.archive.org/cdx/search/cdx?url=<domain-atau-path>*&output=json&limit=20&filter=statuscode:200`
- **Catatan Analis:** Selalu catat **tanggal snapshot (`YYYY-MM-DD`)** sebagai bukti waktu (*evidence timestamp*) saat mengutip data dari Wayback Machine, dan bedakan antara jabatan historis vs jabatan aktif saat ini.

---

## 2. Playbook Sumber Publik Indonesia (Otomatis Aktif untuk Target Indonesia)

Jalankan rangkaian query pasif berikut secara sistematis apabila target adalah WNI, berkarier di Indonesia, atau mewakili entitas Indonesia:

### 1. PDDikti — Verifikasi Pendidikan Tinggi Resmi
```text
https://pddikti.kemdiktisaintek.go.id/search/all/<Nama>
site:pddikti.kemdiktisaintek.go.id "<Nama>"
site:pddikti.kemdikbud.go.id "<Nama>"
"<Nama>" ("pddikti" OR "NIDK" OR "NIDN") "<Nama Kampus jika diketahui>"
```
> **Catatan Disambiguasi PDDikti:** Cocokkan nama kampus, rentang angkatan/tahun masuk, dan jenjang studi dengan bio profesional target sebelum memberi Grade `[A]`.

### 2. Repositori Kampus Indonesia (`site:ac.id`)
```text
"<Nama>" site:ac.id ("skripsi" OR "tesis" OR "disertasi" OR "repository")
"<Nama>" site:ac.id ("alumni" OR "wisuda" OR "kuliah umum" OR "pembicara" OR "dosen")
```
> **Catatan:** Bedakan apakah nama muncul sebagai **mahasiswa/alumni/dosen** atau hanya sebagai **objek penelitian skripsi/pembicara tamu**.

### 3. Bursa Efek Indonesia (IDX / BEI) — Laporan Tahunan & Keterbukaan Informasi
```text
site:idx.co.id "<Nama>" filetype:pdf
site:idx.co.id "<Nama>" "<Nama Emiten atau Kode Saham>"
"<Nama>" ("laporan tahunan" OR "keterbukaan informasi") "<Nama Emiten>" filetype:pdf
```

### 4. SINTA, Garuda Kemdikbud & Google Scholar — Publikasi Ilmiah / Akademisi / Peneliti
```text
site:sinta.kemdikbud.go.id "<Nama>"
site:sinta.kemdiktisaintek.go.id "<Nama>"
site:garuda.kemdikbud.go.id "<Nama>"
site:scholar.google.com "<Nama>" "<Bidang atau Kampus>"
```

### 5. Direktori Putusan Mahkamah Agung & SIPP Pengadilan — Due Diligence Hukum Publik
```text
site:putusan3.mahkamahagung.go.id "<Nama>" "<Nama Perusahaan atau Kota>"
site:putusan3.mahkamahagung.go.id "<Nama Perusahaan>"
"<Nama>" (inurl:sipp.pn OR inurl:sipp.pa) "<Kota atau Perusahaan>"
```
> **Peringatan Keras:** Risiko *name collision* di Direktori Putusan MA dan SIPP Pengadilan sangat tinggi! **JANGAN PERNAH** mengaitkan suatu perkara/putusan kepada target kecuali nama lengkap DAN konteks perkara (perusahaan, jabatan, kota, periode) benar-benar cocok.

### 6. Registri Korporasi, Tender Pemerintah & Pejabat Publik (AHU, LPSE/Inaproc, PSE Kominfo, NIP ASN)
```text
"<Nama>" (site:ahu.go.id OR "Direktur" OR "Komisaris" OR "Akta") "<Nama Perusahaan>"
"<Nama>" (inurl:lpse OR site:inaproc.id)
"<Nama Perusahaan>" (inurl:lpse OR site:inaproc.id)
"<Nama Perusahaan>" site:pse.kominfo.go.id
"<Nama>" site:kpk.go.id OR ("<Nama>" "LHKPN")
```
- **Decode NIP ASN/PNS Publik (Pejabat Pemerintah / Dosen PTN):** Bila NIP 18 digit tercantum terbuka di SK resmi, situs kementerian, atau PDDikti/SINTA, jalankan helper deterministik berikut (tanpa menebak):
  ```powershell
  .\.venv\Scripts\python.exe .\.agents\skills\spokesperson-profiler\scripts\parse_nip_asn.py <18-digit-nip>
  ```

### 7. Media Arus Utama, Lembaga Resmi & Opini Lokal Indonesia (Konteks Tambahan)
```text
"<Nama>" "<Selector>" (site:kompas.com OR site:tempo.co OR site:kontan.co.id OR site:bisnis.com OR site:katadata.co.id OR site:antaranews.com OR site:cnbcindonesia.com OR site:detik.com)
"<Nama>" "<Selector>" site:go.id (filetype:pdf OR filetype:xlsx OR filetype:doc)
"<Nama>" "<Selector>" (site:kompasiana.com OR site:quora.com)
```

---

## 3. Kombinasi dengan OpenOSINT

1. Jalankan `generate_dorks` sebagai baseline dork cepat.
2. Jalankan `search_gdelt_geo` untuk memantau cakupan berita global/regional.
3. Jalankan `search_rdap`, `search_whois`, `search_dns`, `search_ip`, dan `search_github` secara pasif sesuai artefak domain/IP/handle yang ditemukan.
4. Eksekusi dork prioritas di atas lewat `search_web` secara selektif (6–12 query berpresisi tinggi).
