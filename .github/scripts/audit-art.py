"""Summarize verified art and surface files that still need classification."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

path = ".github/art/catalog.json"
catalog = json.loads(Path(path).read_text(encoding="utf-8"))
previous = subprocess.run(["git", "show", f"HEAD^:{path}"], capture_output=True, text=True)
before = {entry["id"] for entry in json.loads(previous.stdout)["entries"]} if previous.returncode == 0 else set()
entries = {}
files = set()
hashes = set()
for entry in catalog["entries"]:
    file = Path(entry["file"])
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    if entry["id"] in entries or file in files or digest in hashes:
        raise ValueError(f"Duplicate asset: {file}")
    if entry["category"] not in catalog["categories"] or not entry["license"]:
        raise ValueError(f"Missing category or license: {file}")
    if entry["key"] not in Path(entry["renderer"]).read_text(encoding="utf-8"):
        raise ValueError(f"Missing runtime reference: {file}")
    entries[entry["id"]] = entry
    files.add(file)
    hashes.add(digest)

print("## グラフィック台帳")
print("確認済み台帳の集計です。未分類素材も存在するため、残数と達成率は暫定です。定期・手動監査の今回追加数は、監査自体が制作した数です。")
print()
print("| カテゴリー | 目標・状態 | 素材 | 実装 | 複数フレーム | 今回追加 | 残り | 達成率 |")
print("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
for category, goal in catalog["categories"].items():
    matching = [entry for entry in entries.values() if entry["category"] == category]
    count = len(matching)
    target = goal["target"]
    added = 0 if os.getenv("GITHUB_EVENT_NAME") in {"schedule", "workflow_dispatch"} else sum(entry["id"] not in before for entry in matching)
    animated = sum(entry["frames"] > 1 for entry in matching)
    remaining = max(0, target-count) if target else "—"
    rate = f"{count/target:.2%}" if target else "—"
    print(f"| {category} | {target or '未定'} ({goal['status']}) | {count} | {count} | {animated} | {added} | {remaining} | {rate} |")
for entry in entries.values():
    if entry.get("review"):
        print(f"\n- {entry['id']}: {entry['review']}")
unclassified = sorted(p for p in Path("assets").rglob("*") if p.suffix.lower() in {".webp", ".png", ".jpg", ".jpeg", ".svg"} and p not in files)
print(f"\n未分類画像ファイル: {len(unclassified)}。アトラスのコマ数は素材件数に加算しません。")
print("\n## ゲーム品質の判断")
print("この定期ジョブの機械検査は素材の分類・重複・実装参照を対象とします。12項目の100点評価は実プレイの証拠がないため未採点です。採点基準と前後比較は GRAPHICS_QUALITY.md を参照。")
