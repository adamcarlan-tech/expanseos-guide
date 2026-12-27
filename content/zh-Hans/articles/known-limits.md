---
title: iPhone的限制
summary: 来自iPhone和iOS的限制，以及替代做法。
tags: [限制, 双显示器, 两个屏幕, 扩展屏, 16:9, 超宽屏, Google Drive, OneDrive, Apple备忘录, Chromecast, DisplayLink]
---

ExpanseOS在iOS为每个App设定的规则范围内运行。以下是大家问得最多的限制。

## 显示器

- **一次一台显示器**。iOS只给App一台外接显示器。带两个输出口的扩展坞会在两台上显示相同画面。
- **16:9画面**。更宽的显示器会将其拉伸。你可以[校正形状](expanseos://guide/picture-dim-flickers-or-wrong-size)。
- **带Lightning端口的iPhone最高1080p**。
- **没有待机**。App可以让画面变黑，但无法关闭显示器。
- **无法使用Chromecast或DisplayLink扩展坞**。请使用线缆或AirPlay。

## iPhone App

- iOS不允许ExpanseOS在其窗口中显示[其他iPhone App](expanseos://guide/iphone-apps-on-the-monitor)。
- 当其他iPhone App来到前面时，iOS会在显示器上显示iPhone的屏幕，直到你返回ExpanseOS。

## 鼠标、键盘和声音

- 鼠标需要辅助触控。
- 在辅助触控按钮所在位置，右键点按的效果与普通点按相同。
- **⌘Q**（Win+Q）会前往iPhone的主屏幕。请使用 **⌥Q**（Alt+Q）。
- 通过HDMI连接时，需在显示器上调节音量。

## 文件、备忘录和密码

- Google Drive和OneDrive的App不允许其他App打开其文件夹。请在“[网页](expanseos://app/com.pocketdesktop.web)”中使用。
- App无法读取Apple备忘录。请改在“网页”中打开[icloud.com/notes](https://www.icloud.com/notes)。
- 从Apple“密码”导入的密码是副本。之后在Apple“密码”中所做的更改不会出现在ExpanseOS中。

## 通知

- iPhone通知需要iOS 27，并需[在“快捷指令”中设置一次](expanseos://guide/iphone-notifications)。
- 对于“信息”以外的App，iOS只传递前256个字符。
