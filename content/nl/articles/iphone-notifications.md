---
title: iPhone-meldingen op de monitor
summary: Toon berichten, inlogcodes en andere meldingen op je bureaublad met de app Opdrachten van Apple.
tags: [meldingen, notificaties, Berichten, sms, verificatiecode, tweestapsverificatie, 2FA, Opdrachten, Shortcuts, automatisering, WhatsApp, Toon op monitor]
apps: [com.pocketdesktop.system]
---

ExpanseOS kan de meldingen tonen die je iPhone ontvangt, zoals nieuwe berichten en inlogcodes. Daarvoor gebruikt het een automatisering in de app Opdrachten van Apple, die je één keer instelt. Je hebt iOS 27 of nieuwer nodig.

## Berichten instellen

1. Open op de monitor de [Instellingen voor meldingen](expanseos://settings/notifications). Klik onder **iPhone-apps** op **Zo stel je het in**. **Bekijk video** toont de stappen.
2. Klik op **Open opdracht**. Tik op je iPhone op **Voeg opdracht toe**.
3. Ga in Opdrachten terug naar **Bibliotheek** en tik op **Automatisering**.
4. Zet de schakelaar van de nieuwe automatisering aan.

Vraagt Opdrachten of de opdracht toegang tot Berichten mag hebben, tik dan op **Sta altijd toe**.

## Een andere app instellen

Maak per app één automatisering.

1. Open in Opdrachten op je iPhone **Automatisering** en tik op de knop om toe te voegen.
2. Kies **Melding** en kies daarna één app.
3. Zet **Voer onmiddellijk uit** aan en tik op **Volgende**.
4. Kies **Nieuwe lege automatisering**.
5. Voeg de actie **Toon op monitor** toe.
6. Stel **App**, **Titel**, **Tekst**, **Afzender** en **Ontvangers** in op de bijbehorende waarden van de melding.
7. Tik op **Gereed**.

De app verschijnt na zijn eerste melding onder **iPhone-apps**. Klik er daar op om het uiterlijk van zijn meldingen te wijzigen of ze uit te zetten.

## Een melding lezen en openen

Klik op een melding om haar uit te vouwen en de hele tekst te lezen. **Kopieer** kopieert de tekst. **Open in** met de naam van de app opent de app.

- Heb je dezelfde dienst als web-app in ExpanseOS geïnstalleerd, dan opent die op de monitor. Anders opent de app op je iPhone en toont de monitor het scherm van de iPhone tot je teruggaat naar ExpanseOS.
- Met de kant-en-klare opdracht voor Berichten opent een bericht in zijn eigen gesprek. Moet ExpanseOS de afzender opzoeken, dan vraagt je iPhone eenmalig om toegang tot je contacten.
- Zolang dezelfde dienst in ExpanseOS open is en meldingen mag sturen, zie je alleen zijn eigen melding, niet ook nog een kopie van de iPhone.

Van andere apps dan Berichten geeft iOS alleen de eerste 256 tekens door. Open de app om de rest te lezen.

## Een inlogcode gebruiken

Een melding met een code heeft een knop **Vul** als er op een webpagina een codeveld is geselecteerd. Anders heeft ze **Kopieer code**. De melding wordt na 3 minuten verwijderd.

## Als er niets op de monitor verschijnt

- Controleer of de automatisering aan staat in Opdrachten en is ingesteld op **Voer onmiddellijk uit**.
- Controleer of de velden van **Toon op monitor** zijn ingevuld.
- Controleer in de [Instellingen voor meldingen](expanseos://settings/notifications) of **Stil** uit staat en de app niet is uitgezet.
- Houd je bureaublad op de monitor. Meldingen die binnenkomen terwijl het daar niet staat, worden niet later getoond.

ExpanseOS bewaart geen iPhone-meldingen. Ze zijn weg als het sluit.
