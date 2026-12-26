# ExpanseOS User Guide

The articles shown in the User Guide app in ExpanseOS. The app downloads them from here, so a change on `main` reaches
people without an app update.

This repository is public. Never add email addresses, personal details, support tickets or unannounced plans.

## Change an article

1. Edit `content/en/articles/<id>.md`.
2. Run `python3 tools/build.py`. It checks everything and rebuilds `public/`, which is what the app reads.
3. Commit the article and `public/` together. Pushing to `main` publishes them.

To add an article, also list its id in `content/guide.json`. The order there is the order in the sidebar. An id never
changes once published, because links in the app point to it.

## Article format

    ---
    title: Connect a mouse
    summary: Turn on AssistiveTouch, then pair the mouse.
    tags: [mouse, pointer, AssistiveTouch]
    app: com.pocketdesktop.web
    minVersion: 0.6
    ---

    Text starts here.

- `title` and `summary` are required. `tags` are extra search words. `app` marks an article about one built-in app.
- `minVersion` hides the article from older versions of ExpanseOS.
- The body uses `##` and `###` headings, paragraphs, **bold**, *italic*, `code`, numbered and bulleted lists, simple
  tables, links and pictures. A paragraph starting with `>` is a note.
- Pictures live in `content/<language>/images/` and need a description: `![The Launcher](launcher.png)`.

| Link | Opens |
|---|---|
| `expanseos://guide/<id>` | Another article |
| `expanseos://settings/<pane>` | A System Settings pane |
| `expanseos://app/<app id>` | An app |
| `expanseos://launcher` | The Launcher |
| `https://…` | A website |

## Languages

Each language has its own folder in `content/`, with the same files as `en`.
