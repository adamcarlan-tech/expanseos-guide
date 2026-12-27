---
title: Collegati a un computer con Terminale
summary: Accedi al tuo computer Mac, PC o Linux e digita comandi.
tags: [terminale, SSH, riga di comando, login remoto, accesso remoto, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, server, chiave]
app: com.pocketdesktop.terminal
---

Terminale si collega a un computer tuo tramite SSH, un modo standard per accedere e digitare comandi a distanza. I comandi vengono eseguiti su quel computer, non sull’iPhone.

## Prepara il computer

Per un Mac:

1. Sul Mac, apri **Impostazioni di Sistema › Generali › Condivisione**.
2. Attiva **Login remoto**.
3. Annota il nome utente e l’indirizzo indicati.

Per Linux o Windows, apri [Terminale](expanseos://app/com.pocketdesktop.terminal) e scegli la guida di configurazione nel menu **Connessioni**.

## Collegati

1. In Terminale, fai clic su **Aggiungi computer…** (**⌘N**, Win+N).
2. Inserisci l’indirizzo e il tuo nome utente su quel computer.
3. Collegati e accedi con la password di quel computer.

Il computer deve essere attivo e sulla stessa rete dell’iPhone. Per collegarti da un altro luogo, scegli **Connessioni › Collegati da ovunque** per vedere i passaggi.

## Accedi senza password

Usa una chiave. Apri le impostazioni di Terminale, scegli **Chiavi** e creane una, poi scegli **Aggiungi a un computer…**. La parte privata della chiave resta sull’iPhone.

## Mantieni i programmi in esecuzione

L’iPhone chiude le connessioni quando si blocca. Per mantenere i programmi in esecuzione sul computer, attiva **Mantieni le sessioni sul computer**. Serve un programma gratuito chiamato tmux sul computer. Se manca, scegli **Installa tmux…** nel menu **⋯** di quel computer mentre sei collegato.

## Usa Terminale sull’iPhone

Quando non è collegato un display, apri ExpanseOS sull’iPhone per aprire una sessione sul suo schermo. Aggiungi prima i computer dal monitor.

::: more
Per vedere e controllare l’intera scrivania di un computer, consulta [Controlla un altro computer](expanseos://guide/remote-desktop).
:::
