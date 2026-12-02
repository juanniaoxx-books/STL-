---
title: 原书附录
hide:
  - toc
---

# 原书附录

<div class="chap-en">Appendices</div>

> 以下为原书附录 A、B、C，据扫描件 OCR 重排；书目与网址保留原貌。

## 附录 A　参考书籍与推荐读物（Bibliography）

A

参考书籍与推荐读物

Bibliography

Genericity/STL 领域里头，已经产生了一些经典作品。

我曾经写过一篇文章，介绍 Genericity/STL 经典好书，分别刊载于台北《Run!PC》杂志和北京《程序员》杂志。该文讨论 Genericity/STL 的数个学习层次，文中所列书籍不但是我的推荐，也是本书《STL 源码剖析》写作的部分参考。以下摘录该文中关于书籍的介绍。全文见 http://www.jihou.com/programmer-2-stl.htm.

侯捷观点 《Genericity/STL 大系》—泛型技术的三个学习阶段

自从被全球软件界广泛运用以来，C++有了许多演化与变革。然而就像人们总是把目光放在艳丽的牡丹而忽略了花旁的绿叶，作为一个广为人知的面向对象程序语言（Object Oriented Programming Language），C++所支持的另一种思维—-泛型编程—被严重忽略了。说什么红花绿叶，好似主观上划分了主从，其实面向对象思维和泛型思维两者之间无分主从。两者相辅相成，肯定对程序开发有更大的突破.

面对新技术，我们的最大障碍在于心中的怯弱和迟疑。To be or not to be, that isthe question！不要和哈姆雷特一样犹豫不决，当你面对一项有用的技术时，必须果敢。

王国维说大事业大学问者的人生有三个境界。依我看，泛型技术的学习也有三个境界，第一个境界是运用 STL。对程序员而言，诸多抽象描述，不如实象的程序

代码直指人心。第二个境界是了解泛型技术的内涵与 STL 的学理。不但要理解 STL 的概念分类学 （concepts taxonomy）和抽象概念库（library of abstract concepts），最好再对数个 STL 组件（不必太多，但最好涵盖各类型）做一番深刻追踪。STL 源码都在手上（就是相应的那些 header files 嘛），好好做儿个个案研究，便能够对泛型技术以及 STL 的学理有深刻的掌握。

第三个境界是扩充 STL当 STL 不能满足我们的需求时，我们必须有能力动手写一个可融人 STL 体系中的软件组件。要达到这个境界之前，得先彻底了解 STL，也就是先通过第二个境界的痛苦折磨。

也许还应该加上所谓第零境界：C++ template 机制。这是学：习泛型技术及 STL 的第一道门槛，包括诸如 class templates, function templates, member templates，specialization,partial specialization.更往基础看去，由于 STL 大量运用了 operatoroverloading（操作符重载），所以这个技法也必须熟稔。

以下，我便为各位介绍多本相关书籍，涵盖不同的切入角度，也涵盖上述各个学习层次。另有一些则为本书之参考依据。为求方便，以下皆以学术界惯用法标示书籍代名，并按英文字母排序。凡有中文版者，我会特别加注，

[Austern98]: Generic Programming and the STL - Using and Extending the C++ StandardTemplate Library, by Matthew H. Austern, Addison Wesley 1998. 548 pages 繁体中文版：《泛型程序设计与 STL》，侯捷/黄俊尧合译，碁峰 2000，548页。

GenericProgramminganel the STL

ng and Extending

Standard

这是一本艰深的书。没有三两三，别想过梁山，你必须对 C++ template 技法、STL 的运用、泛型设计的基本精神都有相当基础了，才得一窥此书堂奥。

此书第一篇对 STL 的设计哲学有很好的导入，第二篇是详尽的 STL concepts 完整规格，第三篇则是详尽的 STL components 完整规格，并附运用范例：PartI: Introduction to Generic Programming1. A Tour of the STL2. Algorithms and Ranges3. More about Iterators4. Function Objects5. ContainersPartII : Reference Manual: STL Concepts6. Basic Concepts7. Iterators8. Function Objects9. ContainersPartIII : Reference Manual10. Basic Components11. Nonmutating Algorithms12. Basic Mutating Algorithns13. Sorting and14.15.16. Container ClassesAppendix A. Portability andBibliographyIndex

此书通篇强调 STL 的泛型理论基础，以及 STL 的实现规格。你会看到诸如 concept, model, refinement, range, iterator 等字词的意义，也会看到诸如 Assignable，Default Constructible, Equality Comparable, Strict Weakly Comparable #JIJ 严谨定义。虽然一本既富学术性又带长远参考价值的工具书，给人严肃又艰涩的表象，但此书第二章及第三章解释 iterator 和 iterator traits 时的表现，却不由令人击节赞赏，大叹精彩。一旦你有能力彻底解放 traits 编程技术，你才有能力观看，STL 源码（STL 几乎无所不在地运用 traits 技术），并进一步撰写符合规格的 STL. 兼容组件。就像其它任何 framework 一样，STL 以开放源码的方式呈现市场，这种白盒子方式使我们在更深入剖析技术时（可能是为了透彻，可能是为了扩充），有一个终极依恃。因此，观看 STL 源码的能力，我认为对技术的养成与掌握，极为重要。

总的来说，此书在 STL 规格及 STL 学理概念的资料及说明方面，目前无出其右者。不论在（1）泛型观念之深人浅出、（2） STL 架构组织之井然剖析、（3） STL 参考文件之详实整理三方面，此书均有卓越表现。可以这么说，在泛型技术和 STL

的学习道路上，此书并非万能（至少它不适合初学者），但如果你希望彻底掌握说型技术与 STL，没有此书万万不能

[Gamma95]:Design Patterns: Elements of Reusable Object-Oriented Software, by Erich Gamma,Richard Helm, Ralph Johnson, and John Vlissides, Addison-Wesley, 1995. 395 pages 繁体中文版：《面向对象设计模式—可再利用面向对象软件之要素》叶秉哲译，培生 2001,458 页。

Design PatternsObject-Oriented SoftwareErich CanmaKichard HeimKalph JohnsonKalph Johnson

此书与泛型或 STL 并没有直接关系.但是 STL 的两大类型组件：Iterator 和 Adapter，被收录于此书23个设计模式（design patterns）中。此书所谈的其它设计模式在 STL 之中也有发挥。两相比照，尤其是看过 STL 的源码之后，对于这些设计模式会有更深的体会，回映过来对 STL 本身架构也会有更深一层的体会。

［Hou02a］：《STL 源码剖析— 向专家学习，型别技术、内存管理、算法、数据结构、STL 各类组件高阶实现技巧》，侯捷著，华中科技大学出版社2002,492页。

STL 源碼剖析

这便是你手上这本书，揭示 SGI STL 实现版本的关键源码，涵盖 STL 六大组

件之实现技术和原理解说，是学习泛型编程、数据结构、算法、内存管理等高阶编程技术的终极性读物，毕竟⋯唔⋯源码之前了无秘密。

［Hou02b］：《泛型思维- Genericity in C++》，侯捷著（计划中）

泛型思維

下笔此刻，此书尚在撰写当中，内容涵盖语言层次（C++ templates 语法、Javageneric 语法、C++ 操作符重载），STL 原理介绍与架构分析，STL 现场重建，STL 深度应用，STL 扩充示范，泛型思考，并附一个微型、高度可移植的 STLLite，让读者得以最精简的方式和时间一窥 STL 全貌，一探泛型之宏观与微观、

[Josuttis99]: The Ct+ Standard Library - A Tutorial and Reference, by Nicolai M. Josuttis,Addison Wesley 1999. 799 pages 简体中文版：《C++ 标准程序库—-学习教本与参考工具》，侯捷/孟岩译，华中科技大学出版社.2002,800页。

The C++Standard Library

A Iutorial and Reference

Nicolai M. Josuttis

一旦你开始学习 STL，乃至实际运用 STL，这本书可以为你节省大量的翻查、参考、错误尝试的时间。此书各章如下：

1. About the Book2. Introduction to Ct+ and the Standard Library3. General Concepts4. Utilities5. The Standard Template Library6. STL Containers7. STL Iterators8. STL Function Objects9. STL Algorithms10 Special Containers11 Strings12 Numerics13 Input/Output Using Stream Classes14 Internationalization15 AllocatorsInternet ResourcesBibliographyIndex

此书涵盖面广，不仅止于 STL，而且是整个 C++标准程序库，详细介绍每个组件的规格及运用方式，并佐以范例。作者的整理功夫做得非常扎实，并大量运用图表作为解说工具。此书的另一个特色是涵盖了 STL 相关各种异常（exceptions），这很少见。

此书不仅介绍 STL 组件的运用，也导入关键性 STL 源码。这些源码都经过作者的节录整理，砍去枝节，留下主干，容易人目。这是我特别激赏的一部分。繁中取简，百万军中取敌首级，不是容易的任务，首先得对庞大的源码有清晰的认识，再有坚定而正确的诠释主轴，知道什么要砍，什么要留，什么要注释。

阅读此书，不但得以进入我所谓的第一学习境界，甚且由于关键源码的提供，得以进入第二境界。此书也适度介绍某些 STL 扩充技术。例如6.8 节介绍如何以 smart pointer 使 STL 容器具有"reference semantics"（STL 容器原本只支持“valuesemantics”），7.5.2 节介绍一个订制型 iterator,10.1.4 节介绍一个订制型 stack，10.2.4 节介绍一个订制型 queue，15.4 节介绍一个订制型 allocator。虽然篇幅都不长，只列出基本技法，但对于想要扩充 STL 的程序员而言，有个起始终究是一种实质上的莫大帮助。就这点而言，此书又进入了我所谓的第三学习境界。

正如其副标题所示，本书兼具学习用途及参考价值。在国际书市及国际 STL 相关研讨会上，此书都是首选。盛名之下无虚士，诚不欺也。

[Lippman98] : Ct+ Primer, 3rd Edition, by Stanley Lippman and Josée Lajoie, AddisonWesley Longman, 1998. 1237 pages.繁体中文版：《C++ Primer 中文版》，侯捷译，华中理工大学出版社 1999，1237页。

CHPrimor

Scanley B Lippman

DSoC Lajole

这是一本 C++ 百科经典，向以内容广泛说明详尽着称。其中与 template 及 STL 直接相关的章节有：

chap6: Abstract Container Typeschap10: Functionchap12: The Generic Algorithmschap16: Class Templatesappendix: The Generic

与 STL 实现技术间接相关的章节有：

chap15: Overloaded Operators and User Defined Conversions

书中有大量范例，尤其附录列出所有 STL 泛型算法的规格、说明、实例，是极佳的学习资料。不过书上有少数例子，由于作者疏忽，未能完全遵循 C++ 标准，仍沿用旧式写法，修改方式可见 www.jjhou.com/errata-cpp-primer-appendix.htm.

这本 C++ 百科全书并非以介绍泛型技术的角度出发，而是因为 C++涵盖了 template 和 STL，所以才介绍它。因此，在相关组织上，稍嫌凌乱。不过我想，没有人会因此对它求全责备。

[Noble01]: Small Memory Software - Patterns for systems with limited memory, by JamesNoble & Charles Weir, Addison Wesley, 2001. 333 pages.简体中文版：《内存受限系统之设计模式》，侯捷/王飞译，华中科技大学出版社2002，333页。

Small MemorySoftwarePapieces for linited

此书与泛型技术、STL 没有任何关联。然而由于 SGI STL allocator（空间配置器）在内存配置方面运用了 memory pool 手法，如果能够参考此书所整理的一些内存管理经典手法，颇有助益，并收触类旁通之效。

[Struostrup97]: The Ct+ Programming Language, 3rd Editoin, by Bjarne Stroustrup,Addison Wesley Longman, 1997. 910 pages 繁体中文版：《C++程序语言经典本》，叶秉哲译，儒林1999，总页数未录。

HISENESTROUSTRUP

这是一本 C++ 百科经典，向以学术权威（以及口感艰涩©）著称。本书内容直接与 template 及 STL. 相关的章节有：

chap3: A Tour of the Standard Librarychap13: Templateschap16: Library Organization and Containerschap17: Standard Containerschap18: Algorithms and Function Objectschap19: Iterators and Allocators

与 STL 实现技术间接相关的章节有：

chapl1: Operator Overloading

其中第19 章对 Iterators Traits 技术的介绍，在 C++语法书中难得一见，不过蜻蜓点水不易引发阅读兴趣。关于 Traits 技术，［Austern98］表现极佳。-

这本 C++ 百科全书并非以介绍泛型技术的角度出发，而是因为 C++涵盖了 template 和 STL，所以才介绍它。因此在相关组织上，稍嫌凌乱。不过我想，没有人会因此对它求全责备.

[Weiss95]: Algorithms, Data Structures, and Problent Solving With Ctt, by Mark AllenWeiss, Addison Wesley, 1995, 820 pages

MARK

ALLEM

WEISS

此书和泛型技术，STL 没有任何关联。但是在你认识 STL 容器和 STL 算法之前，一定需要某些数据结构（如 red black tree, hash table, heap, set.） 和算法（如 quick sort, heap sort, merge sort, binary search.）以及 Big-Oh 复朵度标记法的学理基础。本书在学理叙述方面表现不俗，用字用例浅显易懂，颇获好评。

[Wayner00]: Free For All - How Linux and the Free Software Movement Undercut theHigh-Tech Titans, by Peter Wayner, HarperBusiness, 2000. 340 pages 繁体中文版：《开放原始码—Linux 与自由软件运动对抗软件巨人的故事》，蔡忆怀译，商周 2000，393页，

FREEconALL

HOM LINUX AND

THE FREE SOFTWARE MOVEMENT

UNDERCUT

THE HIGH-TECH TITANS

PETER

《STL 源码剖析》一书采用 SGI STL 实现版本为解说对象，而 SGI 版本属于源码开放架构下的一员，因此《STL 源码剖析》第一章对于 open source（源码开放精神）、GNU（由 Richard Stallman 创先领导的开放改革计划）、FSF （Free SoftwareFoundation，自由软件基金会）、GPL， （General Public License，广泛开放授权）等等有概要性的说明，皆以此书为参考依据。

## 附录 B　侯捷网站（本书支持站点简介）

B

侯捷网站

本书支持站点简介

侯捷网站是我的个人站点，收录写作教育生涯的所有足迹。我的所有作品的勘误、讨论、源代码下载、电子书下载等服务都在这个站点上进行。永久网址是 http://www.jjhou.com（中文繁体），中文简体镜像站点为 htp://jjhou.csdn.com。下面是进入侯捷网站后的画面，其中上窗口是变动主题，提供最新动态。左窗口是目录，右窗口是主画面：

檔案西檢瓶（） 罗的最景（）王料团貌明田）

現址 T）心 D'Swebindex hEm 2移至溙鎮坤

更新 B：2002.01.01 E10E MCE mInoL 寫信絡 Jhcu 選道授提2001大陸扣行郵細超皮

然杯区1009764 先脂嘉送还乙滾出 MEC22000 把販畫話

侯捷錒站

侯捷的話首質（Hame）

批評的，當类的，感觸的，建讀的、指正的，鼓勵的話，都請寫信給我。還捷基人 （hoamD

侯捷電干郵件信箱：加实炒42业，永這適月。使捷寫作年表（Hilonz& Flan） 含#a 美中整關線程衛市效照（taumg）

網站内容依屬性分類，再依發表日期揀列於左規窗。CH 保华廖置作之間標題明示 PDF 格式者，需 PDF reader 才能閱績，可至3H10a 红免費下載。銀路資颂化 FL 任何錯誤《錯別字、連結不正確、檔案無法開皆或關讀⋯）態請寫償告訴我。嬰聞。讀者來信與回腿 （Lelters）亞

讀者來函無法一一回覆，亦不不回覆至個人。如有回覆，刊於讀者回信與回選欄目中。旱期的繽者來信盥呵聰些深入微出 MFC 間放該蔬赦回應200007 來信摘鈺

解脫之味不獨飲2000.04本信摘208002來信摘堡開二之果不獨證2000/10 來信摘錢责饪書評20004】空位摘堡220242-來信 i 逆

發表是最好的記憶逗體匣嚦

侯捷電話敉文太陸出面經理（20004.231前）2001/01 請者來國設理

練從離處綀2001N2瓶者空时2理200103 請者來面整理

用從易處用200104 流者空可些理供繩蓍作侯擡譯作2001105 原新來可些理200106 蔬光來丽华票費油者：中研挽資訊所（虛擬主機）200107 旅五平的理

马我的電

左窗口之主目录，内容包括：首页网站日志侯捷其人侯捷写作年表（History）含计划英中繁简编程术语对照（Terms）C++ 标准与实作之间网络资源（URL）

读者来信与响应课程电子书开放程序源代码下载答客问（Q/A）作品勘误（errata）无责任书评 1 1993.01~1994.04无责任书评？ 1994.07~1995.12无责任书评3 1996.08~1997.11侯捷散文 1998侯捷散文.1999侯捷散文 2000

侯捷散文 2001侯捷散文 2002STL 系列文章〈PDF）《程序员》杂志文章侯捷著作侯捷译作作序推荐本书《STL 源代码剖析》出版后之相关服务，皆可于以上各相关字段中获得。

甲乙甲乙

## 附录 C　STLport 的移植经验（by 孟岩）

C

STLPor 的移植经验

by 孟岩

STL 是一个标准，各商家根据这个标准开发了各自的 STL 版本。而在这形形色色的 STL 版本中，SGI STL 无疑是最引人瞩目的一个。这当然是因这个 STL 产品系出名门，其设计和编写者名单中，Alexander Stepanov 和 Matt Austern 赫然在内，有两位大师坐镇，其代码水平自然有了最高保证。SGI STL 不但在效率上一直名列前茅，而且完全依照 ISO C++之规范设计，使用者尽可放心。此外，SGI STL 做到了 thread-safe，还体贴地为用户增设数种组件，如 hash, hash_map, hash._multimap，slist 和 rope 容器等等。因此无论在学习或实用上，SGI STL 应是首选。

无奈，SGI STL 本质上是为了配合 SGI 公司自身的 UNIX 变体 IRIX 而量身定做，其它平台上的 C++编译器想使用 SGI STL，都需要一番周折。著名的 GNU C++虽然也使用 SGISTL，但在发行前已经过调试整合。一般用户，特别是 Windows 平台上的 BCB/VC 用户要想使自己的 C++编译器与 SGI STL 共同工作，可不是一件容易的事情。俄国人 Boris Fomitchev 注意到这个问题之后，建立了一个免费提供服务的项目，称为 STLport，旨在将 SGISTL 的基本代码移植到各主流编译环境中，使各种编译器的用户都能够享受到 SGI STL 带来的先进机能。STLport 发展过程中曾接受 Matt Austern 的指导，发展到今天，已经比较成熟。最新的 STLport 4.0，可以从 www.stlport.org 免费下载，zip 文件体积约1.2M，可支持各主流 C++编译环境的移植。BCB 及 VC 当然算是主流编译环境，所以当然也得到了 STLport 的关照。但据笔者实践经验看来，配置过程中还有一些障碍需要跨越，本文详细指导读者如何在 Borland C++Builder 5.5 及 Visual C++ 6.0 环境中配置 STLport.

首先请从 www.stlport.org 下载 STLport 4.0 的 ZIP 文件，文件名 stlport-4.0.zip。然后利用 WinZip 等工具展开。生成 stpor-4.0目录，该目录中有（而且仅有）一个子目录，名称亦为 stiport-4.0，不妨将整目录拷贝到你的合适位置，然后改一个合适的名字，例如配合 BCB 者可名为 STLABC，等等。

下面分 BCB 和 VC 两种情形来描述具体过程。

Borland C++Builder 5

Borland C++Builder5 所携带的 C++编译器是5.5版本，在当前主流的 Windows 平台编译器中，对 ISO C++ Standard 的支持是最完善的。以它来配合 SGI STL 相当方便，也是笔者推荐之选。手上无此开发工具的读者，可以到 www.borland.com 免费下载 Borland C++ 5.5 编译器的一个精简版，该精简版体积为 8.54MB，名为 freecommandlinetools1.exe，乃一自我解压缩安装文件，在 Windows 中执行它便可安装到你选定的目录中。展开后体积 5OMB。

以下假设你使用的 Windows 安装于 C:Windows 目录。如果你有 BCB5，假设安装于 C:VProgram Files BorlandCBuilder5：如果你没有 BCBS，而是使用上述的精简版 BCC，则假设安装于 C:IBCC55 目录。STLport 原包置于 C:SSTL4BC，其中应有以下内容<目录>doc<目录>1ib<目录> src<目录>stlport<目录> test

文件 ChangLog

文件 Instal1

文件 Readme

文件 rodo

请确保 C:Program Files Borland CBuilderSUBin 或 C:UBCCSSVBin 已登记于你的 Path 环境变量中。

笔者推荐你在安装之前读一读 Install 文件，其中讲到如何避免使用 SGI 提供的 iostream。如果你不愿意使用 SGI iostream，STLport 会在原本编译器自带的 iostream 外加一个 wrapper，使之能与 SGI STL 共同合作。不过 SGI 提供的 iostream 标准化程度好，和本家的 STL 代码配合起来速度也快些，所以笔者想不出什么理由不使用它，在这里假定大家也都乐于使用 SGl iostream。有不同看法者尽可按照 Install 文件的说法调整。

下面是逐一步骤（本任务均在 DOS 命令状态下完成，请先打开一个 DOS 窗口）：

移至 C:Program Files Borland CBuilder5Vbin，使用任何文字编辑器修改以下两个文件。文件 bcc32.cfg 改为：-I"C:\STL4BC\stlport";\"C:\Program Files\Borland\CBuilder5\Include";\"C: \Program Files|Borland\CBuilder5\Include\vcl"-L"C: \STL4BC\LIB"; \"C:\Program Files\Borland\CBuilder5\Lib";\"C: \Program"C: \Program Files\Borland\CBuilder5\Lib\release"以上为了方便阅读，以“符号将很长的一行折行。本文以下皆如此。

文件二 ilink32.cfg 改为：-L"C:\STLABC\LIB"; \"C:\Program Files|Borland\CBuilder5\Lib"; \"C: \Program Files\Borland\CBuilder5\Liblobj";\"C: \Program Files\Borland\CBuilder5\Lib\release"

C:BCC5SUBIN 目录中并不存在这两个文件，请你自己用文字编辑器手工做出这两个文件来，内容与上述有所不同，如下。文件一 bcc32.cfg 内容：-I"C:\STL4BC\stlport"; "C: \BCC55\Include";-L"C:\STL4BC\LIB"; "C: \BCC55\Lib";文件二 ilink32.cfg 内容：-L"C: \STL4BC\LIB"; "C: \BCC55\Lib";

2. 进入 C：\STLABCISRC 目录。3. 执行命令 copy bcb5.mak Makefile。4. 执行命令 make clean all.

这个命令会执行很长时间，尤其在老旧的机器上，可能运行30分钟以上。屏幕不断显示工作情况，有时你会看到好像在反复做同样几件事，请保持耐心，这其实是在以不同编译开关建立不同性质的目标库。5.经过一段漫长的编译之后，终于结束了。现在再执行命令 make instal1。这次需要的时间不长。6. 来到 C:STL4BCLIB 目录，执行：copy *.all c: \windows\system;7.大功告成。下面一步进行检验。rope 是 SGI STL 提供的一个特有容器，专门用来对付超大规模的字符串。string 是细弦，而 rope 是粗绳，可以想见 rope 的威力。下面这个程序有点暴殄天物，不过倒也还足以做个小试验：

|issgist1.cpp#include <iostream>#include <rope>

using namespace std;

int main()｛

// crope 就是容纳 char-type string 的 rope 容器

crope bigstrl("It took me about one hour ");

crope bigstr2("to plug the STLport into Borland Ctt!");

crope story = bigstr1 + bigstr2;

cout « story «< endl;

return 0;)//~issgist1.cpp

现在，针对上述程序进行编译：bcc32 issgist1.cpp。咦，怪哉，linker 报告说找不到 stlport_bcc_static.lib，到 C:ISTL4BCULIB 看个究竟，确实没有这个文件，倒是有一个 stlport._bcb55_static.lib。笔者发现这是 STLport 的一个小问题，需要将链接库文件名称做一点改动：copy stlport_bcb55_static.lib

这个做法颇为稳妥，原本的 stlport_bcbS5_static.lib 也保留了下来。以其它选项进行编译时，如果遇到类似问题，只要照葫芦画瓢改变文件名称就没问题了。

现在再次编译，应该没问题了。可能有一些警告讯息，没关系。只要能运行，

就表示 rope 容器起作用了，也就是说你的 SGI STL 开始工作了。

Microsoft Visual C++ 6.0

Microsoft Visual C++ 6.0是当今 Windows 下 C++编译器主流中的主流，但是对于 ISO C++的支持不尽如人意。其所配送的 STL 性能也比较差。不过既然是主流，STLport 自然不敢怠慢，下面介绍 VC 中的 STLport 安装方法。

以下假设你使用的 Windows 系统安装于 C:WWindows 目录，VC 安装于 C:lProgram Files|Microsoft Visual StudiolVC98其中应有以下内容<目录>doc<目录>1ib<目录>src<目录>stlport<目录>test 文件 ChangLog 文件 Instal1文件 Readme 文件 Todo 请确保 C:Ptogram Files Microsoft Visual StudioVC98lbin 已设定在你的 Path 环境变量中。

下面是逐一步骤（本任务均在 DOS 命令状态下完成，请先打开一个 DOS 窗

口）

1. 移至 C:IProgram Files MMicrosoft Visual StudiolVC98中，使用任何文字编辑器修改文件 vcvars32.bat。将其中原本的两行：setINCLUDE=8MSVCDi18\ATL\ INCLUDE; 8MSVCDir8\ INCLUDE; 8MSVCDir8|MFC\INCLUDE; 8INCLUDE&set LIB=8MSVCDi18\LIB; 8MSVCDi18\MFC\LIB;8LIB8

改成

INCLUDE=C:\STL4VC\stlport; 8MSVCDir8\ATL\INCLUDE;8MSVCDir8\INCLUDE; \8MSVCDİI&\MFC\INCLUDE; 8INCLUDE&set LIB=C: \STL4VC\1ib; 8MSVCD118\LIB; 8MSVCDir8\MFC\LIB;8LIB8

以上为了方便阅读，以“\符号将很长的一行折行。

修改完毕后存盘，然后执行之。一切顺利的话应该给出一行结果 Setting environment for using Microsoft Visual Ct+ tools.如果你缺省的 DOS 环境空间不足，这个 BAT 档执行过程中可能导致环境空间不足，此时应该在 DOS 窗口的“内容”对话框中找到“内存”附页，将“起始环境”（下拉式选单）改一个较大的值，例如 1280 或2048。然后再开一个 DOS 窗口，重新执行 vcvars32.bat。2. 进入 C:ISTLAVCISRC 目录。3. 执行命令 copy vc6.mak Makefile4. 执行命令 make clean al1如果说 BCB 编译 STLport 的时间很长，那么 VC 编译 STLport 的过程就更加漫长了。屏幕反反复覆地显示似乎相同的内容，请务必保持耐心，这其实是在以不同编译开关建立不同性质的自标库。5.经过一段漫长的编译之后，终于结束了。现在你执行命令 make instal1。这次需要的时间不那么长，但也要有点耐心。6. 大功告成。下一步应该检验是不是真的用上了 SGI STL。 和前述的 BCB 过程差不多，找一个运用了 SGI STL 特性的程序，例如运用了 rope,slist, hash._set，hash_map 等容器的程序来编译。注意，编译时务必使用以下格式 c1 /GX /MT program.cpp 这是因为 SGI STL 大量使用了 try..throw...catch，而 VC 缺省情况下并不支持此一语法特性。/GX 要求 VC++编译器打开对异常处理的语法支持。MT 则是要求 VC linker 将本程序的 obj 文件和 libcmt.lib 连接在一起—因为 SGI STL 是 thread-safe，必须以 multi-thread 的形式运行。

如果想要在图形接口中使用 SGI STL，可在 VC 整合环境肉调整 Project！Setting（Alt+F7），设置编译选项，请注意一定要选用 MMT 和/GX，并引入选项/Ic:Ist14vc\stlport*/libpath:c:\st14vc\lib.

整个过程在笔者的老式 Pentium 150机器上耗时超过3小时，虽然你的机器想必快得多，但也必然会花去出乎你意料的时间。全部完成后，C:ISTLAVC 这个目录的体积由原本区区4.4M 膨胀到可怕的333M，当然这其中有300M 是编译过程产生的.obj 档，如果你确信自己的 STLport 工作正常的话，可以删掉它们，空出硬盘空

间。不过这么一来若再进行一次安装程序，就只好再等很长时间。

另外，据笔者勘察，STLport 4.0所使用的 SGI STL 并非最新问世的 SGI STL3.3版本，不知道把 SGI STL3.3 的代码导入 STLport 会有何效果，有兴趣的读者不妨一试。

大致情形就是这样，现在，套用 STLport 自带文件的结束语：享受这一切吧(Have fun!)

孟岩2001-3-11
