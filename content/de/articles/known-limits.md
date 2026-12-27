---
title: Einschränkungen des iPhones
summary: Grenzen, die von iPhone und iOS kommen, und was du stattdessen tun kannst.
tags: [Grenzen, Einschränkungen, Limits, zwei Monitore, Dual-Monitor, erweitern, 16:9, Ultrawide, Google Drive, OneDrive, Apple-Notizen, Chromecast, DisplayLink]
---

ExpanseOS arbeitet innerhalb der Regeln, die iOS für jede App festlegt. Nach diesen Grenzen wird am häufigsten gefragt.

## Displays

- **Immer nur ein Display.** iOS gibt Apps ein externes Display. Ein Dock mit zwei Ausgängen zeigt auf beiden dasselbe Bild.
- **16:9-Bild.** Breitere Monitore strecken es. Du kannst [die Form korrigieren](expanseos://guide/picture-dim-flickers-or-wrong-size).
- **1080p bei iPhones mit Lightning-Anschluss.**
- **Kein Standby.** Eine App kann das Bild schwarz schalten, aber den Monitor nicht ausschalten.
- **Kein Chromecast und keine DisplayLink-Docks.** Verwende ein Kabel oder AirPlay.

## iPhone-Apps

- iOS lässt ExpanseOS keine [anderen iPhone-Apps](expanseos://guide/iphone-apps-on-the-monitor) in seinen Fenstern zeigen.
- Wenn eine andere iPhone-App nach vorn kommt, zeigt iOS den iPhone-Bildschirm auf dem Monitor, bis du zu ExpanseOS zurückkehrst.

## Maus, Tastatur und Ton

- Eine Maus braucht AssistiveTouch.
- An der Stelle, wo die AssistiveTouch-Taste sitzt, wirkt ein Rechtsklick wie ein normaler Klick.
- **⌘Q** (Win+Q) führt zum Home-Bildschirm des iPhones. Verwende **⌥Q** (Alt+Q).
- Über HDMI änderst du die Lautstärke am Display.

## Dateien, Notizen und Passwörter

- Die Apps von Google Drive und OneDrive geben anderen Apps keinen Zugriff auf ihre Ordner. Verwende sie in [Web](expanseos://app/com.pocketdesktop.web).
- Apps können Apple-Notizen nicht lesen. Öffne stattdessen in „Web“ [icloud.com/notes](https://www.icloud.com/notes).
- Aus Apples Passwörter-App importierte Passwörter sind eine Kopie. Spätere Änderungen dort erscheinen nicht in ExpanseOS.

## Mitteilungen

- iPhone-Mitteilungen brauchen iOS 27 und eine [einmalige Einrichtung in „Kurzbefehle“](expanseos://guide/iphone-notifications).
- Bei anderen Apps als „Nachrichten“ gibt iOS nur die ersten 256 Zeichen weiter.
