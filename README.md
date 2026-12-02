# STL源码剖析 · 中文重排本

> 《STL源码剖析》（The Annotated STL Sources，侯捷著，华中科技大学出版社，2002）的扫描版重排项目。
> 逐页 OCR → 版面重建 → 现代 C++ 对照标注 → MkDocs + Material 站点。

## 本书站点

- 在线阅读：<https://juanniaoxx.github.io/STL-/>
- 仓库：<https://github.com/juanniaoxx/STL->
- 正文：第 1–8 章，按「基础设施 / 容器 / 算法与配接器」编为三卷。
- 附：原书引介、自序、前言；原书附录 A/B/C；全书术语表。
- 标注：凡原书结论在 C++11/14/17/20 中已改变者，以 `!!! warning "与现代 C++ 的差异"` 标出。

## 重排流程

```bash
# 1. 逐页 OCR（macOS Vision；已在 work/ocr、work/ocr_en 留有结果）
python3 work/render_pages.py

# 2. 版面重建（段落、标题、代码、图、表、脚注）
python3 scripts/reflow_book.py --all

# 3. 注入现代 C++ 对照标注
PYTHONPATH=/tmp/pdflibs python3 scripts/add_modern_notes.py

# 4. 生成站点并校验
PYTHONPATH=/tmp/pdflibs python3 scripts/build_site.py
mkdocs build --strict
PYTHONPATH=/tmp/pdflibs python3 scripts/check_links.py
```

> 说明：扫描件没有文字层，代码中的 `l/1`、`0/O`、`::`、全角括号等 OCR 易错处已按上下文校订，但仍建议以原书和 SGI STL 源码为准。

---

# 附：通用套件说明

把一本英文计算机教材（PDF）丢给 AI agent，逐章翻译成中文译注，并生成 MkDocs + Material 站点（可直接发布到 GitHub Pages）。

## 一、最快路径

1. **装依赖**（只需一次）：
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

2. **初始化项目**：把套件目录当工作区，原书 PDF 放在任意位置：
   ```bash
   python scripts/init_book.py --pdf "/path/book.pdf" \
       --title "数据库系统概念" --en-title "Database System Concepts" \
       --edition "第七版" --authors "Abraham Silberschatz 等" \
       --publisher "McGraw-Hill, 2020" --dest .
   ```
   生成 `book.yml`（章与卷）、`mkdocs.yml`、`docs/`、`images/`、`work/` 等。
   然后手工把 `book.yml` 里每章的 `zh: 第N章` 改成真正的中文标题（这是唯一必须手改的地方）。

3. **把 `TRANSLATION_WORKFLOW.md` 整段交给 AI agent**，并把里面的
   `{{PDF_PATH}}`、`{{SITE_DIR}}` 等占位符换成本项目的实际值。
   agent 会按「抽取 → 裁图 → 切分 → 并行翻译 → 统稿 → 构建 → 提交」逐章推进。

## 二、目录结构

```text
book.yml                 卷与章的注册表（唯一的项目配置）
mkdocs.yml               站点配置（nav 由脚本写入标记区间）
scripts/
  init_book.py           读 PDF 目录，生成 project 骨架
  extract_pdf.py         按章抽取英文正文（带页码标记）
  crop_figures.py        按图题自动裁切插图（PyMuPDF）
  split_chapter.py       按页把一章切成若干分片
  assemble_chapter.py    合并分片：脚注重编号、断句拼接、注号重排
  build_site.py          生成章节页/目录/术语表/导航/封面统计
  check_links.py         检查站内链接与锚点
templates/               首页、关于页、mkdocs、译文规范模板
theme/                   CSS、JS、字体、页头与 404 覆写
docs/                    站点源（首页、关于、assets、生成物）
images/chNN/             每章插图
data/glossary.tsv        全书术语表（en / zh / note / chapter）
work/                    抽取的原文、译文草稿、导读（不入库）
```

## 三、逐章操作（手工版）

```bash
# 1. 抽取一章（BOOK_PDF 也可用环境变量）
.venv/bin/python scripts/extract_pdf.py --pdf "$BOOK_PDF" --chapter 15

# 2. 裁图（生成 images/ch15/fig-15-N.png）
.venv/bin/python scripts/crop_figures.py --pdf "$BOOK_PDF" --chapter 15

# 3. 切分（页码见 PDF 书签）
.venv/bin/python scripts/split_chapter.py --chapter 15 \
  --spec "A:718-729:15.1 概述/15.2 代价,B:730-747:15.4 排序/15.5 连接,C:748-764:其余"

# 4. 派单翻译（见 TRANSLATION_WORKFLOW.md 的模板），草稿写到 work/drafts/ch15.partA.md 等

# 5. 写章首材料
#    work/ch15_abstract.md（本章导读）
#    work/ch15_intro.md（章首总述段）
#    work/ch15_terms.tsv（新增术语，en/zh/说明）

# 6. 统稿
.venv/bin/python scripts/assemble_chapter.py --chapter 15 --parts A,B,C

# 7. 构建
.venv/bin/python scripts/build_site.py
.venv/bin/mkdocs build --strict
.venv/bin/mkdocs serve        # 预览 http://127.0.0.1:8000/<site_url 路径>/
```

## 四、质量闸门

- `mkdocs build --strict` 必须零警告；
- `python scripts/check_links.py` 无缺失链接、无缺失锚点；
- 截图抽查：章节页顶部、一个代码块、一幅图、一处表格、页脚；
- 术语一致性：新词不得与 `data/glossary.tsv` 冲突；
- 每章单独 commit，便于回滚。

## 五、发布到 GitHub Pages

本仓库已配置好：

1. 远程仓库：<https://github.com/juanniaoxx/STL->；
2. `mkdocs.yml` 的 `site_url` 为 `https://juanniaoxx.github.io/STL-/`，`extra.repo` 指向本仓库；
3. 仓库 Settings → Pages → Source 选 **GitHub Actions**；
4. 推送到 `main` 后，`.github/workflows/deploy.yml` 会安装依赖、运行 `scripts/build_site.py`、`mkdocs build --strict`、`check_links.py`，再发布。

## 六、说明

译文仅供学习交流，原书版权归原作者与出版方所有。请勿将整本译文用于商业用途。