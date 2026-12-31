---
title: Dropbox files are missing or won't open
summary: Open the Dropbox app to refresh its files, or clear its cache.
tags: [Dropbox, cloud, files, missing, disappeared, download, cache, sync]
---

You may see this message when you open a Dropbox file, and the file may disappear from the list:

> "photo.png" couldn't be downloaded because its cloud service can't find it. Opening the service's app may refresh this folder.

**This doesn't delete the file from Dropbox.** ExpanseOS gets your files through the Dropbox app on your iPhone. The message can appear when that app's saved file list is out of date.

## Fix it

1. On your iPhone, open the Dropbox app and check that the file is there. If it isn't, look in the deleted files on dropbox.com.
2. Go back to ExpanseOS and open the file again.

If that doesn't help, clear the Dropbox app's cache:

1. If you changed any Dropbox files on your iPhone, let them finish uploading first.
2. In the Dropbox app, tap **Personal**, then the settings gear.
3. Tap **Native Files.app integration**, then **Clear Cache**.
4. In ExpanseOS, open [Files](expanseos://app/com.pocketdesktop.files), go to the Dropbox folder your files were in and leave it on screen for a minute or two.

The missing files come back once Dropbox has refreshed its list. You may need to download files again.

Dropbox may change these names in its app.

## If it still doesn't work

- Sign out of the Dropbox app and sign in again.
- In Files, choose **File › Add Location…** and pick your Dropbox folder again.
- Open the same file in Apple's Files app on your iPhone. If it fails there too, the problem is with Dropbox. If it opens there, [contact us](expanseos://guide/contact-support) and include the message you see.

::: more
See also: [Cloud storage](expanseos://guide/cloud-storage)
:::
