---
title: Limiti dell’iPhone
summary: Limiti che dipendono da iPhone e iOS, e cosa puoi fare invece.
tags: [limiti, limitazioni, due monitor, doppio monitor, estendere, 16:9, ultrawide, Google Drive, OneDrive, Note di Apple, Chromecast, DisplayLink]
---

ExpanseOS funziona entro le regole che iOS impone a ogni app. Ecco i limiti per cui ci chiedono più spesso.

## Display

- **Un display alla volta.** iOS concede alle app un solo display esterno. Un dock con due uscite mostra la stessa immagine su entrambe.
- **Immagine 16:9.** I monitor più larghi la allungano. Puoi [correggere la forma](expanseos://guide/picture-dim-flickers-or-wrong-size).
- **1080p sugli iPhone con porta Lightning.**
- **Nessuno standby.** Un’app può rendere nera l’immagine, ma non spegnere il monitor.
- **Niente Chromecast né dock DisplayLink.** Usa un cavo o AirPlay.

## App dell’iPhone

- iOS non permette a ExpanseOS di mostrare [altre app iPhone](expanseos://guide/iphone-apps-on-the-monitor) nelle sue finestre.
- Quando un’altra app va in primo piano, iOS mostra sul monitor lo schermo dell’iPhone finché non torni a ExpanseOS.

## Mouse, tastiera e audio

- Per il mouse serve AssistiveTouch.
- Il clic destro agisce come un clic normale nel punto in cui si trova il pulsante di AssistiveTouch.
- **⌘Q** (Win+Q) porta alla schermata Home dell’iPhone. Usa **⌥Q** (Alt+Q).
- Con HDMI, il volume si regola sul display.

## File, note e password

- Le app Google Drive e OneDrive non permettono ad altre app di aprire le loro cartelle. Usale in [Web](expanseos://app/com.pocketdesktop.web).
- Le app non possono leggere le Note di Apple. Apri invece [icloud.com/notes](https://www.icloud.com/notes) in Web.
- Le password importate da Password di Apple sono una copia. Le modifiche successive in Password di Apple non compaiono in ExpanseOS.

## Notifiche

- Le notifiche dell’iPhone richiedono iOS 27 e una [configurazione una tantum in Comandi Rapidi](expanseos://guide/iphone-notifications).
- Per le app diverse da Messaggi, iOS trasmette solo i primi 256 caratteri.
