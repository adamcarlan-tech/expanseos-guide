---
title: Verbinden met een computer via Terminal
summary: Log in op je eigen Mac, pc of Linux-computer en typ daar opdrachten.
tags: [terminal, SSH, opdrachtregel, command line, extern inloggen, remote login, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, server, sleutel]
app: com.pocketdesktop.terminal
---

Terminal maakt via SSH verbinding met een computer van jezelf. SSH is een standaardmanier om van elders in te loggen en opdrachten te typen. De opdrachten worden op die computer uitgevoerd, niet op je iPhone.

## De computer voorbereiden

Voor een Mac:

1. Open op de Mac **Systeeminstellingen › Algemeen › Delen**.
2. Zet **Extern inloggen** aan.
3. Noteer de gebruikersnaam en het adres die worden getoond.

Voor Linux of Windows open je [Terminal](expanseos://app/com.pocketdesktop.terminal) en kies je de installatiehandleiding in het menu **Verbindingen**.

## Verbinden

1. Klik in Terminal op **Voeg computer toe…** (**⌘N**, Win+N).
2. Voer het adres en je gebruikersnaam op die computer in.
3. Maak verbinding en log in met je wachtwoord voor die computer.

De computer moet aan staan, niet in de slaapstand, en op hetzelfde netwerk zitten als je iPhone. Wil je van elders verbinden, kies dan **Verbindingen › Verbind vanaf elke plek** voor de stappen.

## Inloggen zonder wachtwoord

Gebruik in plaats daarvan een sleutel. Open de instellingen van Terminal, kies **Sleutels** en maak er een aan, en kies daarna **Voeg toe aan een computer…**. Het geheime deel van de sleutel blijft op je iPhone.

## Programma’s laten draaien

Je iPhone verbreekt verbindingen als hij wordt vergrendeld. Wil je dat je programma’s op de computer blijven draaien, zet dan **Bewaar sessies op de computer** aan. Daarvoor is daar het gratis programma tmux nodig. Ontbreekt het, kies dan **Installeer tmux…** in het menu **⋯** van die computer terwijl je verbonden bent.

## Terminal op je iPhone gebruiken

Is er geen scherm verbonden, open dan ExpanseOS op je iPhone om een sessie op zijn eigen scherm te openen. Voeg je computers eerst toe op de monitor.

::: more
Wil je het hele bureaublad van een computer zien en bedienen, zie dan [Een andere computer bedienen](expanseos://guide/remote-desktop).
:::
