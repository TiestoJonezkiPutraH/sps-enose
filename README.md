# SPS E-Nose — P1: Beef Spoilage Signal Processing

Proyek Pengolahan Sinyal Elektronik Hidung (E-Nose) untuk menganalisis perubahan kualitas daging sapi berdasarkan sinyal 11 sensor MOS dan label kualitas/TVC.

> Status: **starter scaffold / inisialisasi proyek**. Dataset sudah diaudit secara struktural. Implementasi DSP, model, backend Rust, GUI Qt/QML, pengujian, dan laporan akan dikembangkan bertahap.

## Identitas Penyusun

- **Nama:** Tiesto Jonezki Putra Hitipeuw
- **NRP:** 2042251100
- **Kelas:** 3C
- **Departemen:** Teknik Instrumentasi
- **Institusi:** Institut Teknologi Sepuluh Nopember (ITS)

## Tujuan P1

Merancang rantai filter yang mempertahankan waktu transisi kelas kualitas. Selisih waktu transisi yang terdeteksi dari sinyal akan dibandingkan terhadap label TVC. Validasi wajib menggunakan **leave-one-cut-out**: satu potongan daging menjadi data uji, sedangkan potongan lainnya menjadi data latih.

## Struktur

```text
python/                 Paket DSP, pipeline, backend Python, dan tests
rust/enose-dsp/         Crate DSP Rust (tahap implementasi)
rust/enose-gui/         Backend GUI Rust/cxx-qt (tahap implementasi)
qml/                    Antarmuka Qt Quick bersama
scripts/                Utilitas audit dan konversi dataset
data/raw/               Dataset asli lokal (tidak di-commit)
data/processed/beef/    CSV hasil konversi lokal (tidak di-commit)
docs/                   Catatan dataset dan metodologi
reports/                Laporan dan figur hasil eksperimen
```

## Dataset

Sumber lokal yang diharapkan:

`data/raw/e-nose_dataset_12_beef_cuts.xlsx`

Workbook berisi 12 worksheet potongan daging. Setiap worksheet mempunyai kolom `Minute`, `TVC`, `Label`, dan 11 kanal MOS: `MQ135`, `MQ136`, `MQ137`, `MQ138`, `MQ2`, `MQ3`, `MQ4`, `MQ5`, `MQ6`, `MQ8`, `MQ9`.

Letakkan workbook di `data/raw/`, lalu jalankan:

```bash
python scripts/prepare_beef.py
```

Skrip menghasilkan satu CSV per potongan di `data/processed/beef/`. Data mentah dan hasil konversi diabaikan Git untuk menghindari commit dataset tanpa pemeriksaan lisensi/distribusi.

## Lingkungan Python

Python 3.10+ disarankan.

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python scripts/prepare_beef.py
```

## Rencana pengembangan

1. Audit dan normalisasi dataset (selesai tahap awal).
2. Implementasi konvolusi, moving average, Gaussian, Savitzky–Golay, dan korelasi.
3. Implementasi DFT/FFT, PSD Welch, dan STFT untuk analisis pendukung.
4. Implementasi FIR/IIR, median, Hampel, dan evaluasi efek filter terhadap waktu transisi.
5. Ekstraksi fitur, klasifikasi kualitas, regresi/analisis TVC, dan leave-one-cut-out.
6. Implementasi DSP Rust dan uji kesetaraan Python–Rust.
7. Backend Python PySide6, backend Rust/cxx-qt, serta GUI QML bersama.
8. Pengujian, benchmark, dokumentasi, dan laporan teknis.

## Catatan metodologi

Jangan menggunakan pembagian acak per baris sebagai evaluasi utama. Sampel berurutan dari potongan yang sama saling berkorelasi. Semua transformasi yang mempelajari parameter dari data (misalnya normalisasi atau seleksi fitur) harus di-fit hanya pada data latih di setiap fold.

## Referensi

Modul *SPS Lanjut – Pengolahan Sinyal E-Nose*, khususnya Bab 1–7 dan Lampiran A. Rincian dataset dan label harus selalu diverifikasi terhadap workbook serta dokumentasi dataset aslinya.
