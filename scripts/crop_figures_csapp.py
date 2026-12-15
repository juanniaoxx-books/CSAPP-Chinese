#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CSAPP 插图裁切。

CSAPP 有两种图版式：
  * 页边图：图题在左侧窄栏，图在右边；
  * 下方图题：图在上，图题在下面（两栏正文的图）。
按「图题 + 相邻元素块按纵向间隙聚类」找图，避免把页眉、正文、相邻图带进去。
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "CSAPP.pdf"
DPI = 200
GAP = 26.0
HEADER_Y = 118.0


def chapter_range(doc, n):
    toc = doc.get_toc()
    starts = [(t, p) for l, t, p in toc if re.match(r"^Chapter\s+\d+[:\s]", t)]
    for i, (t, p) in enumerate(starts):
        if re.match(r"^Chapter\s+%d[:\s]" % n, t):
            end = starts[i + 1][1] - 1 if i + 1 < len(starts) else doc.page_count
            return p - 1, end
    raise SystemExit("no chapter")


def block_info(b):
    from collections import Counter
    spans = [sp for l in b.get("lines", []) for sp in l.get("spans", [])]
    sizes = [sp["size"] for sp in spans]
    text = " ".join(sp["text"] for sp in spans).strip()
    avg = sum(sizes) / len(sizes) if sizes else 0
    mode = Counter(round(x * 2) / 2 for x in sizes).most_common(1)[0][0] if sizes else 0
    return text, avg, mode


def page_items(page):
    """返回页面元素：文字块（图注标签）、矢量绘制、位图。带 body 标记用于排除正文。"""
    items = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        text, avg, mode = block_info(b)
        r = pymupdf.Rect(b["bbox"])
        if not text:
            continue
        items.append({"rect": r, "text": text, "body": mode >= 9.7})
    for dr in page.get_drawings():
        r = pymupdf.Rect(dr["rect"])
        if r.width < 0.8 or r.height < 0.8:
            continue
        if r.width > page.rect.width * 0.95 and r.height > page.rect.height * 0.9:
            continue
        items.append({"rect": r, "text": "", "body": False})
    for img in page.get_images(full=True):
        for r in page.get_image_rects(img[0]):
            items.append({"rect": pymupdf.Rect(r), "text": "", "body": False})
    # 去掉页眉区
    items = [it for it in items if it["rect"].y1 > HEADER_Y]
    return items


def is_caption(it, n):
    m = re.match(r"^Figure\s+%d\.(\d+)\b" % n, it["text"]) if it["text"] else None
    if not m:
        return None
    tail = it["text"][m.end():].strip()
    if re.match(r"^(shows|provides|gives|illustrates|presents|depicts|indicates|summarizes|contains|is|lists|see)\b", tail, re.I):
        return None
    return m.group(1)


def clusters(items):
    """把 y 区间的重叠/近邻元素聚类，返回 (top,bottom,rects)。"""
    if not items:
        return []
    ss = sorted(items, key=lambda it: it["rect"].y0)
    out = []
    cur = [ss[0]]
    ctop = ss[0]["rect"].y0
    cbot = ss[0]["rect"].y1
    for it in ss[1:]:
        r = it["rect"]
        if r.y0 <= cbot + GAP:
            cur.append(it)
            cbot = max(cbot, r.y1)
        else:
            out.append((ctop, cbot, cur))
            cur = [it]
            ctop = r.y0
            cbot = r.y1
    out.append((ctop, cbot, cur))
    return out


def pick_cluster(items, cap, side):
    """side = above | below | right。返回该侧最贴近图题的簇。"""
    cb = cap["rect"]
    if side == "right":
        cand = [it for it in items if it["rect"].x0 >= cb.x1 - 2 and it["rect"].y1 > cb.y0 - 4]
        cs = clusters(cand)
        best = None
        for top, bot, its in cs:
            if top <= cb.y0 + GAP + 40 and bot >= cb.y0 - 4:
                if best is None or bot > best[1]:
                    best = (top, bot, its)
        return best
    if side == "above":
        cand = [it for it in items if it["rect"].y1 <= cb.y0 + 2]
        cs = clusters(cand)
        best = None
        for top, bot, its in cs:
            if cb.y0 - bot <= GAP + 6:
                if best is None or bot > best[1]:
                    best = (top, bot, its)
        return best
    cand = [it for it in items if it["rect"].y0 >= cb.y1 - 2]
    cs = clusters(cand)
    best = None
    for top, bot, its in cs:
        if top - cb.y1 <= GAP + 6:
            if best is None or top < best[0]:
                best = (top, bot, its)
    return best


def bbox_of(cl):
    its = cl[2]
    u = pymupdf.Rect(its[0]["rect"])
    for it in its[1:]:
        u |= it["rect"]
    return u


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chapter", type=int, required=True)
    ap.add_argument("--only", default="")
    ap.add_argument("--pdf", default=str(PDF))
    ap.add_argument("--dpi", type=int, default=DPI)
    args = ap.parse_args()
    doc = pymupdf.open(args.pdf)
    start, end = chapter_range(doc, args.chapter)
    out_dir = ROOT / "images" / ("ch%02d" % args.chapter)
    out_dir.mkdir(parents=True, exist_ok=True)
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    done = set()
    for pno in range(start, end):
        page = doc[pno]
        allit = page_items(page)
        caps = []
        for it in allit:
            if it["text"]:
                num = is_caption(it, args.chapter)
                if num:
                    caps.append((num, it))
        caps.sort(key=lambda x: x[1]["rect"].y0)
        cap_ids = {id(it) for _, it in caps}
        # 元素池：排除所有图题与正文块
        pool = [it for it in allit if id(it) not in cap_ids and not it["body"]]
        for num, cap in caps:
            no = "%d.%s" % (args.chapter, num)
            if only and no not in only:
                continue
            if no in done:
                continue
            cb = cap["rect"]
            cands = {}
            # 图与图题同高（图在题右侧或左侧的页边图）
            beside = [it for it in pool if it["rect"].y0 < cb.y1 and it["rect"].y1 > cb.y0] if cb.width < 300 else []
            if beside:
                u = pymupdf.Rect(beside[0]["rect"])
                for it in beside[1:]:
                    u |= it["rect"]
                if u.width * u.height > 800 and u.width > 40:
                    # 向上下扩展 12pt 以内仍属同一图的元素（如跨到图题 y 范围外的轴标签）
                    sel = list(beside)
                    selids = {id(it) for it in sel}
                    for _ in range(3):
                        more = [it for it in pool if id(it) not in selids and it["rect"].y0 < u.y1 + 12 and it["rect"].y1 > u.y0 - 12]
                        if not more:
                            break
                        for it in more:
                            u |= it["rect"]
                            sel.append(it)
                            selids.add(id(it))
                    cands["beside"] = (0, 0, sel)
            if not cands:
                cl = pick_cluster(pool, cap, "right")
                if cl:
                    cands["right"] = cl
            cl = pick_cluster(pool, cap, "above")
            if cl:
                cands["above"] = cl
            cl = pick_cluster(pool, cap, "below")
            if cl:
                cands["below"] = cl
            if not cands:
                print("!! 未找到图区", no, "p%d" % (pno + 1))
                continue
            bestkey = None
            bestscore = 0
            for k, cl in cands.items():
                u = bbox_of(cl)
                score = u.width * u.height
                if k == "right":
                    score *= 1.4
                if score > bestscore:
                    bestscore = score
                    bestkey = k
            u = bbox_of(cands[bestkey])
            pad = 6
            u = pymupdf.Rect(u.x0 - pad, u.y0 - pad, u.x1 + pad, u.y1 + pad) & page.rect
            u.y0 = max(u.y0, HEADER_Y - 2)
            if u.width < 20 or u.height < 20:
                print("!! 区域过小", no, "p%d" % (pno + 1), u)
                continue
            pix = page.get_pixmap(dpi=args.dpi, clip=u)
            fn = out_dir / ("fig-%d-%s.png" % (args.chapter, num))
            pix.save(str(fn))
            done.add(no)
            print("图 %-5s p%-4d %-5s -> %-16s %dx%d" % (no, pno + 1, bestkey, fn.name, pix.width, pix.height))
    print("完成 %d 张，未裁：%s" % (len(done), sorted(only - done)))


if __name__ == "__main__":
    main()
