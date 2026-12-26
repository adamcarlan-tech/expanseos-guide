#!/usr/bin/env python3
"""Checks the guide's content and builds what ExpanseOS downloads.

  python3 tools/build.py            check, then write public/
  python3 tools/build.py --check    check only; also fails if public/ is out of date

public/ is what the app reads, straight from GitHub (raw.githubusercontent.com). index.json names one file per
language with its SHA-256. <lang>.json holds every article in that language, so the app gets a complete, consistent guide in
one download. Pictures are in images/<lang>/ and are listed with their SHA-256.
"""
import hashlib, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT, DIST = ROOT / "content", ROOT / "public"
FORMAT = 1
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VERSION = re.compile(r"^\d+(\.\d+){0,2}$")
LINK = re.compile(r"(!?)\[((?:[^\[\]\\]|\\.)*)\]\(([^)\s]+)\)")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
PANES = {"display", "energy", "dateTime", "input", "sound", "desktopDock", "notifications", "privacy", "security",
         "storage", "backup"}
KEYS = {"title", "summary", "tags", "app", "minVersion"}
MAX_IMAGE = 1_500_000
errors = []


def fail(where, message):
    errors.append(f"{where}: {message}")


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit(f"{path.relative_to(ROOT)}: {error}")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def parse(path, where):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        fail(where, "needs front matter between two --- lines")
        return {}, text
    meta = {}
    for line in match[1].split("\n"):
        key, colon, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if not colon or key not in KEYS:
            fail(where, f"unknown front matter line: {line!r}")
            continue
        if key == "tags":
            meta[key] = [tag.strip() for tag in value.strip("[]").split(",") if tag.strip()]
        else:
            meta[key] = value[1:-1] if len(value) > 1 and value[0] == value[-1] == '"' else value
    return meta, match[2].strip() + "\n"


def check_link(where, target, slugs):
    if target.startswith("expanseos://guide/"):
        if target.removeprefix("expanseos://guide/") not in slugs:
            fail(where, f"links to a missing article: {target}")
    elif target.startswith("expanseos://settings/"):
        if target.removeprefix("expanseos://settings/") not in PANES:
            fail(where, f"unknown settings pane: {target}")
    elif not (target == "expanseos://launcher" or target.startswith("expanseos://app/")
              or target.startswith("pocket-files://location/") or target.startswith("https://")):
        fail(where, f"link type not allowed: {target}")


def build_language(folder, sections, slugs):
    lang = folder.name
    names = read_json(folder / "sections.json")
    for section in sections:
        if not names.get(section["id"]):
            fail(f"{lang}/sections.json", f"no name for {section['id']}")
    articles, images = [], {}
    for path in sorted((folder / "articles").glob("*.md")):
        if path.stem not in slugs:
            fail(f"{lang}/{path.name}", "not listed in content/guide.json")
    for section in sections:
        for slug in section["articles"]:
            path, where = folder / "articles" / f"{slug}.md", f"{lang}/{slug}"
            if not path.is_file():
                fail(where, "missing article file")
                continue
            meta, body = parse(path, where)
            for key in ("title", "summary"):
                if not meta.get(key):
                    fail(where, f"needs a {key}")
            if meta.get("minVersion") and not VERSION.match(meta["minVersion"]):
                fail(where, "minVersion must look like 0.6")
            if EMAIL.search(body) or EMAIL.search(" ".join(map(str, meta.values()))):
                fail(where, "contains an email address")
            if re.search(r"^# ", body, re.M):
                fail(where, "the title comes from the front matter; start headings at ##")
            for bang, label, target in LINK.findall(body):
                if not bang:
                    check_link(where, target, slugs)
                    continue
                if not label:
                    fail(where, f"picture needs a description: {target}")
                picture = folder / "images" / target
                if "/" in target or not picture.is_file():
                    fail(where, f"missing picture: images/{target}")
                    continue
                data = picture.read_bytes()
                if len(data) > MAX_IMAGE:
                    fail(where, f"picture over {MAX_IMAGE} bytes: {target}")
                images[target] = {"path": f"images/{lang}/{target}", "sha256": sha(data), "bytes": len(data)}
            articles.append({"id": slug, "section": section["id"], **meta, "body": body})
    return {"format": FORMAT, "language": lang, "articles": articles, "images": dict(sorted(images.items())),
            "sections": [{"id": s["id"], "title": names.get(s["id"], "")} for s in sections]}


def main():
    sections = read_json(CONTENT / "guide.json")["sections"]
    listed = [slug for section in sections for slug in section["articles"]]
    slugs = set(listed)
    for slug in slugs:
        if not SLUG.match(slug):
            fail("guide.json", f"bad article id: {slug}")
        if listed.count(slug) > 1:
            fail("guide.json", f"listed twice: {slug}")
    outputs, languages = {}, {}
    for folder in sorted(p for p in CONTENT.iterdir() if p.is_dir()):
        data = (json.dumps(build_language(folder, sections, slugs), ensure_ascii=False, indent=1) + "\n").encode()
        outputs[f"{folder.name}.json"] = data
        languages[folder.name] = {"path": f"{folder.name}.json", "sha256": sha(data), "bytes": len(data)}
    outputs["index.json"] = (json.dumps({"format": FORMAT, "languages": languages}, indent=1) + "\n").encode()
    if errors:
        sys.exit("\n".join(errors))
    if "--check" in sys.argv:
        stale = [name for name, data in outputs.items()
                 if not (DIST / name).is_file() or (DIST / name).read_bytes() != data
                 or any(not (DIST / i["path"]).is_file() or sha((DIST / i["path"]).read_bytes()) != i["sha256"]
                        for i in json.loads(data).get("images", {}).values())]
        if stale:
            sys.exit("public/ is out of date, run tools/build.py: " + ", ".join(stale))
    else:
        shutil.rmtree(DIST, ignore_errors=True)
        DIST.mkdir()
        for name, data in outputs.items():
            (DIST / name).write_bytes(data)
            for image in json.loads(data).get("images", {}).values():
                target = DIST / image["path"]
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(CONTENT / name.removesuffix(".json") / "images" / target.name, target)
    print(f"OK: {len(slugs)} articles, {len(languages)} language(s)")


if __name__ == "__main__":
    main()
