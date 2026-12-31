---
title: Dropbox文件缺失或无法打开
summary: 打开Dropbox App刷新文件，或清除其缓存。
tags: [Dropbox, 云盘, 文件, 缺失, 消失, 下载, 缓存, 同步]
---

打开Dropbox文件时，你可能会看到以下信息，同时该文件可能从列表中消失：

> 无法下载“photo.png”，因为其云服务找不到它。打开该服务的App可能会刷新此文件夹。

**这不会将文件从Dropbox中删除**。ExpanseOS通过iPhone上的Dropbox App获取你的文件。当该App保存的文件列表过期时，就可能出现这条信息。

## 解决方法

1. 在iPhone上打开Dropbox App，检查文件是否还在。如果不在，请到dropbox.com的已删除文件中查找。
2. 回到ExpanseOS，再次打开该文件。

如果没有效果，请清除Dropbox App的缓存：

1. 如果你在iPhone上更改过Dropbox文件，请先等它们上传完毕。
2. 在Dropbox App中轻点“**Personal**”，然后轻点设置齿轮。
3. 轻点“**Native Files.app integration**”，然后轻点“**清除缓存**”。
4. 在ExpanseOS中打开“[文件](expanseos://app/com.pocketdesktop.files)”，前往文件原来所在的Dropbox文件夹，并让它在屏幕上停留一两分钟。

Dropbox刷新列表后，缺失的文件会重新出现。你可能需要重新下载文件。

Dropbox可能会在其App中更改这些名称。

## 如果仍然无效

- 退出登录Dropbox App，然后重新登录。
- 在“文件”中选取“**文件 › 添加位置…**”，重新选取Dropbox文件夹。
- 在iPhone上用Apple的“文件”App打开同一文件。如果那里也打不开，问题出在Dropbox。如果能打开，请[联系我们](expanseos://guide/contact-support)，并附上你看到的信息。

::: more
另请参阅：[云储存](expanseos://guide/cloud-storage)
:::
