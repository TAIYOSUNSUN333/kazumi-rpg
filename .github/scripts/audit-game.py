"""Audit game assets and repair one mechanically verifiable offline-cache omission."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

SHELL = re.compile(r"(const shellFiles = \[\n)(.*?)(\n\];)", re.S)
QUOTED = re.compile(r"'([^']+)'")
SCRIPT = re.compile(r"[a-z][a-z0-9-]*\.js")


class GameAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = set()
        self.scripts = set()

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        value = props.get("src") if tag in {"script", "img"} else props.get("href") if tag == "link" else None
        if not value:
            return
        url = urlsplit(value)
        if url.scheme or url.netloc or not url.path:
            return
        self.references.add(url.path)
        if tag == "script" and SCRIPT.fullmatch(url.path):
            self.scripts.add(url.path)


def audit(root, repair=False):
    html = GameAssets()
    html.feed((root / "index.html").read_text(encoding="utf-8"))
    worker_path = root / "service-worker.js"
    source = worker_path.read_text(encoding="utf-8")
    shell = SHELL.search(source)
    if not shell:
        return ["P0: service-worker.js のキャッシュ定義を解析できません。"], [], False
    cached = {name.removeprefix("./") for name in QUOTED.findall(shell[2])}
    tracks = {f"assets/bgm/bgm_{number:02d}.mp3" for number in range(1, 31)}
    references = (html.references | cached | tracks) - {""}
    missing_assets = sorted(name for name in references if not (root / name).is_file() or not (root / name).stat().st_size)
    broken = [f"P0: 配信素材がありません: {name}" for name in missing_assets]
    uncached = sorted(html.scripts - cached)
    fixed = False
    if uncached and repair and not broken:
        additions = "".join(f"\n  './{name}'," for name in uncached).rstrip(",")
        existing = shell[2].rstrip()
        separator = "" if existing.endswith(",") else ","
        source = source[:shell.start(2)] + existing + separator + additions + source[shell.end(2):]
        worker_path.write_text(source,encoding="utf-8")
        fixed = True
    elif uncached:
        broken.extend(f"P1: オフライン用キャッシュに未登録: {name}" for name in uncached)
    backlog = []
    for doc in ("DEVELOPMENT_PROGRESS.md",):
        for line in (root / doc).read_text(encoding="utf-8").splitlines():
            if line.startswith(("- [ ]", "- 残件", "- 次回の優先事項")):
                backlog.append(line)
    return broken, backlog[-12:], fixed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repair",action="store_true")
    parser.add_argument("--report",type=Path)
    args = parser.parse_args()
    broken, backlog, fixed = audit(Path.cwd(),args.repair)
    report = {"issues":broken,"backlog":backlog,"candidate":fixed}
    rendered = json.dumps(report,ensure_ascii=False,indent=2)
    if args.report:
        args.report.write_text(rendered+"\n",encoding="utf-8")
    print(rendered)
    raise SystemExit(bool(broken))


if __name__ == "__main__":
    main()
