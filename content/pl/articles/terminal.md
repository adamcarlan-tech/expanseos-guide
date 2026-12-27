---
title: Łącz się z komputerem w Terminalu
summary: Zaloguj się na własnym Macu, PC lub komputerze z Linuksem i wpisuj na nim polecenia.
tags: [terminal, SSH, wiersz poleceń, konsola, zdalne logowanie, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, serwer, klucz]
app: com.pocketdesktop.terminal
---

Terminal łączy się z Twoim komputerem przez SSH. To standardowy sposób logowania i wpisywania poleceń z innego miejsca. Polecenia wykonują się na tamtym komputerze, a nie na iPhonie.

## Przygotuj komputer

Na Macu:

1. Na Macu otwórz **Ustawienia systemowe › Ogólne › Udostępnianie**.
2. Włącz **Zdalne logowanie**.
3. Zapisz nazwę użytkownika i adres, które się tam pojawią.

Dla komputera z Linuksem lub Windows otwórz [Terminal](expanseos://app/com.pocketdesktop.terminal) i wybierz instrukcję konfiguracji w menu **Połączenia**.

## Połącz się

1. W Terminalu kliknij **Dodaj komputer…** (**⌘N**, Win+N).
2. Wpisz adres i swoją nazwę użytkownika na tamtym komputerze.
3. Połącz się i zaloguj hasłem do tego komputera.

Komputer musi być wybudzony i w tej samej sieci co iPhone. Aby łączyć się z innego miejsca, wybierz **Połączenia › Łącz się z dowolnego miejsca**, żeby zobaczyć kolejne kroki.

## Logowanie bez hasła

Użyj klucza. Otwórz ustawienia Terminala, wybierz **Klucze** i utwórz klucz, a potem wybierz **Dodaj do komputera…**. Prywatna część klucza zostaje na iPhonie.

## Programy, które działają dalej

iPhone zamyka połączenia, gdy się zablokuje. Aby programy na komputerze działały dalej, włącz **Zachowuj sesje na komputerze**. Wymaga to darmowego programu tmux na tamtym komputerze. Jeśli go brakuje, podczas połączenia wybierz **Zainstaluj tmux…** w menu **⋯** tego komputera.

## Terminal na iPhonie

Gdy żaden wyświetlacz nie jest podłączony, otwórz ExpanseOS na iPhonie, aby otworzyć sesję na jego ekranie. Komputery dodaj najpierw na monitorze.

::: more
Aby widzieć i obsługiwać cały pulpit komputera, zobacz [Steruj innym komputerem](expanseos://guide/remote-desktop).
:::
