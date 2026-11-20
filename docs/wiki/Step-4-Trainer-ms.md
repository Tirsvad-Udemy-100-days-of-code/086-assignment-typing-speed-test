[English](Step-4-Trainer) · [Dansk](Step-4-Trainer-da) · **Bahasa Malaysia**

# Langkah 4: pelatih

Program kini mempunyai enam teks contoh. Satu dipilih secara rawak pada permulaan, dan pemilih membolehkan anda memilih yang lain sehingga anda menaip aksara pertama. Apabila ujian tamat, keputusan masuk ke dalam senarai sepuluh keputusan terbaik, yang terbaik dahulu. Senarai itu disimpan dalam fail di folder rumah anda, jadi ia masih ada apabila anda memulakan program lain kali.

![Pemilih sebelum ujian bermula](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-4-chooser.png)

![Ujian yang tamat dengan senarai skor tinggi](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-4-scores.png)

## Jalankannya

```bash
python -m typing_speed_test
```

## Apa yang diajar oleh langkah 4

- **Penyimpanan di sebalik port.** `SaveHighScore` bercakap dengan port `HighScoreStore`. Fail JSON ialah penyesuai dalam lapisan infrastruktur, jadi peraturan diuji dengan stor palsu dan kod fail diuji dengan folder sementara.
- **Pembacaan fail yang bertolak ansur.** Fail yang hilang, tidak boleh dibaca atau rosak memberi senarai kosong dan tiada ralat, kerana senarai yang hilang ialah kerugian kecil dan program yang rosak semasa mula ialah kerugian besar.
- **Pemeringkatan ialah peraturan domain.** `HighScoreList.add` menyimpan sepuluh terbaik mengikut perkataan seminit, kemudian ketepatan, kemudian tarikh yang lebih awal. Senarai baharu dipulangkan setiap kali.
- **Menyuntik kerawakan.** Sumber teks menerima `random.Random` dengan benih tetap dalam ujian, jadi pilihan rawak boleh diuji tanpa bergantung pada nasib.

Fail langkah ini: `high_score_list.py`, `save_high_score.py`, `json_high_score_store.py`, `built_in_texts.py`, `typing_view_model.py`.

[Home-ms](Home-ms) · [Setup-ms](Setup-ms)
