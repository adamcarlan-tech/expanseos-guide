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
  `apps` lists more apps whose Help menu finds a shared article, written like `tags`: `apps: [com.pocketdesktop.calendar]`.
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

### Layouts

A line `::: kind words` opens a layout and a line `:::` closes it. Layouts cannot stand inside each other.

| Layout | What it does |
|---|---|
| `::: cards 3 globe folder` | A list as cards. The bold start of an item is the card's title; a link there makes the whole card a link. The number is how many stand in a row (2 without it). |
| `::: columns display keyboard` | Side by side; every heading starts a column. |
| `::: beside` | The picture stands at the right with the text around it. |
| `::: flow iphone display` | A list as tiles joined by arrows. |
| `::: more` | What to read next, under a line at the end. |
| `::: hero`, `::: topics` | The first page's header (its two pictures: the desktop and the iPhone), and a tile for every section. |

The words after the kind are [SF Symbols](https://developer.apple.com/sf-symbols/), one per card, column or tile, in order.
A word that starts with `com.` shows that app's icon. The icons of sections and articles are in `content/guide.json`.

## Languages

Each language has its own folder in `content/`, with the same files as `en`.

A translation has the same headings, lists, layouts, links and pictures as the English article; `tools/build.py` compares them.
When an English article changes, change it in every language in the same commit.
