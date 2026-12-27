---
title: Per Terminal verbinden
summary: Am eigenen Mac, PC oder Linux-Computer anmelden und dort Befehle eingeben.
tags: [Terminal, SSH, Befehlszeile, Kommandozeile, entfernte Anmeldung, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, Server, Schlüssel, Key]
app: com.pocketdesktop.terminal
---

Terminal verbindet sich per SSH mit einem Computer, der dir gehört. SSH ist ein Standard, um sich von anderswo anzumelden und Befehle einzugeben. Die Befehle laufen auf diesem Computer, nicht auf deinem iPhone.

## Computer vorbereiten

Beim Mac:

1. Öffne auf dem Mac **Systemeinstellungen › Allgemein › Teilen**.
2. Aktiviere **Entfernte Anmeldung**.
3. Notiere dir den Benutzernamen und die Adresse, die angezeigt werden.

Für Linux oder Windows öffne [Terminal](expanseos://app/com.pocketdesktop.terminal) und wähle im Menü **Verbindungen** die Einrichtungsanleitung.

## Verbinden

1. Klicke in Terminal auf **Computer hinzufügen …** (**⌘N**, Win+N).
2. Gib die Adresse und deinen Benutzernamen auf diesem Computer ein.
3. Verbinde dich und melde dich mit deinem Passwort für diesen Computer an.

Der Computer muss eingeschaltet und im selben Netzwerk wie dein iPhone sein. Um dich von anderswo zu verbinden, wähle **Verbindungen › Von überall verbinden** für die Schritte.

## Ohne Passwort anmelden

Verwende stattdessen einen Schlüssel. Öffne die Einstellungen von Terminal, wähle **Schlüssel** und erstelle einen, dann wähle **Zu einem Computer hinzufügen …**. Der private Teil des Schlüssels bleibt auf deinem iPhone.

## Programme weiterlaufen lassen

Dein iPhone trennt Verbindungen, wenn es gesperrt wird. Damit deine Programme auf dem Computer weiterlaufen, aktiviere **Sitzungen auf dem Computer behalten**. Dafür braucht es dort ein kostenloses Programm namens tmux. Wenn es fehlt, wähle während der Verbindung im Menü **⋯** dieses Computers **tmux installieren …**.

## Terminal auf dem iPhone verwenden

Wenn kein Display verbunden ist, öffne ExpanseOS auf deinem iPhone, um eine Sitzung auf seinem eigenen Bildschirm zu öffnen. Füge deine Computer zuerst auf dem Monitor hinzu.

::: more
Um stattdessen den ganzen Schreibtisch eines Computers zu sehen und zu steuern, siehe [Anderen Computer steuern](expanseos://guide/remote-desktop).
:::
