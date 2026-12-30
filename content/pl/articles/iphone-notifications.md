---
title: Powiadomienia iPhone’a na monitorze
summary: Wiadomości, kody logowania i inne powiadomienia na pulpicie dzięki aplikacji Skróty firmy Apple.
tags: [powiadomienia, Wiadomości, SMS, kod weryfikacyjny, dwuskładnikowe, 2FA, Skróty, automatyzacja, WhatsApp, Pokaż na monitorze]
apps: [com.pocketdesktop.system]
---

ExpanseOS może pokazywać powiadomienia z iPhone’a, np. nowe wiadomości i kody logowania. Korzysta z automatyzacji w aplikacji Skróty firmy Apple, którą konfigurujesz raz. Potrzebujesz iOS 27 lub nowszego.

## Skonfiguruj Wiadomości

1. Na monitorze otwórz [ustawienia Powiadomień](expanseos://settings/notifications). W sekcji **Aplikacje iPhone’a** kliknij **Jak skonfigurować**. **Obejrzyj film** pokazuje kolejne kroki.
2. Kliknij **Pobierz skrót**. Na iPhonie stuknij **Dodaj skrót**.
3. W aplikacji Skróty wróć do ekranu **Biblioteka** i stuknij **Automatyzacja**.
4. Włącz przełącznik nowej automatyzacji.

Jeśli Skróty zapytają o dostęp skrótu do Wiadomości, stuknij **Zawsze pozwalaj**.

## Skonfiguruj inną aplikację

Utwórz osobną automatyzację dla każdej aplikacji.

1. W aplikacji Skróty na iPhonie otwórz **Automatyzacja** i stuknij przycisk dodawania.
2. Wybierz **Powiadomienie**, a potem jedną aplikację.
3. Włącz **Uruchom od razu**, a potem stuknij **Dalej**.
4. Wybierz **Nowa pusta automatyzacja**.
5. Dodaj działanie **Pokaż na monitorze**.
6. W polach **Aplikacja**, **Tytuł**, **Treść**, **Nadawca** i **Odbiorcy** ustaw odpowiadające im wartości z powiadomienia.
7. Stuknij **Gotowe**.

Aplikacja pojawi się w sekcji **Aplikacje iPhone’a** po pierwszym powiadomieniu. Kliknij ją tam, aby zmienić wygląd jej powiadomień lub je wyłączyć.

## Czytanie i otwieranie powiadomień

Kliknij powiadomienie, aby je rozwinąć i przeczytać całą treść. **Kopiuj** kopiuje tekst. **Otwórz w** z nazwą aplikacji otwiera tę aplikację.

- Jeśli masz w ExpanseOS tę samą usługę jako aplikację internetową, otworzy się ona na monitorze. W przeciwnym razie aplikacja otworzy się na iPhonie, a monitor pokaże ekran iPhone’a, dopóki nie wrócisz do ExpanseOS.
- Z gotowym skrótem do Wiadomości SMS otwiera się we własnej rozmowie. Jeśli ExpanseOS musi wyszukać nadawcę, iPhone raz poprosi o dostęp do kontaktów.
- Gdy ta sama usługa jest otwarta w ExpanseOS i może wysyłać powiadomienia, widzisz tylko jej powiadomienie, bez drugiej kopii z iPhone’a.

W aplikacjach innych niż Wiadomości iOS przekazuje tylko pierwsze 256 znaków. Otwórz aplikację, aby przeczytać resztę.

## Kody logowania

Powiadomienie z kodem ma przycisk **Wypełnij**, gdy na stronie jest zaznaczone pole kodu. W przeciwnym razie ma **Kopiuj kod**. Powiadomienie znika po 3 minutach.

## Jeśli na monitorze nic się nie pojawia

- Sprawdź, czy automatyzacja jest włączona w Skrótach i ustawiona na **Uruchom od razu**.
- Sprawdź, czy pola działania **Pokaż na monitorze** są wypełnione.
- W [ustawieniach Powiadomień](expanseos://settings/notifications) sprawdź, czy tryb **Cisza** jest wyłączony, a aplikacja nie jest wyłączona.
- Pulpit musi być na monitorze. Powiadomienia, które przyjdą, gdy go tam nie ma, nie zostaną później pokazane.

ExpanseOS nie zapisuje powiadomień iPhone’a. Znikają po jego zamknięciu.
