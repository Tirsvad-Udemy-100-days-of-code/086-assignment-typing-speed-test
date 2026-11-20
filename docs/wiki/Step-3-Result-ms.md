[English](Step-3-Result) · [Dansk](Step-3-Result-da) · **Bahasa Malaysia**

# Langkah 3: keputusan dan mula semula

Apabila ujian tamat, tetingkap menunjukkan perkataan seminit, ketepatan dan bilangan aksara yang betul dan salah. Butang Restart menetapkan semula masa, input dan warna, dan menunjukkan teks, semasa ujian atau selepasnya. Satu perkataan ialah lima aksara, termasuk ruang, jadi 300 aksara yang betul dalam 60 saat memberi 60 perkataan seminit.

![Keputusan ujian yang tamat](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-3-result.png)

![Selepas mula semula](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-3-restart.png)

## Jalankannya

```bash
python -m typing_speed_test
```

## Apa yang diajar oleh langkah 3

- **Perkataan lima aksara.** Perkataan seminit ialah aksara yang betul dibahagi lima, dibahagi minit yang digunakan. Mengira aksara mengelakkan perbalahan tentang apa itu perkataan.
- **Fungsi tulen mudah diuji.** `calculate_wpm` dan `calculate_accuracy` mengambil nombor dan memulangkan nombor, jadi jadual nilai yang diketahui menguji kedua-duanya, termasuk kes kosong.
- **Menetapkan semula keadaan.** Restart memulakan `TypingTest` baharu dan tidak mengosongkan medan satu demi satu, jadi tiada apa daripada ujian terdahulu yang tinggal. Tetingkap membatalkan panggilan balik pemasanya sebelum memulakan yang baharu.

Fail langkah ini: `scoring.py`, `typing_result.py`, `typing_test.py`, `typing_view_model.py`, `typing_view.py`.

[Home-ms](Home-ms) · [Setup-ms](Setup-ms)
