"""paper-reading-notesのMDを、見返し用HTMLへ変換する生成スクリプト。

使い方: python build_pages.py （または build_pages.bat）
- *.md ごとに同名 *.html を生成（slides/ のMarp原稿は対象外）
- index.html（本棚）: カテゴリタブ・タグ絞り込み・検索・速報カード・週次レビュー
- <カテゴリ>/<論文>/index.html: Day1〜5タブ＋全文対訳リンク＋実装＋論文情報
- digest/index.html: 毎日の速報を日付カード＋分野フィルタで一覧
- MDが正本。HTMLは生成物なので手で編集しない
- 新しいフォルダーは作らない（マスコットSVGはルートに置く）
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
CATEGORIES = {"important": "重要", "generative-ai": "生成AI", "nlp": "自然言語"}
CAT_MASCOT = {"important": "mascot-book.svg", "generative-ai": "mascot-yuzu.svg",
              "nlp": "mascot-notebook.svg"}
SHORT = {"attention-is-all-you-need": "Attention Is All You Need", "mamba": "Mamba",
         "vit": "ViT", "skill-state": "SKILL.state", "swe-pruner": "SWE-Pruner",
         "bert": "BERT"}
DAY_LABEL = {1: "全体", 2: "背景", 3: "手法", 4: "実験", 5: "限界・総括"}

CSS = """
*{box-sizing:border-box}
:root{--ink:#14202e;--sub:#3d5266;--blue:#1b5fa8;--line:#d7e6f5;--yuzu:#f2c230;
--bg:#fffdf7;--card:#ffffff;--soft:#f7fbff;--pink:#fdeef2;--mint:#eaf7f0}
html[data-theme=dark]{--bg:#101826;--card:#ffffff;--soft:#1b2940;--line:#33507a}
body{margin:0;background:var(--bg);color:var(--ink);
 font-family:"Noto Sans JP","Hiragino Kaku Gothic ProN","Yu Gothic",sans-serif;
 font-size:18px;line-height:1.8}
html[data-theme=dark] body{color:#eaf2fb}
a{color:var(--blue)}
.wrap{max-width:1020px;margin:0 auto;padding:0 20px}
header.hero{background:linear-gradient(120deg,#eaf3fb,#fff7dd 55%,#fdeef2);
 border-bottom:4px solid var(--yuzu);padding:30px 0 22px;color:#14202e}
.hero-row{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.hero h1{font-size:32px;line-height:1.35;margin:0}
.hero p{margin:6px 0 0;color:#3d5266;font-size:16px}
.mascots{margin-left:auto;display:flex;gap:6px;align-items:flex-end}
.mascots img{width:74px;height:74px;object-fit:contain}
nav.crumb{font-size:15px;margin-bottom:8px}
nav.crumb a{color:var(--blue)}
.theme-btn{border:2px solid var(--line);background:#fff;color:#14202e;border-radius:999px;
 padding:4px 14px;font-size:15px;cursor:pointer;font-family:inherit}
main{padding:22px 0 52px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0}
.tab{border:2px solid var(--line);background:#fff;color:#14202e;border-radius:999px;
 padding:6px 18px;font-size:17px;cursor:pointer;font-family:inherit;font-weight:600}
.tab[aria-selected=true]{background:var(--blue);border-color:var(--blue);color:#fff}
.tab.day[aria-selected=true]{background:#e8a90c;border-color:#e8a90c;color:#14202e}
.tab:disabled{opacity:.45;cursor:default}
.search{width:100%;max-width:520px;padding:10px 16px;font-size:17px;border:2px solid var(--line);
 border-radius:999px;font-family:inherit;background:#fff;color:#14202e}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0}
.chip{border:1.5px solid var(--line);background:var(--soft);color:#14202e;border-radius:999px;
 padding:2px 12px;font-size:14px;cursor:pointer;font-family:inherit}
html[data-theme=dark] .chip{color:#eaf2fb}
.chip[aria-pressed=true]{background:var(--yuzu);border-color:var(--yuzu);color:#14202e;font-weight:700}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:16px}
.card{background:var(--card);color:#14202e;border:1.5px solid var(--line);border-radius:20px;
 padding:18px 20px;box-shadow:0 3px 10px rgba(20,60,110,.06)}
.card h3{margin:4px 0 6px;font-size:20px;line-height:1.45}
.card h3 a{text-decoration:none}
.card .meta{font-size:14px;color:#3d5266;line-height:1.6}
.card .thumb{width:64px;height:64px;object-fit:contain;float:right;margin:0 0 6px 10px}
.badge{display:inline-block;border-radius:999px;padding:0 12px;font-size:13px;font-weight:700;
 background:#eaf3fb;color:#1b5fa8}
.badge.gen{background:#fff3cf;color:#8a6400}.badge.nlp{background:var(--pink);color:#a83a5c}
.badge.field{background:var(--mint);color:#1e6b4a}
.tag{display:inline-block;font-size:13px;color:#3d5266;background:#f2f6fb;border-radius:999px;
 padding:0 10px;margin:2px 2px 0 0}
.days{display:flex;gap:6px;margin-top:12px;flex-wrap:wrap}
.days a,.days span{border-radius:10px;padding:2px 10px;font-size:14px;font-weight:700;
 text-decoration:none;background:#eaf3fb;color:#1b5fa8}
.days span{background:#f0f0f0;color:#9aa7b4}
article{background:#ffffff;color:#14202e;border:1.5px solid var(--line);border-radius:20px;
 padding:10px 30px 30px}
article h1{font-size:29px;line-height:1.45}
article h2{font-size:24px;border-bottom:2px solid var(--line);padding-bottom:4px;margin-top:36px}
article h3{font-size:20px;margin-top:28px}
article img{max-width:100%;height:auto;background:#fff;border-radius:10px}
article table{border-collapse:collapse;margin:16px 0;font-size:16px;line-height:1.6;display:block;overflow-x:auto}
article th,article td{border:1px solid #c9d9ea;padding:6px 10px;text-align:left}
article th{background:#eaf3fb}
code{background:#f2f6fb;padding:1px 5px;border-radius:4px;font-size:.92em}
pre{background:#f2f6fb;padding:14px;overflow-x:auto;border-radius:8px}
pre code{background:none;padding:0}
blockquote{border-left:4px solid var(--yuzu);margin:16px 0;padding:4px 16px;background:#fffaf0}
.toc{background:#f7fbff;border:1px solid var(--line);border-radius:14px;padding:10px 20px;margin:18px 0}
.toc h2{font-size:18px;border:none;margin:4px 0}
.point{background:#fffaf0;border-left:4px solid var(--yuzu);padding:12px 16px;margin-top:32px;
 border-radius:0 12px 12px 0;color:#14202e}
.empty{text-align:center;padding:36px 10px;color:#3d5266}
.empty img{width:110px;height:110px;object-fit:contain}
.pager{display:flex;justify-content:space-between;gap:12px;margin:18px 0;flex-wrap:wrap}
.pager a{background:#fff;border:2px solid var(--line);border-radius:999px;padding:6px 18px;
 text-decoration:none;font-weight:600;color:#14202e}
footer{color:var(--sub);font-size:14px;padding:0 0 34px}
html[data-theme=dark] footer{color:#b9cadd}
.hidden{display:none!important}
@media(max-width:640px){.hero h1{font-size:25px}.mascots img{width:54px;height:54px}
 article{padding:6px 16px 22px}body{font-size:17px}}
"""

JS = """
(function(){
 var root=document.documentElement;
 try{var t=localStorage.getItem('papers-theme');if(t)root.dataset.theme=t;}catch(e){}
 document.querySelectorAll('.theme-btn').forEach(function(b){
  b.addEventListener('click',function(){
   var next=root.dataset.theme==='dark'?'light':'dark';root.dataset.theme=next;
   try{localStorage.setItem('papers-theme',next);}catch(e){}});});
 // tabs
 document.querySelectorAll('[data-tabs]').forEach(function(group){
  var tabs=group.querySelectorAll('.tab[data-target]');
  function show(id){
   tabs.forEach(function(t){t.setAttribute('aria-selected',t.dataset.target===id?'true':'false');});
   group.querySelectorAll('.panel').forEach(function(p){p.classList.toggle('hidden',p.id!==id);});
   if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(t){t.addEventListener('click',function(){show(t.dataset.target);});});
  var h=location.hash.replace('#','');
  if(h&&group.querySelector('#'+CSS.escape(h)+'.panel'))show(h);});
 // card filter: search + chips
 var search=document.querySelector('.search');
 var activeChip={};
 function applyFilter(){
  var q=search?search.value.trim().toLowerCase():'';
  document.querySelectorAll('[data-filter-item]').forEach(function(el){
   var ok=!q||el.dataset.search.indexOf(q)>=0;
   Object.keys(activeChip).forEach(function(k){
    if(activeChip[k]&&el.dataset[k]!==undefined&&
       (' '+el.dataset[k]+' ').indexOf(' '+activeChip[k]+' ')<0)ok=false;});
   el.classList.toggle('hidden',!ok);});}
 if(search)search.addEventListener('input',applyFilter);
 document.querySelectorAll('.chip[data-filter-key]').forEach(function(chip){
  chip.addEventListener('click',function(){
   var k=chip.dataset.filterKey,v=chip.dataset.filterValue;
   activeChip[k]=(activeChip[k]===v)?'':v;
   document.querySelectorAll('.chip[data-filter-key="'+k+'"]').forEach(function(c){
    c.setAttribute('aria-pressed',c.dataset.filterValue===activeChip[k]?'true':'false');});
   applyFilter();});});
})();
"""

SHELL = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%TITLE% — paper-reading-notes</title>
<style>%CSS%</style>
</head>
<body>
<header class="hero"><div class="wrap">
<nav class="crumb">%CRUMB% <button class="theme-btn" type="button">ダーク／ライト</button></nav>
<div class="hero-row"><div><h1>%TITLE%</h1><p>%SUB%</p></div>
<div class="mascots">%MASCOTS%</div></div>
</div></header>
<main class="wrap">%BODY%</main>
<footer class="wrap">paper-reading-notes — 論文を1本ずつ、5日間かけて読む学習シリーズ。MDが正本、HTMLは生成物です。</footer>
<script>%JS%</script>
</body>
</html>
"""


def esc(s):
    return html.escape(str(s), quote=True)


def page(title, sub, crumb, mascots, body):
    return (SHELL.replace("%TITLE%", esc(title)).replace("%SUB%", esc(sub))
            .replace("%CRUMB%", crumb).replace("%MASCOTS%", mascots)
            .replace("%CSS%", CSS).replace("%JS%", JS).replace("%BODY%", body))


def mascots(prefix, names=("mascot-yuzu.svg", "mascot-mofurin.svg", "mascot-otomodachi.svg")):
    return "".join(f'<img src="{prefix}{n}" alt="">' for n in names)


def strip_front(text):
    return re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)


def title_of(text, fallback):
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return m.group(1).strip() if m else fallback


def rewrite_links(body):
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


def md_html(text, id_prefix=""):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"],
                           extension_configs={"toc": {"permalink": False}})
    body = rewrite_links(md.convert(strip_front(text)))
    if id_prefix:
        body = re.sub(r'id="([^"]+)"', lambda m: f'id="{id_prefix}{m.group(1)}"', body)
        body = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{id_prefix}{m.group(1)}"', body)
    toc = ""
    if md.toc_tokens:
        toc_html = md.toc
        if id_prefix:
            toc_html = re.sub(r'href="#([^"]+)"',
                              lambda m: f'href="#{id_prefix}{m.group(1)}"', toc_html)
        toc = f'<div class="toc"><h2>目次</h2>{toc_html}</div>'
    return body, toc


def field_of(text, name):
    m = re.search(rf"^-\s*{name}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def collect_papers():
    papers = []
    for cat, cat_ja in CATEGORIES.items():
        cat_dir = ROOT / cat
        if not cat_dir.is_dir():
            continue
        for pdir in sorted(d for d in cat_dir.iterdir() if d.is_dir()):
            readme = pdir / "README.md"
            text = readme.read_text(encoding="utf-8") if readme.exists() else ""
            days = {}
            for f in sorted((pdir / "days").glob("day*.md")) if (pdir / "days").is_dir() else []:
                m = re.match(r"day(\d)", f.name)
                if m:
                    days[int(m.group(1))] = f
            tags = [t.strip() for t in field_of(text, "タグ").split("/") if t.strip()]
            papers.append({
                "dir": pdir, "cat": cat, "cat_ja": cat_ja,
                "slug": pdir.name, "short": SHORT.get(pdir.name, pdir.name),
                "title": title_of(text, pdir.name), "tags": tags,
                "schedule": field_of(text, "日程"), "days": days,
                "rel": f"{cat}/{pdir.name}",
            })
    order = {"swe-pruner": 0, "vit": 1, "mamba": 2, "attention-is-all-you-need": 3,
             "skill-state": 4, "bert": 5}
    papers.sort(key=lambda p: order.get(p["slug"], 99))
    return papers


def collect_digest():
    items = []
    for f in sorted((ROOT / "digest").glob("*.md"), reverse=True):
        if not re.match(r"\d{4}-\d{2}-\d{2}", f.name):
            continue
        text = f.read_text(encoding="utf-8")
        items.append({"date": f.stem, "file": f,
                      "field": field_of(text, "分野") or "速報",
                      "title": field_of(text, "論文") or f.stem})
    return items


def collect_reviews():
    rdir = ROOT / "reviews"
    if not rdir.is_dir():
        return []
    return [{"name": f.stem, "file": f,
             "title": title_of(f.read_text(encoding="utf-8"), f.stem)}
            for f in sorted(rdir.glob("*.md"), reverse=True)]


def day_nav(paper, prefix_to_paper, current=None):
    """Day1〜5タブ風ナビ（論文ページのタブへ飛ぶ）"""
    out = []
    for n in range(1, 6):
        label = f"Day {n} {DAY_LABEL[n]}"
        if n in paper["days"]:
            sel = ' aria-selected="true"' if n == current else ""
            out.append(f'<a class="tab day" role="tab"{sel} '
                       f'href="{prefix_to_paper}index.html#day{n}">{label}</a>')
        else:
            out.append(f'<span class="tab day" aria-disabled="true">{label}</span>')
    return '<div class="tabs" role="tablist">' + "".join(out) + "</div>"


def build_article(md_path, papers_by_dir, digest_dates):
    text = md_path.read_text(encoding="utf-8")
    rel = md_path.relative_to(ROOT)
    prefix = "../" * (len(rel.parts) - 1)
    body, toc = md_html(text)
    crumb = f'<a href="{prefix}index.html">本棚</a> ／ {esc(" / ".join(rel.parts[:-1]) or "ルート")} ／'
    extra = ""
    # 論文のDayページ: Dayタブ＋前後ナビ
    if len(rel.parts) == 4 and rel.parts[2] == "days":
        paper = papers_by_dir.get((rel.parts[0], rel.parts[1]))
        m = re.match(r"day(\d)", md_path.name)
        if paper and m:
            n = int(m.group(1))
            extra += day_nav(paper, "../", current=n)
            pager = []
            if n - 1 in paper["days"]:
                pager.append(f'<a href="{paper["days"][n-1].stem}.html">← Day {n-1}</a>')
            pager.append(f'<a href="../index.html#day{n}">論文ページでタブ表示</a>')
            if n + 1 in paper["days"]:
                pager.append(f'<a href="{paper["days"][n+1].stem}.html">Day {n+1} →</a>')
            extra += '<div class="pager">' + "".join(pager) + "</div>"
    # 速報ページ: 前後日付ナビ
    if rel.parts[0] == "digest" and md_path.stem in digest_dates:
        i = digest_dates.index(md_path.stem)  # 新しい順
        pager = []
        if i + 1 < len(digest_dates):
            pager.append(f'<a href="{digest_dates[i+1]}.html">← 前の日</a>')
        pager.append('<a href="index.html">速報一覧</a>')
        if i - 1 >= 0:
            pager.append(f'<a href="{digest_dates[i-1]}.html">次の日 →</a>')
        extra = '<div class="pager">' + "".join(pager) + "</div>" + extra
    full = (extra + f"<article>{toc}{body}"
            f'<div class="point">このページは生成物です。直すときは '
            f'<a href="{md_path.name}">{md_path.name}</a>（MD）を直して、'
            f'<code>build_pages.bat</code> で再生成してください。</div></article>')
    out = md_path.with_suffix(".html")
    out.write_text(page(title_of(text, md_path.stem),
                        f"{md_path.name} を見返し用に整えたページです。正本はMDです。",
                        crumb, mascots(prefix, ("mascot-yuzu.svg",)), full),
                   encoding="utf-8")
    return out


def build_paper_page(paper):
    prefix = "../../"
    tabs, panels = [], []
    for n in range(1, 6):
        tabs.append(f'<button class="tab day" role="tab" data-target="day{n}" '
                    f'aria-selected="{"true" if n == 1 else "false"}">'
                    f'Day {n} {DAY_LABEL[n]}</button>')
        if n in paper["days"]:
            text = paper["days"][n].read_text(encoding="utf-8")
            body, toc = md_html(text, id_prefix=f"d{n}-")
            # days/ から見た相対パスを論文ルート基準へ
            body = body.replace('src="../images/', 'src="images/')
            body = body.replace('href="../', 'href="')
            body = re.sub(r'href="(day\d[^"]*\.html)"', r'href="days/\1"', body)
            panels.append(f'<section class="panel{" hidden" if n != 1 else ""}" id="day{n}">'
                          f'<article>{toc}{body}</article></section>')
        else:
            panels.append(
                f'<section class="panel hidden" id="day{n}"><article><div class="empty">'
                f'<img src="{prefix}mascot-otomodachi.svg" alt="">'
                f'<p>Day {n}（{DAY_LABEL[n]}）はまだ置き場だけ。これから届くよ。</p>'
                f'</div></article></section>')
    # 全文対訳タブ
    ft_dir = paper["dir"] / "fulltext"
    ft_files = sorted(ft_dir.glob("*.md")) if ft_dir.is_dir() else []
    tabs.append('<button class="tab" role="tab" data-target="fulltext" '
                'aria-selected="false">全文対訳</button>')
    if ft_files:
        links = "".join(
            f'<li><a href="fulltext/{f.stem}.html">'
            f'{esc(title_of(f.read_text(encoding="utf-8"), f.stem))}</a></li>'
            for f in ft_files)
        panels.append(f'<section class="panel hidden" id="fulltext"><article>'
                      f'<h2>全文対訳（章ごと）</h2><ul>{links}</ul></article></section>')
    else:
        panels.append('<section class="panel hidden" id="fulltext"><article>'
                      '<div class="empty"><p>全文対訳はまだありません。</p></div>'
                      '</article></section>')
    # 実装タブ
    impl = paper["dir"] / "implementation.md"
    if impl.exists():
        tabs.append('<button class="tab" role="tab" data-target="impl" '
                    'aria-selected="false">実装</button>')
        body, toc = md_html(impl.read_text(encoding="utf-8"), id_prefix="impl-")
        panels.append(f'<section class="panel hidden" id="impl">'
                      f'<article>{toc}{body}</article></section>')
    # 論文情報タブ
    tabs.append('<button class="tab" role="tab" data-target="info" '
                'aria-selected="false">論文情報</button>')
    readme = paper["dir"] / "README.md"
    body, toc = md_html(readme.read_text(encoding="utf-8"), id_prefix="info-") \
        if readme.exists() else ("", "")
    panels.append(f'<section class="panel hidden" id="info">'
                  f'<article>{toc}{body}</article></section>')

    tag_html = "".join(f'<span class="tag">{esc(t)}</span>' for t in paper["tags"])
    body_html = (f'<p><span class="badge">{esc(paper["cat_ja"])}</span> {tag_html}</p>'
                 f'<div data-tabs><div class="tabs" role="tablist">{"".join(tabs)}</div>'
                 f'{"".join(panels)}</div>')
    crumb = f'<a href="{prefix}index.html">本棚</a> ／ {esc(paper["cat_ja"])} ／'
    out = paper["dir"] / "index.html"
    out.write_text(page(paper["short"], paper["title"], crumb,
                        mascots(prefix), body_html), encoding="utf-8")
    return out


def paper_card(paper):
    badge_cls = {"generative-ai": "badge gen", "nlp": "badge nlp"}.get(paper["cat"], "badge")
    days = []
    for n in range(1, 6):
        if n in paper["days"]:
            days.append(f'<a href="{paper["rel"]}/index.html#day{n}">Day{n}</a>')
        else:
            days.append(f'<span>Day{n}</span>')
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in paper["tags"])
    search = esc((paper["short"] + " " + paper["title"] + " " +
                  " ".join(paper["tags"])).lower())
    return (f'<div class="card" data-filter-item data-cat="{paper["cat"]}" '
            f'data-tags="{esc(" ".join(paper["tags"]))}" data-search="{search}">'
            f'<img class="thumb" src="{CAT_MASCOT[paper["cat"]]}" alt="">'
            f'<span class="{badge_cls}">{esc(paper["cat_ja"])}</span>'
            f'<h3><a href="{paper["rel"]}/index.html">{esc(paper["short"])}</a></h3>'
            f'<div class="meta">{esc(paper["title"])}</div>'
            f'<div class="meta">{esc(paper["schedule"])}</div>{tags}'
            f'<div class="days">{"".join(days)}</div></div>')


def digest_card(item, prefix=""):
    search = esc((item["date"] + " " + item["title"] + " " + item["field"]).lower())
    return (f'<div class="card" data-filter-item data-field="{esc(item["field"])}" '
            f'data-search="{search}">'
            f'<span class="badge field">{esc(item["field"])}</span> '
            f'<span class="meta">{esc(item["date"])}</span>'
            f'<h3><a href="{prefix}digest/{item["date"]}.html">{esc(item["title"])}</a></h3></div>')


def build_index(papers, digest, reviews):
    all_tags = sorted({t for p in papers for t in p["tags"]})
    tag_chips = "".join(
        f'<button class="chip" data-filter-key="tags" data-filter-value="{esc(t)}" '
        f'aria-pressed="false">{esc(t)}</button>' for t in all_tags)
    fields = []
    for d in digest:
        if d["field"] not in fields:
            fields.append(d["field"])
    field_chips = "".join(
        f'<button class="chip" data-filter-key="field" data-filter-value="{esc(f)}" '
        f'aria-pressed="false">{esc(f)}</button>' for f in fields)

    def papers_panel(pid, cat=None, hidden=False):
        cards = "".join(paper_card(p) for p in papers if cat is None or p["cat"] == cat)
        return (f'<section class="panel{" hidden" if hidden else ""}" id="{pid}">'
                f'<div class="grid">{cards}</div></section>')

    tabs = [("all", "本棚ぜんぶ"), ("important", "重要"),
            ("generative-ai", "生成AI"), ("nlp", "自然言語"),
            ("digest", "毎日の速報"), ("reviews", "週次レビュー")]
    tab_html = "".join(
        f'<button class="tab" role="tab" data-target="{tid}" '
        f'aria-selected="{"true" if i == 0 else "false"}">{label}</button>'
        for i, (tid, label) in enumerate(tabs))
    panels = [papers_panel("all"),
              papers_panel("important", "important", True),
              papers_panel("generative-ai", "generative-ai", True),
              papers_panel("nlp", "nlp", True)]
    digest_cards = "".join(digest_card(d) for d in digest)
    panels.append(
        f'<section class="panel hidden" id="digest">'
        f'<p>毎朝のアブスト速報。分野で絞り込めるよ。'
        f'<a href="digest/index.html">速報だけのページ</a>もあるよ。</p>'
        f'<div class="chips">{field_chips}</div>'
        f'<div class="grid">{digest_cards}</div></section>')
    review_cards = "".join(
        f'<div class="card" data-filter-item data-search="{esc(r["title"].lower())}">'
        f'<img class="thumb" src="mascot-notebook.svg" alt="">'
        f'<h3><a href="reviews/{r["name"]}.html">{esc(r["title"])}</a></h3></div>'
        for r in reviews)
    panels.append(f'<section class="panel hidden" id="reviews">'
                  f'<div class="grid">{review_cards}</div></section>')

    body = (f'<p><input class="search" type="search" '
            f'placeholder="論文・タグ・速報を検索（例：Transformer）"></p>'
            f'<div class="chips">{tag_chips}</div>'
            f'<div data-tabs><div class="tabs" role="tablist">{tab_html}</div>'
            f'{"".join(panels)}</div>')
    out = ROOT / "index.html"
    out.write_text(page("論文解説の本棚",
                        "論文を1本ずつ5日間。カテゴリ・タグ・検索で見返せるよ。",
                        "本棚 ／", mascots(""), body), encoding="utf-8")
    return out


def build_digest_index(digest):
    fields = []
    for d in digest:
        if d["field"] not in fields:
            fields.append(d["field"])
    chips = "".join(
        f'<button class="chip" data-filter-key="field" data-filter-value="{esc(f)}" '
        f'aria-pressed="false">{esc(f)}</button>' for f in fields)
    cards = "".join(digest_card(d, prefix="../") for d in digest)
    body = (f'<p><input class="search" type="search" placeholder="速報を検索"></p>'
            f'<div class="chips">{chips}</div><div class="grid">{cards}</div>')
    out = ROOT / "digest" / "index.html"
    out.write_text(page("毎日の速報", "毎朝のアブスト速報を、新しい順にカードで。",
                        '<a href="../index.html">本棚</a> ／ 速報 ／',
                        mascots("../", ("mascot-yuzu.svg", "mascot-mofurin.svg")), body),
                   encoding="utf-8")
    return out


def main():
    papers = collect_papers()
    digest = collect_digest()
    reviews = collect_reviews()
    papers_by_dir = {(p["cat"], p["slug"]): p for p in papers}
    digest_dates = [d["date"] for d in digest]
    targets = [p for p in sorted(ROOT.rglob("*.md")) if "slides" not in p.parts]
    for md_path in targets:
        build_article(md_path, papers_by_dir, digest_dates)
    for paper in papers:
        build_paper_page(paper)
    build_index(papers, digest, reviews)
    build_digest_index(digest)
    print(f"generated {len(targets)} article pages + {len(papers)} paper pages "
          f"+ index + digest index ({len(digest)} digests)")


if __name__ == "__main__":
    main()
