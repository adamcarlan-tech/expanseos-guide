---
title: Brakuje plików Dropbox
summary: Otwórz aplikację Dropbox, aby odświeżyć jej pliki, lub wyczyść jej pamięć podręczną.
tags: [Dropbox, chmura, pliki, brakujące, zniknęły, pobieranie, cache, pamięć podręczna, synchronizacja, nie otwiera się]
---

Przy otwieraniu pliku z Dropbox może pojawić się ten komunikat, a plik może zniknąć z listy:

> „photo.png” nie można pobrać, ponieważ usługa w chmurze nie może go znaleźć. Otwarcie aplikacji tej usługi może odświeżyć folder.

**To nie usuwa pliku z Dropbox.** ExpanseOS pobiera pliki przez aplikację Dropbox na iPhonie. Komunikat może się pojawić, gdy zapisana w tej aplikacji lista plików jest nieaktualna.

## Jak to naprawić

1. Na iPhonie otwórz aplikację Dropbox i sprawdź, czy plik tam jest. Jeśli nie, zajrzyj do usuniętych plików na dropbox.com.
2. Wróć do ExpanseOS i otwórz plik ponownie.

Jeśli to nie pomaga, wyczyść pamięć podręczną aplikacji Dropbox:

1. Jeśli na iPhonie zmieniasz pliki w Dropbox, najpierw poczekaj, aż się prześlą.
2. W aplikacji Dropbox stuknij **Personal**, a potem koło zębate ustawień.
3. Stuknij **Native Files.app integration**, a potem **Wyczyść pamięć podręczną**.
4. W ExpanseOS otwórz [Pliki](expanseos://app/com.pocketdesktop.files), przejdź do folderu Dropbox, w którym były pliki, i pozostaw go na ekranie przez minutę lub dwie.

Brakujące pliki wrócą, gdy Dropbox odświeży swoją listę. Może być konieczne ponowne pobranie plików.

Dropbox może zmienić te nazwy w swojej aplikacji.

## Jeśli nadal nie działa

- Wyloguj się z aplikacji Dropbox i zaloguj ponownie.
- W Plikach wybierz **Plik › Dodaj lokalizację…** i ponownie wskaż folder Dropbox.
- Otwórz ten sam plik w aplikacji Pliki firmy Apple na iPhonie. Jeśli tam też się nie otwiera, problem leży po stronie Dropbox. Jeśli się otwiera, [skontaktuj się z nami](expanseos://guide/contact-support) i dołącz treść komunikatu.

::: more
Zobacz też: [iCloud Drive, Dropbox i inne chmury](expanseos://guide/cloud-storage)
:::
