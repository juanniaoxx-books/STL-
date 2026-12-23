# STL源码剖析

**The Annotated STL Sources**

中文译注 · 侯捷 · 华中科技大学出版社 · 2002 年 6 月第 1 版

[书库首页](https://juanniaoxx.github.io/CS-Books-Chinese/) · [开始阅读](https://juanniaoxx-books.github.io/STL-/) · [完整目录](https://juanniaoxx-books.github.io/STL-/contents/) · [术语表](https://juanniaoxx-books.github.io/STL-/glossary/) · [GitHub 源码](https://github.com/juanniaoxx-books/STL-)

> 逐行剖析 SGI STL 的配置器、迭代器、容器与算法，并标注现代 C++ 差异。

## 导读

侯捷《STL源码剖析》是中文世界理解 STL 实现的经典。它以 SGI STL 为样本，逐层拆解空间配置器、迭代器与 traits 编程、序列式与关联式容器、算法、仿函数与配接器，把「容器如何增长、迭代器如何分类、算法如何泛化」讲透。

本重排本按原书 8 章编为三卷，扫描页面经 OCR 与版面重建；凡原书结论在 C++11/14/17/20 中已经改变的地方，都用「与现代 C++ 的差异」提示标出，避免照搬旧结论。

**适合读者**：已经会用 STL、想进一步理解其实现的 C++ 开发者；准备阅读源码、深入学习泛型编程的人。

**阅读建议**

- 第一卷（第 1–3 章）是地基，尤其第 3 章的 traits 贯穿后续容器与算法。
- 第二卷（第 4–5 章）讲容器，第三卷（第 6–8 章）讲算法、仿函数与配接器。
- 遇到与现代 C++ 不一致的结论，留意页面中的差异提示。

## 内容概览

第 1–8 章正文，附原书引介、自序、前言与附录 A–C、术语表。

| 卷 | 主题 | 范围 | 篇数 |
| --- | --- | --- | --- |
| 第一卷 | 基础设施 | 第 1–3 章 | 3 |
| 第二卷 | 容器 | 第 4–5 章 | 2 |
| 第三卷 | 算法与配接器 | 第 6–8 章 | 3 |

<details>
<summary>展开完整章目（8 篇）</summary>

**第一卷　基础设施**

- 第 1 章　STL 概论与版本简介
- 第 2 章　空间配置器
- 第 3 章　迭代器概念与 traits 编程技法

**第二卷　容器**

- 第 4 章　序列式容器
- 第 5 章　关联式容器

**第三卷　算法与配接器**

- 第 6 章　算法
- 第 7 章　仿函数
- 第 8 章　配接器

</details>

## 译本特色

- 8 章正文按三卷重排：基础设施、容器、算法与配接器。
- 对 C++11/14/17/20 已改变的结论标注「与现代 C++ 的差异」。
- 133 幅原书插图与代码版式重建，可直接检索与复制。
- 术语首次出现写作「中文（English）」，书末[术语表](https://juanniaoxx-books.github.io/STL-/glossary/)收录 43 条。
- 全文可检索，支持浅色/深色模式、字号调节与阅读进度；插图可点击放大；代码块可一键复制。

## 书库导航

同一书架上的全部书目：

| 分类 | 书目 |
| --- | --- |
| 系统与底层 | [操作系统：三个简单部分](https://juanniaoxx-books.github.io/OSTEP_Chinese/) · [UNIX 环境高级编程](https://juanniaoxx-books.github.io/APUN-Chinese/) · [Linux/UNIX 系统编程接口](https://juanniaoxx-books.github.io/Linux-UNIX-/) · [深入理解计算机系统](https://juanniaoxx-books.github.io/CSAPP-Chinese/) · [计算机程序的构造和解释](https://juanniaoxx-books.github.io/SICP-Chinese/) |
| C++ 语言与工程 | [C++ Primer 第 5 版](https://juanniaoxx-books.github.io/C-Primer_Chinese/) · [Effective C++ 双卷中文译注](https://juanniaoxx-books.github.io/Effective-morden-C-Chinese-Version/) · [C++ 模板：完整指南](https://juanniaoxx-books.github.io/Cpp_Templates-Chinese-Version/) · [C++ 并发编程实战](https://juanniaoxx-books.github.io/C-Concurrency-in-Action-Chinese-Version/) · **STL源码剖析** |
| 数据、网络与算法 | [数据库系统概念](https://juanniaoxx-books.github.io/CMU15445_Book/) · [数据密集型应用系统设计](https://juanniaoxx-books.github.io/DDIA-Chinese/) · [算法导论](https://juanniaoxx-books.github.io/CLRS-Chinese/) · [深入浅出 SQL](https://juanniaoxx-books.github.io/Head-First-SQL-Chinese/) · [计算机网络：自顶向下方法](https://juanniaoxx-books.github.io/ComputerNetwork_Top_to_Down_Chinese/) · [破解编程面试：189 道编程题与解答](https://juanniaoxx-books.github.io/CTCI-Chinese-Version/) |
| 数学基础 | [具体数学](https://juanniaoxx-books.github.io/Concrete-Mathematics-Chinese/) |

## 版权说明

本书译文仅供学习交流。原书版权归 侯捷 与 华中科技大学出版社 所有，请勿用于商业用途。
