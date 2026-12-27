---
title: iPhoneの制限
summary: iPhoneとiOSによる制限と、代わりにできること。
tags: [制限, できないこと, 2画面, デュアルモニター, 拡張表示, 16:9, ウルトラワイド, Google Drive, OneDrive, Appleのメモ, Chromecast, DisplayLink]
---

ExpanseOSは、iOSがすべてのAppに定めているルールの範囲で動作します。よくお問い合わせのある制限をまとめます。

## ディスプレイ

- **ディスプレイは一度に1台。** iOSがAppに提供する外部ディスプレイは1台です。出力が2つあるドックでは、両方に同じ映像が表示されます。
- **映像は16:9。** 横に長いディスプレイでは引き伸ばされます。[形状を補正](expanseos://guide/picture-dim-flickers-or-wrong-size)できます。
- **LightningポートのiPhoneは1080p。**
- **スタンバイ不可。** Appは映像を黒くできますが、ディスプレイの電源は切れません。
- **ChromecastとDisplayLinkドックは使えません。** ケーブルかAirPlayを使ってください。

## iPhoneのApp

- iOSでは、ExpanseOSのウインドウに[iPhoneのほかのApp](expanseos://guide/iphone-apps-on-the-monitor)を表示できません。
- iPhoneのほかのAppが前面に来ると、ExpanseOSに戻るまで、iOSはiPhoneの画面をディスプレイに表示します。

## マウス、キーボード、サウンド

- マウスにはAssistiveTouchが必要です。
- AssistiveTouchボタンがある場所では、右クリックが普通のクリックになります。
- **⌘Q**（Win+Q）はiPhoneのホーム画面に移動します。**⌥Q**（Alt+Q）を使ってください。
- HDMI接続では、音量はディスプレイで変更します。

## ファイル、メモ、パスワード

- Google DriveとOneDriveのAppは、ほかのAppにフォルダを開かせません。[Web](expanseos://app/com.pocketdesktop.web)で使ってください。
- AppはAppleのメモを読み取れません。代わりにWebで[icloud.com/notes](https://www.icloud.com/notes)を開いてください。
- Appleの“パスワード”から読み込んだパスワードはコピーです。その後“パスワード”で行った変更は、ExpanseOSには反映されません。

## 通知

- iPhoneの通知には、iOS 27と[ショートカットでの一度だけの設定](expanseos://guide/iphone-notifications)が必要です。
- メッセージ以外のAppでは、iOSが渡すのは最初の256文字だけです。
