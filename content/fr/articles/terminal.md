---
title: Se connecter à un ordinateur avec Terminal
summary: Se connecter à votre Mac, PC ou ordinateur Linux et y taper des commandes.
tags: [terminal, SSH, ligne de commande, session à distance, tmux, Tailscale, Claude Code, Codex, Raspberry Pi, serveur, clé]
app: com.pocketdesktop.terminal
---

Terminal se connecte en SSH à un ordinateur qui vous appartient ; c’est un moyen standard d’ouvrir une session et de taper des commandes à distance. Les commandes s’exécutent sur cet ordinateur, pas sur votre iPhone.

## Préparer l’ordinateur

Pour un Mac :

1. Sur le Mac, ouvrez **Réglages Système › Général › Partage**.
2. Activez **Session à distance**.
3. Notez le nom d’utilisateur et l’adresse affichés.

Pour Linux ou Windows, ouvrez [Terminal](expanseos://app/com.pocketdesktop.terminal) et choisissez le guide de configuration dans le menu **Connexions**.

## Se connecter

1. Dans Terminal, cliquez sur **Ajouter un ordinateur…** (**⌘N**, Win+N).
2. Saisissez l’adresse et votre nom d’utilisateur sur cet ordinateur.
3. Connectez-vous avec votre mot de passe pour cet ordinateur.

L’ordinateur doit être allumé, éveillé et sur le même réseau que votre iPhone. Pour vous connecter d’ailleurs, choisissez **Connexions › Connectez-vous de n’importe où** pour voir la marche à suivre.

## Se connecter sans mot de passe

Utilisez plutôt une clé. Ouvrez les réglages de Terminal, choisissez **Clés** et créez-en une, puis choisissez **Ajouter à un ordinateur…**. La partie privée de la clé reste sur votre iPhone.

## Garder les programmes en cours

Votre iPhone ferme les connexions quand il se verrouille. Pour que vos programmes continuent de s’exécuter sur l’ordinateur, activez **Conserver les sessions sur l’ordinateur**. Cela demande un programme gratuit appelé tmux sur celui-ci. S’il manque, choisissez **Installer tmux…** dans le menu **⋯** de cet ordinateur pendant que vous êtes connecté.

## Utiliser Terminal sur votre iPhone

Quand aucun écran n’est connecté, ouvrez ExpanseOS sur votre iPhone pour ouvrir une session sur son propre écran. Ajoutez d’abord vos ordinateurs sur le moniteur.

::: more
Pour voir et contrôler plutôt tout le bureau d’un ordinateur, consultez [Contrôler un autre ordinateur](expanseos://guide/remote-desktop).
:::
