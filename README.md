# 深入理解计算机系统

**Computer Systems: A Programmer's Perspective, Third Edition**

中文译注 · Randal E. Bryant、David R. O'Hallaron · Pearson, 2016 · 第三版

> 从程序员的角度理解计算机系统：数据如何表示，程序如何被编译、链接与运行，处理器、存储器和操作系统如何协作。

## 收录范围

- **保留**：第 1–12 章正文、小节标题、旁注（Aside）、Summary、Bibliographic Notes、插图与代码清单。
- **不译**：Preface、Perface、第 VII 部分之外的原文前言、Practice Problems、Homework Problems、Solutions to Practice Problems、Bibliography。
- 习题在正文中的交叉引用（如「见习题 2.10」）按原文保留，但不收录题目本身。

## 翻译与排版约定

- 伪代码与代码清单：C 用 `c`，汇编用 `asm`，HCL 用 `text`，shell 用 `bash`；保留行号、缩进、大小写，注释译中文。
- 插图按原书编号从 PDF 裁切，图题译成中文；原书为代码清单的图改为代码块。
- 公式用 `$$...$$`，行内公式用 `$...$`，由 MathJax 渲染。

## 进度

| 章节 | 状态 |
| --- | --- |
| 第 1 章 计算机系统漫游 | 已完成 |
| 第 2 章 信息的表示与处理 | 已完成 |
| 第 3 章 程序的机器级表示 | 已完成 |
| 第 4 章 处理器体系结构 | 已完成 |
| 第 5 章 优化程序性能 | 已完成 |
| 第 6 章 存储器层次结构 | 已完成 |
| 第 7 章 链接 | 待翻译 |
| 第 8 章 异常控制流 | 待翻译 |
| 第 9 章 虚拟内存 | 待翻译 |
| 第 10 章 系统级 I/O | 待翻译 |
| 第 11 章 网络编程 | 待翻译 |
| 第 12 章 并发编程 | 待翻译 |

## 本地预览

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build_site.py
.venv/bin/mkdocs build --strict
python scripts/check_links.py
```

## 目录结构

```text
book.yml         章与卷的注册表
cN.md            章节源文件
images/chNN/     按原书图号裁好的插图
data/glossary.tsv  术语表（从原书 Index 与译文抽取）
scripts/         抽取、裁图、切分、构建、链接检查
docs/            MkDocs 源（首页、关于、assets）
```
