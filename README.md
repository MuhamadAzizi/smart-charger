# Smart Charger

Proyek ini bertujuan untuk otomatisasi smart charger berbasis Tuya. Sistem akan memantau persentase baterai laptop dan mengontrol stop kontak pintar (smart plug) untuk menyalakan atau mematikan pengisian daya berdasarkan ambang batas baterai yang ditentukan (BATTERY_MIN dan BATTERY_MAX).

## Konfigurasi
Anda perlu membuat file `.env` di direktori root dengan variabel berikut:
- `DEV_ID`: ID perangkat Tuya.
- `IP`: Alamat IP perangkat Tuya.
- `LOCAL_KEY`: Kunci lokal perangkat Tuya.

## Penggunaan
Jalankan skrip `main.py` secara berkala (misalnya menggunakan cron job) untuk memantau status baterai dan mengontrol smart plug secara otomatis.
