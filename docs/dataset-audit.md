# Audit awal dataset Beef

## Berkas yang ditemukan

- Workbook: `e-nose_dataset_12_beef_cuts.xlsx`
- Worksheet: 12 potongan daging.
- Ukuran setiap worksheet: 2.220 baris data + 1 baris header.
- Kolom: `Minute`, `TVC`, `Label`, dan 11 kanal MOS.
- Interval pencuplikan yang dicantumkan modul: 60 detik.

## Worksheet

1. `1.Inside-Outside`
2. `2.Round`
3. `3.Top_Sirloin`
4. `4.Tenderloin`
5. `5.Flap_meat`
6. `6.Striploin`
7. `7.Rib_eye`
8. `8.Skirt_meat`
9. `9.Brisket`
10. `10.Clod_Chuck`
11. `11.Shin`
12. `12.Fat`

## Distribusi label yang teramati

Sebelas worksheet pertama (kecuali Fat) mempunyai distribusi label: kelas 1 = 300, kelas 2 = 240 atau 360 sesuai sheet, kelas 3 = 240 atau 360 sesuai sheet, kelas 4 = 1.320. Worksheet Fat: kelas 1 = 240, kelas 2 = 300, kelas 3 = 360, kelas 4 = 1.320. Distribusi per sheet yang tepat dicetak oleh skrip audit/konversi.

## Catatan metodologi dari modul

- Tugas P1: pertahankan waktu transisi kelas kualitas dan ukur selisih waktu transisi yang terdeteksi terhadap label TVC.
- Validasi wajib: leave-one-cut-out.
- Modul memperingatkan bahwa pemisahan acak per sampel menyebabkan kebocoran informasi karena sampel per menit dari potongan yang sama berkorelasi.
- Modul menyebut 11 sensor MOS, median panjang rekaman 2.220 sampel, dan interval 60 detik.

## Hal yang belum boleh diasumsikan

- Arti numerik rinci setiap kelas label dan ambang TVC perlu diverifikasi dari dokumentasi sumber dataset.
- Satuan keluaran sensor perlu dipastikan dari dokumentasi asli.
- Hak redistribusi workbook dan data turunan perlu diperiksa sebelum mengunggah data ke repository publik.
