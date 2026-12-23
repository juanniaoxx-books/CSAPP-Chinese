# 深入理解计算机系统

**Computer Systems: A Programmer's Perspective**

中文译注 · Randal E. Bryant、David R. O' Hallaron · Pearson, 2016 · 第三版

[书库首页](https://juanniaoxx.github.io/CS-Books-Chinese/) · [开始阅读](https://juanniaoxx-books.github.io/CSAPP-Chinese/) · [完整目录](https://juanniaoxx-books.github.io/CSAPP-Chinese/contents/) · [术语表](https://juanniaoxx-books.github.io/CSAPP-Chinese/glossary/) · [GitHub 源码](https://github.com/juanniaoxx-books/CSAPP-Chinese)

> 从一条 hello 程序到并发与网络，沿「程序员视角」把计算机系统跑通一遍。

## 导读

《深入理解计算机系统》从程序员的角度讲计算机怎样执行程序：数据如何表示，指令如何生成，处理器、缓存、链接器与操作系统如何协作，再到虚拟内存、I/O、网络与并发。它把抽象概念落到真实机器与可运行代码上，是系统方向最著名的入门书之一。

本译本收录第三版第 1–12 章正文、Summary 与文献注记；原书的练习题（Practice Problem）、练习题解答与家庭作业不译。插图按原书图号裁切，代码清单（C、x86-64、Y86-64、HCL）转成可复制的代码块。

**适合读者**：计算机专业本科生与研究生；准备操作系统、计算机组成等课程的读者；想补系统底层的程序员。

**阅读建议**

- 第 1 章是全书地图；第 2–6 章讲程序在单机上的表示与执行。
- 第 7–9 章 链接、异常控制流与虚拟内存，是理解程序生命周期的关键。
- 第 10–12 章 系统级 I/O、网络编程与并发编程，把程序放进更大的系统里。

## 内容概览

正文第 1–12 章全译（3 卷 + 导览）；练习题、练习题解答、家庭作业未收录。

| 卷 | 主题 | 范围 | 篇数 |
| --- | --- | --- | --- |
| 导览 | 计算机系统漫游 | 第 1 章 | 1 |
| 第 1 卷 | 程序结构与执行 | 第 2–6 章 | 5 |
| 第 2 卷 | 在系统上运行程序 | 第 7–9 章 | 3 |
| 第 3 卷 | 程序间的交互与通信 | 第 10–12 章 | 3 |

<details>
<summary>展开完整章目（12 篇）</summary>

**导览　计算机系统漫游**

- 第 1 章　计算机系统漫游

**第1卷　程序结构与执行**

- 第 2 章　信息的表示与处理
- 第 3 章　程序的机器级表示
- 第 4 章　处理器体系结构
- 第 5 章　优化程序性能
- 第 6 章　存储器层次结构

**第2卷　在系统上运行程序**

- 第 7 章　链接
- 第 8 章　异常控制流
- 第 9 章　虚拟内存

**第3卷　程序间的交互与通信**

- 第 10 章　系统级 I/O
- 第 11 章　网络编程
- 第 12 章　并发编程

</details>

## 译本特色

- 12 章正文 + 331 幅插图，图、表编号沿用原书。
- C、x86-64、Y86-64 与 HCL 代码统一为带行号的代码块。
- 术语表 372 条，支持中英文反查。
- 术语首次出现写作「中文（English）」，书末[术语表](https://juanniaoxx-books.github.io/CSAPP-Chinese/glossary/)收录 372 条。
- 全文可检索，支持浅色/深色模式、字号调节与阅读进度；插图可点击放大；代码块可一键复制。

## 书库导航

同一书架上的全部书目：

| 分类 | 书目 |
| --- | --- |
| 系统与底层 | [操作系统：三个简单部分](https://juanniaoxx-books.github.io/OSTEP_Chinese/) · [UNIX 环境高级编程](https://juanniaoxx-books.github.io/APUN-Chinese/) · [Linux/UNIX 系统编程接口](https://juanniaoxx-books.github.io/Linux-UNIX-/) · **深入理解计算机系统** · [计算机程序的构造和解释](https://juanniaoxx-books.github.io/SICP-Chinese/) |
| C++ 语言与工程 | [C++ Primer 第 5 版](https://juanniaoxx-books.github.io/C-Primer_Chinese/) · [Effective C++ 双卷中文译注](https://juanniaoxx-books.github.io/Effective-morden-C-Chinese-Version/) · [C++ 模板：完整指南](https://juanniaoxx-books.github.io/Cpp_Templates-Chinese-Version/) · [C++ 并发编程实战](https://juanniaoxx-books.github.io/C-Concurrency-in-Action-Chinese-Version/) · [STL源码剖析](https://juanniaoxx-books.github.io/STL-/) |
| 数据、网络与算法 | [数据库系统概念](https://juanniaoxx-books.github.io/CMU15445_Book/) · [数据密集型应用系统设计](https://juanniaoxx-books.github.io/DDIA-Chinese/) · [算法导论](https://juanniaoxx-books.github.io/CLRS-Chinese/) · [深入浅出 SQL](https://juanniaoxx-books.github.io/Head-First-SQL-Chinese/) · [计算机网络：自顶向下方法](https://juanniaoxx-books.github.io/ComputerNetwork_Top_to_Down_Chinese/) · [破解编程面试：189 道编程题与解答](https://juanniaoxx-books.github.io/CTCI-Chinese-Version/) |
| 数学基础 | [具体数学](https://juanniaoxx-books.github.io/Concrete-Mathematics-Chinese/) |

## 版权说明

本书译文仅供学习交流。原书版权归 Randal E. Bryant、David R. O' Hallaron 与 Pearson, 2016 所有，请勿用于商业用途。
