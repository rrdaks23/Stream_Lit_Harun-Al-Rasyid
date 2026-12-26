from pathlib import Path

import streamlit as st
import yaml

LAPANGAN_DIR = Path(__file__).resolve().parent.parent / "content" / "lapangan"


def _parse_frontmatter(text: str) -> tuple[dict, str]:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            meta = yaml.safe_load(parts[1]) or {}
            return meta, parts[2].strip()
    return {}, text.strip()


@st.cache_data(ttl=300, show_spinner=False)
def load_lapangan(lang: str = "en") -> list[dict]:
    projects = []
    if not LAPANGAN_DIR.exists():
        return projects
    for folder in sorted(LAPANGAN_DIR.iterdir()):
        if not folder.is_dir() or folder.name.startswith(("_", ".")):
            continue
        md_file = folder / f"index.{lang}.md"
        if not md_file.exists():
            md_file = folder / "index.md"
        if not md_file.exists():
            continue
        meta, body = _parse_frontmatter(md_file.read_text(encoding="utf-8"))
        meta.setdefault("judul", folder.name.replace("_", " ").title())
        meta["folder"] = folder.name
        meta["dir"] = str(folder)
        meta["body"] = body
        projects.append(meta)
    projects.sort(key=lambda p: str(p.get("tanggal", "")), reverse=True)
    return projects


def render_markdown_with_images(body: str, base_dir: Path) -> None:
    import re

    pattern = r"!\[([^\]]*)\]\(([^)\s]+)\)"
    pos = 0
    for m in re.finditer(pattern, body):
        before = body[pos:m.start()].strip()
        if before:
            st.markdown(before)
        src = m.group(2)
        if src.startswith(("http://", "https://")):
            st.image(src, caption=m.group(1) or None, use_container_width=True)
        else:
            img_path = base_dir / src
            if img_path.exists():
                st.image(str(img_path), caption=m.group(1) or None, use_container_width=True)
            else:
                st.caption(f"🖼️ Gambar tidak ditemukan: `{src}`")
        pos = m.end()
    rest = body[pos:].strip()
    if rest:
        st.markdown(rest)