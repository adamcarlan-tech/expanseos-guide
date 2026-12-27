---
title: iPhone limitations
summary: Limits that come from iPhone and iOS, and what you can do instead.
tags: [limits, limitations, two monitors, dual monitor, extend, 16:9, ultrawide, Google Drive, OneDrive, Apple Notes, Chromecast, DisplayLink]
---

ExpanseOS works within the rules iOS sets for every app. These are the limits people ask about most.

## Displays

- **One display at a time.** iOS gives apps one external display. A dock with two outputs shows the same picture on both.
- **16:9 picture.** Wider monitors stretch it. You can [correct the shape](expanseos://guide/picture-dim-flickers-or-wrong-size).
- **1080p on iPhones with a Lightning port.**
- **No standby.** An app can turn the picture black, but it can't switch the monitor off.
- **No Chromecast or DisplayLink docks.** Use a cable or AirPlay.

## iPhone apps

- iOS doesn't let ExpanseOS show [other iPhone apps](expanseos://guide/iphone-apps-on-the-monitor) in its windows.
- When another iPhone app comes to the front, iOS shows the iPhone's screen on the monitor until you return to ExpanseOS.

## Mouse, keyboard and sound

- A mouse needs AssistiveTouch.
- Right-click acts like a normal click in the spot where the AssistiveTouch button sits.
- **⌘Q** (Win+Q) goes to the iPhone's Home Screen. Use **⌥Q** (Alt+Q).
- Over HDMI, you change the volume on the display.

## Files, notes and passwords

- The Google Drive and OneDrive apps don't let other apps open their folders. Use them in [Web](expanseos://app/com.pocketdesktop.web).
- Apps can't read Apple Notes. Open [icloud.com/notes](https://www.icloud.com/notes) in Web instead.
- Passwords you import from Apple Passwords are a copy. Later changes in Apple Passwords don't appear in ExpanseOS.

## Notifications

- iPhone notifications need iOS 27 and a [one-time setup in Shortcuts](expanseos://guide/iphone-notifications).
- For apps other than Messages, iOS passes on only the first 256 characters.
