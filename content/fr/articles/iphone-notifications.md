---
title: Notifications de l’iPhone sur le moniteur
summary: Afficher messages, codes de connexion et autres notifications sur votre bureau avec l’app Raccourcis d’Apple.
tags: [notifications, Messages, SMS, textos, code de vérification, double authentification, 2FA, Raccourcis, automatisation, WhatsApp, Afficher sur le moniteur]
apps: [com.pocketdesktop.system]
---

ExpanseOS peut afficher les notifications que reçoit votre iPhone, comme les nouveaux messages et les codes de connexion. Il utilise pour cela une automatisation de l’app Raccourcis d’Apple, à configurer une seule fois. Il vous faut iOS 27 ou ultérieur.

## Configurer Messages

1. Sur le moniteur, ouvrez les [réglages Notifications](expanseos://settings/notifications). Sous **Apps iPhone**, cliquez sur **Comment configurer**. **Voir la vidéo** montre les étapes.
2. Cliquez sur **Obtenir le raccourci**. Sur votre iPhone, touchez **Ajouter ce raccourci**.
3. Dans Raccourcis, revenez à **Bibliothèque** et touchez **Automatisation**.
4. Activez l’interrupteur de la nouvelle automatisation.

Si Raccourcis demande d’autoriser le raccourci à accéder à Messages, touchez **Toujours autoriser**.

## Configurer une autre app

Créez une automatisation par app.

1. Dans Raccourcis sur votre iPhone, ouvrez **Automatisation** et touchez le bouton d’ajout.
2. Choisissez **Notification**, puis une seule app.
3. Activez **Exécuter immédiatement**, puis touchez **Suivant**.
4. Choisissez **Nouvelle automatisation vide**.
5. Ajoutez l’action **Afficher sur le moniteur**.
6. Attribuez à **App**, **Titre**, **Corps**, **Expéditeur** et **Destinataires** les valeurs correspondantes de la notification.
7. Touchez **Terminé**.

L’app apparaît ensuite sous **Apps iPhone** après sa première notification. Cliquez dessus à cet endroit pour changer l’apparence de ses notifications ou les désactiver.

## Lire et ouvrir une notification

Cliquez sur une notification pour la déplier et lire tout son texte. **Copier** copie le texte. **Ouvrir dans** suivi du nom de l’app ouvre l’app.

- Si vous avez installé le même service comme app web dans ExpanseOS, c’est elle qui s’ouvre sur le moniteur. Sinon, l’app s’ouvre sur votre iPhone, et le moniteur affiche l’écran de l’iPhone jusqu’à ce que vous reveniez à ExpanseOS.
- Avec le raccourci Messages prêt à l’emploi, un message s’ouvre dans sa propre conversation. Si ExpanseOS doit rechercher l’expéditeur, votre iPhone demande une fois l’accès à vos contacts.
- Tant que le même service est ouvert dans ExpanseOS et autorisé à envoyer des notifications, vous ne voyez que sa propre notification, sans doublon venant de l’iPhone.

Pour les apps autres que Messages, iOS ne transmet que les 256 premiers caractères. Ouvrez l’app pour lire la suite.

## Utiliser un code de connexion

Une notification contenant un code a un bouton **Remplir** quand un champ de code est sélectionné sur une page web. Sinon, elle a **Copier le code**. La notification disparaît au bout de 3 minutes.

## Si rien ne s’affiche sur le moniteur

- Vérifiez que l’automatisation est activée dans Raccourcis et réglée sur **Exécuter immédiatement**.
- Vérifiez que les champs d’**Afficher sur le moniteur** sont remplis.
- Dans les [réglages Notifications](expanseos://settings/notifications), vérifiez que **Silence** est désactivé et que l’app n’est pas désactivée.
- Gardez votre bureau sur le moniteur. Les notifications arrivées quand il n’y est pas ne sont pas affichées ensuite.

ExpanseOS n’enregistre pas les notifications de l’iPhone. Elles disparaissent à sa fermeture.
