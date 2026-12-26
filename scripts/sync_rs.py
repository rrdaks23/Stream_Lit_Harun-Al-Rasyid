"""Sinkronkan data modul riset dari README Forestry_RS & RS_Klimatologi.

Dijalankan oleh GitHub Actions (scripts/sync_rs.py). Hanya menulis
data/rs_sync.json — tidak pernah mengubah kode UI (lihat DESIGN_RULES.md).
Token opsional: env RS_SYNC_TOKEN (hanya perlu jika repo sumber privat).
"""

import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OWNER = "rrdaks23"
REPOS = {
    "Forestry_RS": "https://rrdaks23.github.io/Forestry_RS/",
    "RS_Klimatologi": "https://rrdaks23.github.io/RS_Klimatologi/",
}
OUT = Path(__file__).resolve().parent.parent / "data" / "rs_sync.json"


def fetch_readme(repo: str) -> str:
    token = os.environ.get("RS_SYNC_TOKEN")
    if token:
        url = f"https://api.github.com/repos/{OWNER}/{repo}/readme"
        req = urllib.request.Request(url, headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github.raw+json",
        })
    else:
        url = f"https://raw.githubusercontent.com/{OWNER}/{repo}/main/README.md"
        req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def clean_cell(cell: str) -> str:
    cell = re.sub(r"<br\s*/?>", " — ", cell)
    cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    cell = re.sub(r"<[^>]+>", "", cell)
    cell = cell.replace("**", "").replace("*", "").replace("_", " ")
    cell = re.sub(r"\s+", " ", cell).strip(" —")
    return cell.strip()


def parse_modules(readme: str) -> list[dict]:
    modules = []
    for line in readme.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 4 or re.fullmatch(r"[:\-\s]+", cells[0]):
            continue
        no = cells[0].replace("**", "").strip()
        if not re.fullmatch(r"\d{1,2}", no):
            continue
        colab = re.search(r"https://colab\.research\.google\.com/[^\s)\"]+", line)
        judul = re.sub(r"^\d{1,2}\s+", "", clean_cell(cells[1])).removesuffix(".ipynb")
        modules.append({
            "no": no,
            "judul": judul,
            "lokasi_sensor": clean_cell(cells[2]),
            "ringkasan": clean_cell(cells[3]),
            "colab": colab.group(0) if colab else None,
        })
    return modules


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    result = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repos": {},
    }
    for repo, web_url in REPOS.items():
        try:
            readme = fetch_readme(repo)
        except Exception as exc:
            print(f"⚠️ Gagal mengambil README {repo}: {exc}", file=sys.stderr)
            continue
        modules = parse_modules(readme)
        result["repos"][repo] = {
            "web_url": web_url,
            "repo_url": f"https://github.com/{OWNER}/{repo}",
            "jumlah_modul": len(modules),
            "modules": modules,
        }
        print(f"✅ {repo}: {len(modules)} modul")

    if not result["repos"]:
        print("❌ Tidak ada repo yang berhasil disinkronkan.", file=sys.stderr)
        return 1

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"💾 Ditulis ke {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())