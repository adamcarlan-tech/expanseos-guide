---
title: Fichiers Dropbox introuvables
summary: Ouvrir l’app Dropbox pour actualiser ses fichiers, ou vider son cache.
tags: [Dropbox, cloud, fichiers, manquants, introuvables, disparus, télécharger, cache, synchronisation]
---

Vous pouvez voir ce message en ouvrant un fichier Dropbox, et le fichier peut disparaître de la liste :

> Impossible de télécharger « photo.png », car son service cloud ne le trouve pas. Ouvrir l’app du service peut actualiser ce dossier.

**Cela ne supprime pas le fichier de Dropbox.** ExpanseOS obtient vos fichiers par l’app Dropbox de votre iPhone. Le message peut apparaître quand la liste de fichiers enregistrée par cette app n’est pas à jour.

## Résoudre le problème

1. Sur votre iPhone, ouvrez l’app Dropbox et vérifiez que le fichier y est. Sinon, regardez dans les fichiers supprimés sur dropbox.com.
2. Revenez à ExpanseOS et rouvrez le fichier.

Si cela ne suffit pas, videz le cache de l’app Dropbox :

1. Si vous avez modifié des fichiers Dropbox sur votre iPhone, laissez-les d’abord finir de s’envoyer.
2. Dans l’app Dropbox, touchez **Personal**, puis la roue dentée des réglages.
3. Touchez **Native Files.app integration**, puis **Vider le cache**.
4. Dans ExpanseOS, ouvrez [Fichiers](expanseos://app/com.pocketdesktop.files), accédez au dossier Dropbox où se trouvaient vos fichiers et laissez-le affiché une minute ou deux.

Les fichiers manquants réapparaissent une fois que Dropbox a actualisé sa liste. Vous devrez peut-être télécharger de nouveau des fichiers.

Dropbox peut changer ces noms dans son app.

## Si cela ne fonctionne toujours pas

- Déconnectez-vous de l’app Dropbox puis reconnectez-vous.
- Dans Fichiers, choisissez **Fichier › Ajouter un emplacement…** et sélectionnez de nouveau votre dossier Dropbox.
- Ouvrez le même fichier dans l’app Fichiers d’Apple sur votre iPhone. S’il ne s’ouvre pas non plus, le problème vient de Dropbox. S’il s’ouvre, [contactez-nous](expanseos://guide/contact-support) en indiquant le message affiché.

::: more
Voir aussi : [Stockage cloud](expanseos://guide/cloud-storage)
:::
