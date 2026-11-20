[English](Reflection) · **Dansk** · [Bahasa Malaysia](Reflection-ms)

# Refleksion

Denne side besvarer opgavens refleksionsspørgsmål.

## Fremgangsmåde

Arbejdet gik i seks små gateways: opsætning, design og én gateway for hvert byggetrin. Hver gateway havde sin egen gren og pull request, så hvert trin kan læses for sig. Reglerne blev skrevet først og vinduet sidst, så vinduet forblev tyndt.

## Hvad der var nemt

At tælle ord i minuttet. Når et ord er fastsat til fem tegn, er formlen én linje, og testene er en tabel. At holde uret bag en port gjorde også tidstestene hurtige, fordi de aldrig venter.

## Hvad der var svært

At holde vinduet responsivt og timeren præcis på samme tid. Løsningen var kun at læse tiden gennem urporten og at tegne om fra et gentaget kald og ikke fra en løkke. En anden svær del var en genstart under en kørende test, som skulle annullere det tidligere kald.

## Den største læring

Et lille program har gavn af lag. De samme fire lag lader testene køre uden et vindue, uden en fil og uden at vente.

## Hvad jeg ville gøre anderledes

Tegne listen over højeste point i en kolonne ved siden af resultatet, tilføje en måde at vælge testens længde på og tilføje de operationer i view-modellen, der kom til under byggeriet, til klassediagrammet med det samme og ikke bagefter.

[Home-da](Home-da) · [Setup-da](Setup-da)
