[English](Step-4-Trainer) · **Dansk** · [Bahasa Malaysia](Step-4-Trainer-ms)

# Trin 4: træneren

Programmet har nu seks eksempeltekster. Én vælges tilfældigt ved start, og en vælger lader dig vælge en anden, indtil du skriver det første tegn. Når en test slutter, kommer resultatet på en liste over de ti bedste resultater, det bedste først. Listen gemmes i en fil i din hjemmemappe, så den stadig er der, næste gang du starter programmet.

![Vælgeren, før en test starter](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-4-chooser.png)

![En afsluttet test med listen over højeste point](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-4-scores.png)

## Kør det

```bash
python -m typing_speed_test
```

## Hvad trin 4 lærte os

- **Lagring bag en port.** `SaveHighScore` taler med porten `HighScoreStore`. JSON-filen er en adapter i infrastrukturlaget, så reglerne testes med et falsk lager, og filkoden testes med en midlertidig mappe.
- **Tolerant filindlæsning.** En manglende, ulæselig eller ødelagt fil giver en tom liste og ingen fejl, for en tabt liste er en lille skade, og et nedbrud ved start er en stor.
- **Rangering er en domæneregel.** `HighScoreList.add` beholder de ti bedste efter ord i minuttet, derefter nøjagtighed og derefter den tidligste dato. Der returneres en ny liste hver gang.
- **Tilfældighed som input.** Tekstkilden tager en `random.Random` med fast frø i testene, så det tilfældige valg kan testes uden held.

Trinnets filer: `high_score_list.py`, `save_high_score.py`, `json_high_score_store.py`, `built_in_texts.py`, `typing_view_model.py`.

[Home-da](Home-da) · [Setup-da](Setup-da)
