"""paper-reading-notesのMDを、見返し用HTMLページへ変換する生成スクリプト。

使い方: python build_pages.py （または build_pages.bat）
- リポジトリ内の *.md ごとに、同じ場所へ *.html を生成する
  （slides/ 配下のMarp原稿は対象外）
- MDが正本。HTMLは見返し用の生成物なので、手で編集しない
- 新しいフォルダーは作らない方針のため、このスクリプトはルートに置く
- 依存: pip install markdown
"""
import html
import re
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    sys.exit("markdown が必要です: pip install markdown")

ROOT = Path(__file__).resolve().parent

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#ffffff;color:#14202e;
  font-family:"Noto Sans JP","Hiragino Kaku Gothic ProN","Yu Gothic",sans-serif;
  font-size:18px;line-height:1.8}
header.band{background:linear-gradient(180deg,#eaf3fb,#ffffff);
  border-bottom:4px solid #f2c230;padding:28px 20px 18px}
.wrap{max-width:920px;margin:0 auto;padding:0 20px}
header.band h1{font-size:30px;line-height:1.4;margin:0 0 6px}
header.band p{margin:0;color:#3d5266;font-size:15px}
nav.crumb{font-size:15px;margin-bottom:10px}
nav.crumb a{color:#1b5fa8}
main{padding:24px 20px 48px}
main h1{font-size:30px;line-height:1.4}
main h2{font-size:24px;border-bottom:2px solid #d7e6f5;padding-bottom:4px;margin-top:36px}
main h3{font-size:20px;margin-top:28px}
a{color:#1b5fa8}
img{max-width:100%;height:auto;background:#ffffff}
table{border-collapse:collapse;margin:16px 0;font-size:16px;line-height:1.6}
th,td{border:1px solid #c9d9ea;padding:6px 10px;text-align:left}
th{background:#eaf3fb}
code{background:#f2f6fb;padding:1px 5px;border-radius:4px;font-size:.92em}
pre{background:#f2f6fb;padding:14px;overflow-x:auto;border-radius:8px}
pre code{background:none;padding:0}
blockquote{border-left:4px solid #f2c230;margin:16px 0;padding:4px 16px;background:#fffaf0}
.toc{background:#f7fbff;border:1px solid #d7e6f5;border-radius:10px;padding:12px 20px;margin:20px 0}
.toc h2{font-size:18px;border:none;margin:4px 0}
.point{background:#fffaf0;border-left:4px solid #f2c230;padding:12px 16px;margin-top:36px}
footer{color:#3d5266;font-size:14px;padding:0 20px 32px}
"""

PAGE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — paper-reading-notes</title>
<style>{css}</style>
</head>
<body>
<header class="band"><div class="wrap">
<nav class="crumb"><a href="{prefix}index.html">paper-reading-notes 本棚</a> ／ {crumb}</nav>
<h1>{title}</h1>
<p>{source} を見返し用に整えたページです。正本はMDです。</p>
</div></header>
<main class="wrap">
<div class="toc"><h2>目次</h2>{toc}</div>
{body}
<div class="point">このページは生成物です。直すときは <a href="{source}">{source}</a>（MD）を直して、
<code>build_pages.bat</code>（または <code>python build_pages.py</code>）で再生成してください。</div>
</main>
<footer class="wrap">paper-reading-notes — 論文を1本ずつ、5日間かけて読む学習シリーズ。</footer>
</body>
</html>
"""


def rewrite_links(body: str) -> str:
    """MDリンクをHTMLリンクへ寄せる"""
    def sub(m):
        href = m.group(1)
        if href.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        path, _, frag = href.partition("#")
        if path.endswith(".md"):
            path = path[:-3] + ".html"
        elif path.endswith("/"):
            path = path + "README.html"
        return f'href="{path}{"#" + frag if frag else ""}"'
    return re.sub(r'href="([^"]+)"', sub, body)


def title_of(text: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return m.group(1).strip() if m else fallback


def build(md_path: Path) -> Path:
    text = md_path.read_text(encoding="utf-8")
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)  # frontmatterは表示しない
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"],
                           extension_configs={"toc": {"permalink": False}})
    body = rewrite_links(md.convert(text))
    toc = md.toc if md.toc_tokens else '<p>見出しはまだありません</p>'
    rel = md_path.relative_to(ROOT)
    prefix = "../" * (len(rel.parts) - 1)
    out = md_path.with_suffix(".html")
    out.write_text(PAGE.format(
        title=html.escape(title_of(text, md_path.stem)),
        css=CSS, prefix=prefix,
        crumb=html.escape(" / ".join(rel.parts[:-1]) or "ルート"),
        source=md_path.name, toc=toc, body=body,
    ), encoding="utf-8")
    return out


def main():
    targets = [p for p in sorted(ROOT.rglob("*.md")) if "slides" not in p.parts]
    for md_path in targets:
        build(md_path)
    print(f"generated {len(targets)} pages")


if __name__ == "__main__":
    main()
