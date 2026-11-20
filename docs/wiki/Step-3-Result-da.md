[English](Step-3-Result) · **Dansk** · [Bahasa Malaysia](Step-3-Result-ms)

# Trin 3: resultat og genstart

Når testen slutter, viser vinduet dine ord i minuttet, din nøjagtighed og antallet af rigtige og forkerte tegn. En Restart-knap nulstiller tiden, indtastningen og farverne og viser en tekst, under en test eller efter den. Et ord er fem tegn, mellemrum medregnet, så 300 rigtige tegn på 60 sekunder giver 60 ord i minuttet.

![Resultatet af en afsluttet test](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-3-result.png)

![Efter genstarten](https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/086-assignment-typing-speed-test/raw/branch/main/docs/screenshots/step-3-restart.png)

## Kør det

```bash
python -m typing_speed_test
```

## Hvad trin 3 lærte os

- **Ordet på fem tegn.** Ord i minuttet er de rigtige tegn delt med fem, delt med de brugte minutter. Når man tæller tegn, undgår man at diskutere, hvad et ord er.
- **Rene funktioner er lette at teste.** `calculate_wpm` og `calculate_accuracy` tager tal og giver tal, så en tabel med kendte værdier tester dem, også det tomme tilfælde.
- **Nulstilling af tilstand.** Genstart starter en ny `TypingTest` i stedet for at tømme felter et ad gangen, så intet fra den tidligere test kan blive tilbage. Vinduet annullerer sit timerkald, før det starter et nyt.

Trinnets filer: `scoring.py`, `typing_result.py`, `typing_test.py`, `typing_view_model.py`, `typing_view.py`.

[Home-da](Home-da) · [Setup-da](Setup-da)
