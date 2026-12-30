---
title: 备份和恢复
summary: 自动备份包含什么，以及如何在本机或新iPhone上恢复。
tags: [备份, 恢复, 还原, iCloud, 换新手机, 重新安装, 设置丢失, 备忘录, 迁移]
apps: [com.pocketdesktop.system]
---

每次使用结束后，如有更改，ExpanseOS会将你的设置、桌面和备忘录备份到iCloud。它保留最近5个备份。你需要在iPhone上登录iCloud。

有两样东西不在备份中：

::: cards 2 key folder
- **密码和登录状态**。恢复后需要重新登录网站。
- **其他文件**。如果ExpanseOS文件夹在iCloud云盘中，文件已经在那里。如果在本机iPhone上，删除App时它们也会被删除。若要移动该文件夹，请打开“[储存空间设置](expanseos://settings/storage)”，选取“**移到iCloud…**”。
:::

## 立即备份

1. 打开“[备份设置](expanseos://settings/backup)”。
2. 点按“**立即备份**”。

若要将备份保存到文件夹而不是iCloud，请在同一处点按“**更改…**”。

## 恢复备份

1. 打开“[备份设置](expanseos://settings/backup)”。
2. 在“**恢复**”下找到所需备份，点按“**恢复…**”。
3. 查看其包含的内容，然后点按“**恢复**”。
4. 关闭ExpanseOS再重新打开，即可完成。

ExpanseOS会先为iPhone上现有的内容保存一个备份，以便你退回。

## 换用新iPhone

登录同一个iCloud账户，安装并打开ExpanseOS。设置过程中会提供你最新的iCloud备份。选取“**恢复**”。

如果设置过程中没有提供（例如重新安装App之后），请完成设置，然后在“[备份设置](expanseos://settings/backup)”中恢复。你的备份仍在那里。
