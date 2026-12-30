---
title: See iPhone notifications on the monitor
summary: Use Apple's Shortcuts app to show messages, sign-in codes and other notifications on your desktop.
tags: [notifications, Messages, texts, verification code, two-factor, 2FA, Shortcuts, automation, WhatsApp, Show on Monitor]
apps: [com.pocketdesktop.system]
---

ExpanseOS can show the notifications your iPhone gets, such as new messages and sign-in codes. It uses an automation in Apple's Shortcuts app that you set up once. You need iOS 27 or later.

## Set up Messages

1. On the monitor, open [Notifications settings](expanseos://settings/notifications). Under **iPhone Apps**, click **How to Set Up**. **Watch Video** shows the steps.
2. Click **Get Shortcut**. On your iPhone, tap **Add Shortcut**.
3. In Shortcuts, go back to **Library** and tap **Automation**.
4. Turn on the switch for the new automation.

If Shortcuts asks to let the shortcut access Messages, tap **Always Allow**.

## Set up another app

Make one automation for each app.

1. In Shortcuts on your iPhone, open **Automation** and tap the add button.
2. Choose **Notification**, then choose one app.
3. Turn on **Run Immediately**, then tap **Next**.
4. Choose **New Blank Automation**.
5. Add the **Show on Monitor** action.
6. Set **App**, **Title**, **Body**, **Sender** and **Recipients** to the notification's matching values.
7. Tap **Done**.

The app then appears under **iPhone Apps** after its first notification. Click it there to change how its notifications look or turn them off.

## Read and open a notification

Click a notification to expand it and read all of its text. **Copy** copies the text. **Open in** followed by the app's name opens the app.

- If you have installed the same service as a web app in ExpanseOS, that opens on the monitor. Otherwise the app opens on your iPhone, and the monitor shows the iPhone's screen until you return to ExpanseOS.
- With the ready-made Messages shortcut, a text opens in its own conversation. If ExpanseOS has to look up the sender, your iPhone asks once for access to your contacts.
- While the same service is open in ExpanseOS and allowed to send notifications, you see only its own notification, not a second copy from the iPhone.

For apps other than Messages, iOS passes on only the first 256 characters. Open the app to read the rest.

## Use a sign-in code

A notification with a code has a **Fill** button when a code field is selected on a web page. Otherwise it has **Copy Code**. The notification is removed after 3 minutes.

## If nothing shows on the monitor

- Check that the automation is turned on in Shortcuts and set to **Run Immediately**.
- Check that the fields of **Show on Monitor** are filled in.
- In [Notifications settings](expanseos://settings/notifications), check that **Quiet** is off and that the app isn't turned off.
- Keep your desktop on the monitor. Notifications that arrive while it isn't there are not shown later.

ExpanseOS doesn't save iPhone notifications. They are gone when it closes.
