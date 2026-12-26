# ExpanseOS User Guide

The articles shown in the User Guide app in ExpanseOS. A push to `main` publishes them
to the guide's website, where the app downloads them, so a change reaches people without an app update.

This repository is private, but everything in `content/` on `main` becomes public. Never put email addresses, personal
details, support tickets or unannounced plans in an article. Unfinished articles stay on a branch.

## Change an article

1. Edit `content/en/articles/<id>.md`.
2. Run `python3 tools/build.py --check`.
3. Commit, and push to `main` to publish.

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
