---
title: Notifiche dell’iPhone sul monitor
summary: Usa l’app Comandi Rapidi di Apple per mostrare sulla scrivania messaggi, codici di accesso e altre notifiche.
tags: [notifiche, Messaggi, SMS, codice di verifica, due fattori, 2FA, Comandi Rapidi, automazione, WhatsApp, Mostra sul monitor]
apps: [com.pocketdesktop.system]
---

ExpanseOS può mostrare le notifiche che riceve l’iPhone, come nuovi messaggi e codici di accesso. Usa un’automazione dell’app Comandi Rapidi di Apple che configuri una volta sola. Serve iOS 27 o successivo.

## Configura Messaggi

1. Sul monitor, apri le [impostazioni di Notifiche](expanseos://settings/notifications). In **App per iPhone**, fai clic su **Come configurare**. **Guarda video** mostra i passaggi.
2. Fai clic su **Ottieni comando**. Sull’iPhone, tocca **Aggiungi comando rapido**.
3. In Comandi Rapidi, torna a **Libreria** e tocca **Automazione**.
4. Attiva l’interruttore della nuova automazione.

Se Comandi Rapidi chiede di consentire al comando di accedere a Messaggi, tocca **Consenti sempre**.

## Configura un’altra app

Crea un’automazione per ciascuna app.

1. In Comandi Rapidi sull’iPhone, apri **Automazione** e tocca il pulsante per aggiungere.
2. Scegli **Notifica**, poi scegli un’app.
3. Attiva **Esegui immediatamente**, poi tocca **Avanti**.
4. Scegli **Nuova automazione vuota**.
5. Aggiungi l’azione **Mostra sul monitor**.
6. Imposta **App**, **Titolo**, **Corpo**, **Mittente** e **Destinatari** sui valori corrispondenti della notifica.
7. Tocca **Fine**.

L’app compare in **App per iPhone** dopo la prima notifica. Fai clic lì per cambiare l’aspetto delle sue notifiche o disattivarle.

## Leggi e apri una notifica

Fai clic su una notifica per espanderla e leggere tutto il testo. **Copia** copia il testo. **Apri in** seguito dal nome dell’app apre l’app.

- Se hai installato lo stesso servizio come app web in ExpanseOS, si apre quella sul monitor. Altrimenti l’app si apre sull’iPhone e il monitor mostra lo schermo dell’iPhone finché non torni a ExpanseOS.
- Con il comando pronto per Messaggi, un SMS si apre nella sua conversazione. Se ExpanseOS deve cercare il mittente, l’iPhone ti chiede una volta l’accesso ai contatti.
- Se lo stesso servizio è aperto in ExpanseOS e può inviare notifiche, vedi solo la sua notifica, non una seconda copia dall’iPhone.

Per le app diverse da Messaggi, iOS trasmette solo i primi 256 caratteri. Apri l’app per leggere il resto.

## Usa un codice di accesso

Una notifica con un codice ha il pulsante **Inserisci** quando in una pagina web è selezionato il campo del codice. Altrimenti ha **Copia codice**. La notifica viene rimossa dopo 3 minuti.

## Se sul monitor non compare nulla

- Controlla che l’automazione sia attiva in Comandi Rapidi e impostata su **Esegui immediatamente**.
- Controlla che i campi di **Mostra sul monitor** siano compilati.
- Nelle [impostazioni di Notifiche](expanseos://settings/notifications), controlla che **Silenzio** sia disattivato e che l’app non sia disattivata.
- Tieni la scrivania sul monitor. Le notifiche arrivate quando non c’è non vengono mostrate dopo.

ExpanseOS non salva le notifiche dell’iPhone. Spariscono quando si chiude.
