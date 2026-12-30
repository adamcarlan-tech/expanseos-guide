---
title: iPhone-Mitteilungen auf dem Monitor
summary: Mit Apples App „Kurzbefehle“ Nachrichten, Codes und Mitteilungen auf dem Schreibtisch zeigen.
tags: [Mitteilungen, Benachrichtigungen, Nachrichten, SMS, iMessage, Bestätigungscode, Zwei-Faktor, 2FA, Kurzbefehle, Shortcuts, Automation, WhatsApp, Auf Monitor anzeigen]
apps: [com.pocketdesktop.system]
---

ExpanseOS kann die Mitteilungen deines iPhones zeigen, etwa neue Nachrichten und Anmeldecodes. Dafür richtest du einmal eine Automation in Apples App „Kurzbefehle“ ein. Du brauchst iOS 27 oder neuer.

## Nachrichten einrichten

1. Öffne auf dem Monitor die [Einstellungen für Mitteilungen](expanseos://settings/notifications). Klicke unter **iPhone-Apps** auf **Anleitung**. **Video ansehen** zeigt die Schritte.
2. Klicke auf **Kurzbefehl laden**. Tippe auf deinem iPhone auf **Kurzbefehl hinzufügen**.
3. Gehe in „Kurzbefehle“ zurück zur **Mediathek** und tippe auf **Automation**.
4. Aktiviere den Schalter für die neue Automation.

Wenn „Kurzbefehle“ fragt, ob der Kurzbefehl auf „Nachrichten“ zugreifen darf, tippe auf **Immer erlauben**.

## Eine andere App einrichten

Lege für jede App eine eigene Automation an.

1. Öffne in „Kurzbefehle“ auf deinem iPhone **Automation** und tippe auf die Taste zum Hinzufügen.
2. Wähle **Mitteilung** und dann eine App.
3. Aktiviere **Sofort ausführen** und tippe dann auf **Weiter**.
4. Wähle **Neue leere Automation**.
5. Füge die Aktion **Auf Monitor anzeigen** hinzu.
6. Setze **App**, **Titel**, **Text**, **Absender** und **Empfänger** auf die passenden Werte der Mitteilung.
7. Tippe auf **Fertig**.

Die App erscheint nach ihrer ersten Mitteilung unter **iPhone-Apps**. Klicke dort darauf, um das Aussehen ihrer Mitteilungen zu ändern oder sie auszuschalten.

## Mitteilung lesen und öffnen

Klicke auf eine Mitteilung, um sie aufzuklappen und den ganzen Text zu lesen. **Kopieren** kopiert den Text. „**In** [Name der App] **öffnen**“ öffnet die App.

- Wenn du denselben Dienst als Web-App in ExpanseOS installiert hast, wird diese auf dem Monitor geöffnet. Sonst öffnet sich die App auf deinem iPhone, und der Monitor zeigt den iPhone-Bildschirm, bis du zu ExpanseOS zurückkehrst.
- Mit dem fertigen Kurzbefehl für „Nachrichten“ öffnet sich eine SMS in ihrer eigenen Unterhaltung. Wenn ExpanseOS den Absender nachschlagen muss, fragt dein iPhone einmal nach Zugriff auf deine Kontakte.
- Solange derselbe Dienst in ExpanseOS geöffnet ist und Mitteilungen senden darf, siehst du nur seine eigene Mitteilung, keine zweite Kopie vom iPhone.

Bei anderen Apps als „Nachrichten“ gibt iOS nur die ersten 256 Zeichen weiter. Öffne die App, um den Rest zu lesen.

## Anmeldecode verwenden

Eine Mitteilung mit Code hat eine Taste **Ausfüllen**, wenn auf einer Webseite ein Codefeld ausgewählt ist. Sonst hat sie **Code kopieren**. Die Mitteilung wird nach 3 Minuten entfernt.

## Wenn auf dem Monitor nichts erscheint

- Prüfe, ob die Automation in „Kurzbefehle“ aktiviert und auf **Sofort ausführen** gestellt ist.
- Prüfe, ob die Felder von **Auf Monitor anzeigen** ausgefüllt sind.
- Prüfe in den [Einstellungen für Mitteilungen](expanseos://settings/notifications), ob **Ruhe** ausgeschaltet ist und die App nicht deaktiviert wurde.
- Lass deinen Schreibtisch auf dem Monitor. Mitteilungen, die ankommen, während er nicht dort ist, werden nicht nachträglich angezeigt.

ExpanseOS sichert keine iPhone-Mitteilungen. Sie sind weg, wenn die App geschlossen wird.
