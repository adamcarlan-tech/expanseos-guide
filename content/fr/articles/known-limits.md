---
title: Limites de l’iPhone
summary: Les limites qui viennent de l’iPhone et d’iOS, et ce que vous pouvez faire à la place.
tags: [limites, restrictions, deux moniteurs, double écran, étendre, 16:9, ultralarge, Google Drive, OneDrive, Notes d’Apple, Chromecast, DisplayLink]
---

ExpanseOS respecte les règles qu’iOS impose à toutes les apps. Voici les limites sur lesquelles on nous interroge le plus.

## Écrans

- **Un seul écran à la fois.** iOS donne aux apps un seul écran externe. Un dock à deux sorties affiche la même image sur les deux.
- **Image en 16:9.** Les moniteurs plus larges l’étirent. Vous pouvez [corriger la forme](expanseos://guide/picture-dim-flickers-or-wrong-size).
- **1080p sur les iPhone avec port Lightning.**
- **Pas de mode veille.** Une app peut rendre l’image noire, mais pas éteindre le moniteur.
- **Ni Chromecast ni dock DisplayLink.** Utilisez un câble ou AirPlay.

## Apps iPhone

- iOS ne permet pas à ExpanseOS d’afficher les [autres apps de l’iPhone](expanseos://guide/iphone-apps-on-the-monitor) dans ses fenêtres.
- Quand une autre app de l’iPhone passe au premier plan, iOS affiche l’écran de l’iPhone sur le moniteur jusqu’à ce que vous reveniez à ExpanseOS.

## Souris, clavier et son

- Une souris exige AssistiveTouch.
- Le clic droit agit comme un clic normal là où se trouve le bouton AssistiveTouch.
- **⌘Q** (Win+Q) mène à l’écran d’accueil de l’iPhone. Utilisez **⌥Q** (Alt+Q).
- En HDMI, le volume se règle sur l’écran.

## Fichiers, notes et mots de passe

- Les apps Google Drive et OneDrive ne laissent pas les autres apps ouvrir leurs dossiers. Utilisez-les dans [Web](expanseos://app/com.pocketdesktop.web).
- Les apps ne peuvent pas lire les Notes d’Apple. Ouvrez plutôt [icloud.com/notes](https://www.icloud.com/notes) dans Web.
- Les mots de passe importés de l’app Mots de passe d’Apple sont une copie. Les changements ultérieurs n’apparaissent pas dans ExpanseOS.

## Notifications

- Les notifications de l’iPhone exigent iOS 27 et une [configuration unique dans Raccourcis](expanseos://guide/iphone-notifications).
- Pour les apps autres que Messages, iOS ne transmet que les 256 premiers caractères.
