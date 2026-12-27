---
title: Ograniczenia iPhone’a
summary: Ograniczenia wynikające z iPhone’a i iOS oraz co można zrobić zamiast tego.
tags: [ograniczenia, limity, dwa monitory, drugi monitor, rozszerzony pulpit, 16:9, ultrawide, Google Drive, OneDrive, Apple Notes, Chromecast, DisplayLink]
---

ExpanseOS działa w ramach zasad, które iOS narzuca każdej aplikacji. Oto ograniczenia, o które pada najwięcej pytań.

## Wyświetlacze

- **Jeden wyświetlacz naraz.** iOS udostępnia aplikacjom jeden zewnętrzny wyświetlacz. Stacja dokująca z dwoma wyjściami pokazuje na obu ten sam obraz.
- **Obraz 16:9.** Szersze monitory go rozciągają. Możesz [poprawić kształt](expanseos://guide/picture-dim-flickers-or-wrong-size).
- **1080p na iPhone’ach ze złączem Lightning.**
- **Brak trybu czuwania.** Aplikacja może wygasić obraz do czerni, ale nie może wyłączyć monitora.
- **Brak obsługi Chromecasta i stacji DisplayLink.** Użyj kabla lub AirPlay.

## Aplikacje iPhone’a

- iOS nie pozwala, aby ExpanseOS pokazywał [inne aplikacje iPhone’a](expanseos://guide/iphone-apps-on-the-monitor) w swoich oknach.
- Gdy na wierzch przejdzie inna aplikacja, iOS pokazuje na monitorze ekran iPhone’a, dopóki nie wrócisz do ExpanseOS.

## Mysz, klawiatura i dźwięk

- Mysz wymaga AssistiveTouch.
- W miejscu przycisku AssistiveTouch kliknięcie prawym działa jak zwykłe.
- **⌘Q** (Win+Q) przechodzi do ekranu początkowego iPhone’a. Użyj **⌥Q** (Alt+Q).
- Przez HDMI głośność zmienia się na wyświetlaczu.

## Pliki, notatki i hasła

- Aplikacje Google Drive i OneDrive nie pozwalają innym aplikacjom otwierać swoich folderów. Korzystaj z nich w aplikacji [Web](expanseos://app/com.pocketdesktop.web).
- Aplikacje nie mogą czytać notatek Apple. Otwórz zamiast tego [icloud.com/notes](https://www.icloud.com/notes) w aplikacji Web.
- Hasła zaimportowane z Haseł Apple to kopia. Późniejsze zmiany w Hasłach Apple nie pojawiają się w ExpanseOS.

## Powiadomienia

- Powiadomienia iPhone’a wymagają iOS 27 i [jednorazowej konfiguracji w Skrótach](expanseos://guide/iphone-notifications).
- W aplikacjach innych niż Wiadomości iOS przekazuje tylko pierwsze 256 znaków.
