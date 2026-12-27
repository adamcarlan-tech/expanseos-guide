---
title: Connect to a computer with Terminal
summary: Sign in to your own Mac, PC or Linux computer and type commands there.
tags: [terminal, SSH, command line, remote login, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, server, key]
app: com.pocketdesktop.terminal
---

Terminal connects to a computer you own over SSH, a standard way to sign in and type commands from somewhere else. The commands run on that computer, not on your iPhone.

## Prepare the computer

For a Mac:

1. On the Mac, open **System Settings › General › Sharing**.
2. Turn on **Remote Login**.
3. Note the user name and address it shows.

For Linux or Windows, open [Terminal](expanseos://app/com.pocketdesktop.terminal) and choose the setup guide in the **Connections** menu.

## Connect

1. In Terminal, click **Add Computer…** (**⌘N**, Win+N).
2. Enter the address and your user name on that computer.
3. Connect, and sign in with your password for that computer.

The computer must be awake and on the same network as your iPhone. To connect from somewhere else, choose **Connections › Connect from anywhere** for the steps.

## Sign in without a password

Use a key instead. Open Terminal's settings, choose **Keys** and create one, then choose **Add to a Computer…**. The private part of the key stays on your iPhone.

## Keep programs running

Your iPhone closes connections when it locks. To keep your programs running on the computer, turn on **Keep sessions on the computer**. This needs a free program called tmux there. If it's missing, choose **Install tmux…** in that computer's **⋯** menu while you're connected.

## Use Terminal on your iPhone

When no display is connected, open ExpanseOS on your iPhone to open a session on its own screen. Add your computers on the monitor first.

::: more
To see and control the whole desktop of a computer instead, see [Control another computer](expanseos://guide/remote-desktop).
:::
