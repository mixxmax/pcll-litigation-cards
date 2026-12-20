---
title: "EX01-K · Knowledge 规则"
description: "知识卷答题规则：题型识别、作答结构与时间分配。"
cohort: "2026-27"
type: condensation
card: "KX"
updated: "2026-12-20"
---

# EX01-K · Knowledge｜规则

EX02-K 模板

**说明**：按程序主题分节（A 至 M），共 102 个子题。每个子题下的内容由脚本从对应制度卡的「答题块」汇编而来（标有「勿在此处修改」），只收考场上直接抄写的栏目：题面信号、给分句、后果句、期限句、常见错误、范文和连带考点（只列子题编号）；中文规则要点和往届考法留在制度卡的答题块中。修改时只改制度卡中的答题块，再运行 `_workspace/backup-2026-12-13-answer-blocks/compile_blocks.py`。本文件手写的部分是目录、题面关键词索引、术语对照、按客户目标查程序（逆向索引）、常见组合、各主题规则总览、各子题的情形区分和文末附录。一问多点时，先按 EX02-K「第一步　拆点」把小问拆成问点，再用本文件的「常见组合」表和各答题块的「连带考点」找齐所需子题。

**目录**：[制度卡对照](#制度卡对照) · [题面关键词索引](#题面关键词索引) · [术语对照](#术语对照) · [常见组合](#常见组合一问多点时按此查) · [按客户目标查程序](#按客户目标查程序逆向索引) · [A　接案、时效与诉前](#a接案时效与诉前) · [B　令状、送达与管辖](#b令状送达与管辖) · [C　诉答、追加与修订](#c诉答追加与修订) · [D　审讯前取得判决与中期付款](#d审讯前取得判决与中期付款) · [E　中间申请及命令](#e中间申请及命令) · [F　披露与证据](#f披露与证据) · [G　案管、违令与审讯](#g案管违令与审讯) · [H　禁令与财产保全](#h禁令与财产保全) · [I　和解、付款与撤诉](#i和解付款与撤诉) · [J　讼费与评税](#j讼费与评税) · [L　执行及回收](#l执行及回收) · [M　上诉及暂缓](#m上诉及暂缓) · [附　往届与本届口径冲突、易错](#附往届与本届口径冲突易错选路知识卷)

## 制度卡对照

本册与制度卡统一用主题字母称呼：A 主题的子题看 A 卡，依此类推。每个子题下的「制度卡」一行写明卡、章节和原卡号，例如「D 卡 · 0E Setting Aside Default Judgment（CO06-09）」。制度卡的章节号保留「0」字头（0B、0C……），以免与主题字母、子题编号混淆。附卡（誓章）虽属起草卷，知识卷中凡涉及誓章内容、传闻来源或证物形式（例如 O.14 反对誓章），也要翻附卡。

| 主题 | 卡 | 原卡号 |
| --- | --- | --- |
| A 接案、时效与诉前 | A 卡 | CO01 |
| B 送达、认收与管辖 | B 卡 | CO03 |
| C 诉答 | C 卡 | CO04-05-10 |
| D 审讯前取得判决 | D 卡 | CO06-09 |
| E 中间申请与命令 | E 卡 | CO07 |
| F 披露与证据 | F 卡 | CO08 |
| G 案件管理与审讯 | G 卡 | CO11 |
| H 临时救济 | H 卡 | CO13 |
| I 和解与正式要约 | I 卡 | CO14 |
| J 讼费 | J 卡 | CO17 |
| L 执行 | L 卡 | CO18 |
| M 上诉 | M 卡 | CO19 |
| 起草卷附卡 | 附卡 誓章 | CO16 |

## 题面关键词索引

读题后，先用题目中的事实词在下表找到子题编号，再翻到该子题。一个小问出现几组关键词，就分别找几个子题。

**接案与诉前**

| 题面关键词 | 子题 |
| --- | --- |
| 商号、集团、董事、合伙人，谁是原告或被告 | [A1](#a1-诉权与法院) |
| 去哪个法院起诉、法院金钱管辖上限、约定利息是否计入 | [A1](#a1-诉权与法院) |
| 时效、违约日与发现损失日不同 | [A2](#a2-时效与保护性令状) · [A3](#a3-潜在损害与迟知) |
| 人身伤害、死亡、未成年人、精神上无行为能力人 | [A4](#a4-人伤死亡与未成年) · [B3](#b3-对公司合伙海外公司与无行为能力人送达) · [A7](#a7-未成年人和解) |
| 诉前信、LBA、调解 | [A5](#a5-诉前信与调解) |
| 法援、无力负担讼费、讼费预估 | [A6](#a6-费用与诉讼资格) |
| 未成年人或无行为能力人和解 | [A7](#a7-未成年人和解) |

**送达与认收**

| 题面关键词 | 子题 |
| --- | --- |
| 令状快满一年、续期 | [B1](#b1-令状有效期与续期) |
| 挂号信、投入信箱、实际收件日 | [B2](#b2-对个人送达的方式) · [B4](#b4-推定送达日与反证) |
| 有限公司、注册办事处、合伙商号、海外公司 | [B3](#b3-对公司合伙海外公司与无行为能力人送达) |
| 找不到被告、仍用电话或电邮联络 | [B5](#b5-替代送达) |
| 被告在境外、内地公司、追加外地当事人 | [B6](#b6-境外送达) |
| 管辖权异议、仲裁条款、认收是否等于服从管辖 | [B7](#b7-认收送达与管辖权异议) |
| within、after、before、clear days、公众假期、八月 | [B8](#b8-期限计算) |
| 被告称未收到令状、送达瑕疵 | [B9](#b9-送达不当的后果) · [D3](#d3-撤销缺席判决) |

**诉答**

| 题面关键词 | 子题 |
| --- | --- |
| SoC、Defence、Reply 的期限，诉答关闭 | [C1](#c1-诉答期限与关闭) |
| 是否须交 Reply | [C2](#c2-逐段回应与-reply) |
| 抵销、反申索 | [C3](#c3-抵销与反申索) |
| 制造商、分包商、检验机构、共同侵权人 | [C4](#c4-第三方与分担) · [C9](#c9-直接被告与第三方) |
| 第三方通知、第三方是否出庭 | [C4](#c4-第三方与分担) · [C10](#c10-第三方通知后的程序) |
| 详情不足、欺诈未详述 | [C5](#c5-详情与剔除) |
| 修改诉状、时效届满后修改、加当事人 | [C6](#c6-修改与过时效) |
| 新论点与原诉答不一致、另立选择性抗辩 | [C6](#c6-修改与过时效) |
| 剔除诉状、滥用程序 | [C7](#c7-剔除与滥用) |
| 当事人名称或地址写错、认收误勾 | [C8](#c8-改令状与改认收) |

**审讯前取得判决**

| 题面关键词 | 子题 |
| --- | --- |
| 不认收、交回不拟抗辩的认收书 | [D1](#d1-未认收与不拟抗辩)（最早入判日先看 [B4](#b4-推定送达日与反证) → [B7](#b7-认收送达与管辖权异议) → [B8](#b8-期限计算)） |
| 逾期不交 Defence | [D2](#d2-未交-defence)（抗辩期限先看 [C1](#c1-诉答期限与关闭)） |
| 撤销缺席判决、真实抗辩 | [D3](#d3-撤销缺席判决) |
| 被告承认责任、不打算抗辩、想省讼费（交认收书并表明不拟抗辩，不用 O.13A） | [D1](#d1-未认收与不拟抗辩) |
| 被告承认欠款但需要分期，或只承认责任（Form 16、16A、16C） | [D4](#d4-正式承认与分期) · [D9](#d9-认责失权与重新报价) |
| 在函件或诉状中承认事实 | [D5](#d5-承认事实直接入判) |
| 简易判决、O.14、没有真实抗辩 | [D6](#d6-简易判决入口) · [D7](#d7-抵御-o14) |
| 书面合约有完整协议条款，被告称另有口头附带协议 | [D7](#d7-抵御-o14) |
| 中期付款、急需现金 | [D8](#d8-中期付款) |
| 欠款大部分无争议：部分承认、余额简易判决、中期付款 | [D5](#d5-承认事实直接入判) · [D6](#d6-简易判决入口) · [D8](#d8-中期付款) |
| 有条件许可、付款入庭作为条件 | [D10](#d10-诉状本身残缺与有条件许可) |

**中间申请**

| 题面关键词 | 子题 |
| --- | --- |
| 传票、聆讯日、clear days | [E1](#e1-普通传票与排期)（完整日的数法看 [B8](#b8-期限计算)） |
| 讼费担保、原告在海外或是空壳公司 | [E2](#e2-讼费担保) |
| 同意令、Tomlin 命令、和解条款 | [E3](#e3-命令和解及执行措辞) |

**披露与证据**

| 题面关键词 | 子题 |
| --- | --- |
| 几份文件应否披露、列在哪一栏 | [F0](#f0-先认文件类型披露题入口) |
| 文件清单（list of documents）的交换期限与格式 | [F1](#f1-自动披露与遗失) · [G1](#g1-诉答关闭至-cms) |
| 网上视频、录音、电子文件：须否披露、能否作证据 | [F0](#f0-先认文件类型披露题入口) · [F1](#f1-自动披露与遗失) · [F7](#f7-新证人与传闻) · [F8](#f8-专家与第二意见) |
| 文件已销毁或遗失、补充清单 | [F1](#f1-自动披露与遗失) |
| 律师信、法律意见、without prejudice、内部调查 | [F2](#f2-保密与法律特权) |
| 内部律师、律师意见被误发给对方、起诉自己律师（特权是否丧失） | [F2](#f2-保密与法律特权) |
| 想把披露文件外传或用于别的程序 | [F3](#f3-检视真实性及使用) |
| 对方漏列文件、特定披露 | [F4](#f4-特定披露) |
| 银行或第三方持有资料、诉前披露 | [F5](#f5-第三方资料) |
| 质问、interrogatories | [F6](#f6-质问与不遵从) |
| 新证人、传闻证据 | [F7](#f7-新证人与传闻) |
| 证人陈述未签署、没有 statement of truth；补充或扩充证人陈述（amplify） | [F7](#f7-新证人与传闻) · [G7](#g7-正审与缺席) |
| 专家、单一共同专家、第二意见 | [F8](#f8-专家与第二意见) |
| 对方整份清单不可靠 | [F9](#f9-清单不全与宣誓核实) |
| 证人不愿作证、下落不明、subpoena | [F10](#f10-证人不愿作证) |
| 文件被指伪造、真实性 | [F11](#f11-争议文件真伪) |
| 证人在境外或长期不在港 | [F12](#f12-证人在境外) |

**案件管理与审讯**

| 题面关键词 | 子题 |
| --- | --- |
| 排期问卷、CMS | [G1](#g1-诉答关闭至-cms)（诉答关闭日先看 [C1](#c1-诉答期限与关闭)） |
| 调解 | [G2](#g2-调解与早期和解) |
| 延期、里程碑日期 | [G3](#g3-普通延期与里程碑) |
| unless order、逾期即剔除、宽免制裁 | [G4](#g4-unless-order-与宽免) |
| CMC、律师未出庭 | [G5](#g5-cmc-与缺席) |
| PTR、审讯文件册 | [G6](#g6-ptr-与审讯文件) |
| 正审、一方缺席 | [G7](#g7-正审与缺席) |
| 双方或一方在审讯时不出庭 | [G7](#g7-正审与缺席) |
| 审讯超时、证人重复 | [G8](#g8-把审讯控制在估时内) |
| 证人或当事人临时患病、申请押后审讯 | [G8](#g8-把审讯控制在估时内) · [G3](#g3-普通延期与里程碑) |
| 列出认收后至审讯的全部步骤 | [G9](#g9-认收之后到审讯的全部步骤) |

**临时救济**

| 题面关键词 | 子题 |
| --- | --- |
| 停止侵权、维持现状 | [H1](#h1-禁止性临时禁令) |
| 离职员工的不招揽、不竞争条款（限制性条款、营业限制） | [H1](#h1-禁止性临时禁令) · [H2](#h2-强制令与实质终局) |
| 强制令、拆除、恢复原状 | [H2](#h2-强制令与实质终局) |
| 情况紧急、单方申请、通知 | [H3](#h3-通知法院与聆讯) |
| 申请人隐瞒或漏报重要事实 | [H4](#h4-充分披露与撤令) |
| 赔偿承诺、财力、强化担保 | [H5](#h5-赔偿承诺与强化) |
| 转移资产、清空账户、Mareva | [H6](#h6-mareva-冻结) |
| 追踪被骗款项、所有权禁制令 | [H7](#h7-财产权收款公司与银行) |
| 银行未获通知、冻结后取款 | [H8](#h8-令后转账与藐视) |
| 证据可能被毁、搜查令 | [H9](#h9-search-order-与保全) |
| 解除或变更冻结令、生活费、复讯指示的期限 | [H10](#h10-冻结解除及判后追收) |
| 资产在海外、全球冻结 | [H11](#h11-境外冻结与资产披露) |

**和解**

| 题面关键词 | 子题 |
| --- | --- |
| without prejudice、Calderbank | [I1](#i1-和解通信) · [I6](#i6-calderbank-与正式制度) |
| 正式要约、付款入法院、Form 23 | [I2](#i2-正式要约与付款) |
| 象征性金额付款、双方撤回各自承担讼费（drop hands） | [I2](#i2-正式要约与付款) · [I6](#i6-calderbank-与正式制度) |
| 逾期接受要约或付款 | [I3](#i3-接受撤回及提款) |
| 判决与付款比较、利息 | [I8](#i8-连续报价计算) → [I4](#i4-被告付款与判决)（有两份以上提议或需逐份算利息时先做 I8） |
| 判决附 costs order nisi，要求变更讼费命令 | [I4](#i4-被告付款与判决) · [J7](#j7-费用获判评定与支付) · [J2](#j2-中间费用词义) |
| 原告的要约 | [I5](#i5-原告要约与平局)（有两份以上提议时先做 [I8](#i8-连续报价计算)） |
| 撤诉、撤去一名被告 | [I7](#i7-撤诉与重诉) |

**讼费**

| 题面关键词 | 子题 |
| --- | --- |
| 各有胜负、真正胜方 | [J1](#j1-谁是真正胜方) |
| costs in the cause 等讼费命令用语 | [J2](#j2-中间费用词义) |
| indemnity、即时评定、取回中间申请讼费 | [J3](#j3-讼费基础及即时评定) · [J7](#j7-费用获判评定与支付) |
| 大律师证明书（certificate for counsel） | [J3](#j3-讼费基础及即时评定) |
| 讼费单金额与评定方式（HK$200,000 以下或以上） | [J4](#j4-正式评税与复核) |
| 评税、讼费单 | [J4](#j4-正式评税与复核) |
| O.62A 评税要约 | [J5](#j5-评税要约与净额) |
| 非当事人讼费、律师浪费讼费 | [J6](#j6-非当事人与律师责任) |

**执行**

| 题面关键词 | 子题 |
| --- | --- |
| 不知道债务人有什么财产、问询 | [L1](#l1-判后资产与问询) |
| 店内货物、车辆、机器 | [L2](#l2-扣押动产) |
| 判决后债务人要求暂缓执行、按月分期付款（O.47 r.1） | [L2](#l2-扣押动产) · [L5](#l5-收款策略与竞合) |
| 银行存款、第三人欠债务人的钱 | [L3](#l3-银行扣债) |
| 物业、股份、按揭、联权共有、婚姻居所 | [L4](#l4-押记与出售) |
| 合伙经营的铺位或合伙财产 | [L4](#l4-押记与出售) · [L2](#l2-扣押动产) |
| 多种执行手段、资产不足 | [L5](#l5-收款策略与竞合) |
| 外国分行存款、清盘 | [L6](#l6-境外存款与集体清偿) |

**上诉**

| 题面关键词 | 子题 |
| --- | --- |
| 聆案官（Master）的决定 | [M1](#m1-聆案官上诉) |
| 原讼法庭法官或区域法院的决定 | [M2](#m2-cfi-法官与区院上诉) |
| 许可门槛、事实认定 | [M3](#m3-许可事实与裁量) |
| 上诉时发现新证据或新论点 | [M4](#m4-新证据与新论点) |
| 聆案官决定后再上诉至法官、上诉庭（两级） | [M1](#m1-聆案官上诉) · [M2](#m2-cfi-法官与区院上诉) · [M3](#m3-许可事实与裁量) · [M9](#m9-许可之后的上诉程序) |
| 暂缓执行、逾期上诉 | [M5](#m5-stay-与逾期) |
| 终审法院、被上诉人另争理由 | [M6](#m6-被上诉人与终审法院) |
| 上诉讼费担保 | [M7](#m7-上诉讼费担保) |
| 宣判后命令尚未盖印 | [M8](#m8-宣判后未盖印) |
| 获准许可后至上诉聆讯的步骤 | [M9](#m9-许可之后的上诉程序) |

## 术语对照

本资料与英文答题中常用的对应写法。同一事物在不同子题中如有不同中文说法，以本表为准。

| 中文 | 英文 | 说明 |
| --- | --- | --- |
| 认收 | acknowledgment of service（AOS） | 被告送达认收书，表明是否拟抗辩 |
| 正式承认（材料中也写作「认责」） | admission（O.13A：Form 16、16A、16C） | 以法定表格承认全部、部分申索或责任 |
| 最终判决 | final judgment | 金额已确定的判决 |
| 责任判决（损害另评） | interlocutory judgment（damages to be assessed） | 见于三处：未算定申索的缺席判决（O.13、O.19）；O.13A 承认责任后的判决（Form 16C、16D、16E）；O.14 只判责任 |
| 付款入法院／正式要约 | sanctioned payment／sanctioned offer（O.22） | 被告就金钱申索须付款入法院；非金钱或原告一方用正式要约 |
| 净日 | clear days | 两端都不计 |
| 复讯日 | return day／return date | 单方命令后双方到庭的聆讯日 |
| 默示承诺 | implied undertaking | 披露文件只限本案使用；「用于别的程序」「外传」「collateral use」都指这一问题 |
| 解除制裁 | relief from sanctions（O.2 rr.4–5） | 违反 unless order 后 14 日内申请 |
| 讼费担保 | security for costs | 被告请求原告提供 |
| 质问 | interrogatories（O.26） | 向对方提出、须以誓章答复的书面问题 |
| 传召出庭令 | subpoena ad testificandum（O.38） | 强制证人出庭 |
| 押记令（暂准／绝对） | charging order nisi／absolute（O.50） | 对物业或证券设定担保，出售须另行申请 |
| 扣押令 | writ of fieri facias（fi fa） | 扣押并变卖债务人的货物 |
| 第三债务人扣押令 | garnishee order（O.49） | 扣取第三人欠债务人的款项，例如银行存款 |

## 按客户目标查程序（逆向索引）

本表只列按客户目标才能找到的程序；题面已有明确事实（如被告在境外、债务人有银行存款或物业）的，直接用题面关键词索引。

题目问「客户想达到某目的，可以怎么做」时，先在这里按目标找到可用的程序，再到所链子题看条件、规则和范文；答题结构用 EX02-K 题型 6。一个目标常有几条路，要逐一比较条件后再建议。

### 接案与起诉前

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 尽快追回欠款、先给对方压力 | 先发诉前信并给合理期限；对方仍不付，按金额选法院发令状；有承认或无可争辩的抗辩时走缺席判决、承认或简易判决 | [A5](#a5-诉前信与调解) · [A1](#a1-诉权与法院) · [D1](#d1-未认收与不拟抗辩) · [D4](#d4-正式承认与分期) · [D6](#d6-简易判决入口) |
| 时效快到期，来不及准备 | 先发保护性令状停止时效；令状 12 个月内送达，送达时钟独立起算 | [A2](#a2-时效与保护性令状) · [B1](#b1-令状有效期与续期) |
| 担心发诉前信会让对方转移资产 | 不先发信，直接考虑单方 Mareva 或专有禁制令 | [H6](#h6-mareva-冻结) · [H7](#h7-财产权收款公司与银行) · [A5](#a5-诉前信与调解) |
| 起诉前就要拿到对方或第三方的文件 | 依 HCO s.41／s.42 申请诉前披露；第三方参与了不法行为的，考虑 Norwich Pharmacal | [F5](#f5-第三方资料) |

### 送达与管辖

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 找不到被告，令状送不出去 | 先查册、多次到访并记录；仍不可行，依 O.65 r.4 申请替代送达；令状将过期的申请续期 | [B2](#b2-对个人送达的方式) · [B5](#b5-替代送达) · [B1](#b1-令状有效期与续期) |
| 作为被告，不想在香港应讼 | 认收时表明只就管辖权抗辩，在抗辩书期限内依 O.12 r.8 申请撤销送达或搁置 | [B7](#b7-认收送达与管辖权异议) |

### 取得判决

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 被告不应讼，想尽快入判 | 核实送达有效、期限已过，按 O.13 或 O.19 申请缺席判决 | [D1](#d1-未认收与不拟抗辩) · [D2](#d2-未交-defence) |
| 被告的抗辩明显站不住 | 依 O.14 申请简易判决；被告须以誓章显示有可争辩的抗辩 | [D6](#d6-简易判决入口) · [D7](#d7-抵御-o14) |
| 审讯前先拿到部分款项 | 依 O.29 r.11 申请中期付款 | [D8](#d8-中期付款) |
| 作为被告，承认责任、不想花钱抗辩 | 送达认收书并表明不拟抗辩；O.13A 在认收书已表明不拟抗辩后不适用，只在需要分期或只承认责任时使用；往届评分表把以 O.13A 承认列为错误答案 | [D1](#d1-未认收与不拟抗辩) |
| 作为被告，承认欠款但想分期 | 在抗辩期限内以 Form 16／16C 承认并提出分期 | [D4](#d4-正式承认与分期) |
| 作为被告，想撤销已入的缺席判决 | 先核送达：不规则的作为权利撤销；规则取得的，须解释未应诉并显示有理据的抗辩 | [D3](#d3-撤销缺席判决) · [B9](#b9-送达不当的后果) |
| 作为被告，想保住审讯机会、反对简易判决 | 按排期提交反对誓章，以同期文件和具体争议显示真诚抗辩；条件过高时提出无力缴付的证据 | [D7](#d7-抵御-o14) · [D10](#d10-诉状本身残缺与有条件许可) |

### 诉答阶段

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 被告要抵减原告的获判金额 | 以 set-off 抗辩（O.18 r.17） | [C3](#c3-抵销与反申索) |
| 被告要原告付回款项 | 在抗辩书中加入反申索（O.15 r.2） | [C3](#c3-抵销与反申索) |
| 被告要第三人承担责任 | 发第三方通知（O.16 r.1），抗辩书送达后须许可 | [C4](#c4-第三方与分担) · [C10](#c10-第三方通知后的程序) |
| 原告想直接向被告提出的第三方追偿 | 申请追加该第三方为被告（O.15），而非依赖被告的第三方通知 | [C9](#c9-直接被告与第三方) · [C4](#c4-第三方与分担) |
| 己方诉状要改 | 按 O.20 修改；涉及时效届满的新诉因另核条件 | [C6](#c6-修改与过时效) · [C8](#c8-改令状与改认收) |
| 对方诉状含糊或不成立 | 先要求详情；仍不成立的申请剔除（O.18 r.19） | [C5](#c5-详情与剔除) · [C7](#c7-剔除与滥用) |

### 证据与披露

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 拿到对方漏列的文件 | 先发函要求，再以传票及誓章依 O.24 r.7 申请特定披露 | [F4](#f4-特定披露) · [F9](#f9-清单不全与宣誓核实) |
| 不让对方看到己方的某些文件 | 判断是否属法律意见特权、诉讼特权或 WP；保密本身不是特权 | [F0](#f0-先认文件类型披露题入口) · [F2](#f2-保密与法律特权) |
| 让不愿作证的证人出庭 | 先联络取证人陈述；不愿意的发 subpoena；地址不明的以质问或特定披露取得 | [F10](#f10-证人不愿作证) · [F6](#f6-质问与不遵从) |
| 需要专家证据 | 先取得法院许可；考虑单一联合专家 | [F8](#f8-专家与第二意见) |
| 想把对方披露的文件用于别的程序 | 受 implied undertaking 约束，须先取得许可 | [F3](#f3-检视真实性及使用) |

### 案件管理与审讯

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 己方来不及在期限内完成某步骤 | 先协商书面延期（适用 O.3 r.5(3) 的）；里程碑日期须向法院申请 | [G3](#g3-普通延期与里程碑) |
| 对方一再拖延不遵从指示 | 申请 unless order；对方违反后制裁自动生效 | [G4](#g4-unless-order-与宽免) |
| 己方违反了 unless order | 在 14 日内以传票及誓章申请宽免 | [G4](#g4-unless-order-与宽免) |
| 原告不推动案件 | 被告可自行申请案件管理指示 | [G1](#g1-诉答关闭至-cms) |

### 临时救济

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 防止对方转移资产 | 单方申请 Mareva 冻结令；可追踪特定款项的另求专有禁制令；命令送达持有资产的银行 | [H6](#h6-mareva-冻结) · [H7](#h7-财产权收款公司与银行) · [H8](#h8-令后转账与藐视) |
| 防止对方销毁证据 | 申请 preservation、delivery up 或 search order | [H9](#h9-search-order-与保全) |
| 客户无力继续负担讼费（个人或公司） | 个人可申请法援（核资格、经济审查与案情）；公司不能申请法援，须另行安排代表 | [A6](#a6-费用与诉讼资格) |
| 客户不想在誓章里提不利或难为情的事实 | 不可以：单方申请须全面坦白披露，隐瞒重要事实可致撤令 | [H4](#h4-充分披露与撤令) |
| 作为被告，被冻结后想在银行接获通知前动用款项 | 不可以：命令一经宣告即生效，协助违令者可构成藐视 | [H8](#h8-令后转账与藐视) |
| 要求对方停止某行为 | 申请禁止性临时禁令；要求对方作出某行为的另核强制令门槛 | [H1](#h1-禁止性临时禁令) · [H2](#h2-强制令与实质终局) |
| 作为被告，被冻结后要恢复必要开支 | 申请变更或撤销命令、放宽生活及营业费用例外，或要求加强担保 | [H10](#h10-冻结解除及判后追收) · [H4](#h4-充分披露与撤令) · [H5](#h5-赔偿承诺与强化) |
| 作为被告，担心赢了也收不回讼费 | 申请讼费担保（O.23 r.1、Cap. 622 s.905） | [E2](#e2-讼费担保) |
| 作为原告，对方要求巨额讼费担保 | 以资金困难由被告行为造成、命令会扼杀真实申索等理由反对 | [E2](#e2-讼费担保) |

### 和解

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 想和解，同时给对方讼费压力 | 作出 sanctioned offer 或 payment（O.22）；对方不接受而判决结果不如该要约时，承担讼费及利息后果 | [I2](#i2-正式要约与付款) · [I5](#i5-原告要约与平局) · [I8](#i8-连续报价计算) |
| 双方都撤回、各自承担讼费 | 只能用 Calderbank 信，O.22 没有这种安排 | [I6](#i6-calderbank-与正式制度) · [I7](#i7-撤诉与重诉) |
| 和解分期付款，要保密且违约即可执行 | 以 Tomlin Order 结案，不用一般终止通知 | [E3](#e3-命令和解及执行措辞) · [I1](#i1-和解通信) |
| 对方接受了付款后 | 依 O.22 r.17 以 Form 25 申请取款 | [I3](#i3-接受撤回及提款) |

### 讼费

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 中间申请胜诉后尽快拿到讼费 | 当庭申请即时评估并限期支付 | [J3](#j3-讼费基础及即时评定) · [J7](#j7-费用获判评定与支付) |
| 对讼费单金额有异议 | 正式评税并按期提出反对；可作评税要约 | [J4](#j4-正式评税与复核) · [J5](#j5-评税要约与净额) |

### 执行

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 想执行公司董事或债务人配偶的财产 | 不可以执行他人名下的财产，判决只针对债务人本人；但债务人与配偶联权共有的物业，可就债务人的权益申请押记令（先查净值、是否已签出售协议、配偶是否已申请附属济助） | [L5](#l5-收款策略与竞合) · [L4](#l4-押记与出售) |

### 上诉

| 客户想要 | 可用的程序（条件见子题） | 子题 |
| --- | --- | --- |
| 推翻聆案官的决定 | 向法官上诉；注意期限与新证据限制 | [M1](#m1-聆案官上诉) · [M4](#m4-新证据与新论点) |
| 上诉期间暂停执行判决 | 申请 stay，须证明有特别理由 | [M5](#m5-stay-与逾期) |

## 常见组合（一问多点时按此查）

拆点方法见 EX02-K 第一步　拆点。每个子题答题块末尾的「连带考点」列出更多组合。

| 组合 | 查阅次序 | 子题 | 往届例 |
| --- | --- | --- | --- |
| 制度＋期限：Mareva 复讯后按法院指示存档誓章与书面陈词 | H10 → B8；Master 算日方法第 2、4、5 步 | [H10](#h10-冻结解除及判后追收) · [B8](#b8-期限计算) | 2024-01 Q3(b) |
| 制度＋期限：送达是否有效，再算认收与缺席判决日期 | B2／B3／B4 → B8 → D1 | [B4](#b4-推定送达日与反证) · [B8](#b8-期限计算) · [D1](#d1-未认收与不拟抗辩) | 2025-08 Q1(b) |
| 制度＋期限：诉答各期限与诉答关闭 | C1 → B8；Master「Defence」「诉答关闭」行 | [C1](#c1-诉答期限与关闭) · [B8](#b8-期限计算) | 2023-07 Q4(a) |
| 制度＋期限：被告认收后逾期不交抗辩书，原告入判 | B7 → C1 → B8 → D2 | [B7](#b7-认收送达与管辖权异议) · [C1](#c1-诉答期限与关闭) · [B8](#b8-期限计算) · [D2](#d2-未交-defence) | — |
| 制度＋期限：诉答关闭后的排期问卷与案件管理传票 | C1 → G1 → B8 | [C1](#c1-诉答期限与关闭) · [G1](#g1-诉答关闭至-cms) · [B8](#b8-期限计算) | 2026-01 Q1 |
| 制度＋讼费：多份要约或付款，判决后的讼费与利息命令 | I8 → I4／I5 → J3 | [I8](#i8-连续报价计算) · [I4](#i4-被告付款与判决) · [I5](#i5-原告要约与平局) · [J3](#j3-讼费基础及即时评定) | 2022-08 Q5 |
| 先后程序：误认责任、unless 已过、想争责任又想和解 | D9 → G4 → I2 | [D9](#d9-认责失权与重新报价) · [G4](#g4-unless-order-与宽免) · [I2](#i2-正式要约与付款) | 2023-07 Q5(b) |
| 制度＋讼费：逾期接受付款后的讼费与利息命令 | I3 →（有两份以上提议时 I8）→ I4 → J3 | [I3](#i3-接受撤回及提款) · [I8](#i8-连续报价计算) · [I4](#i4-被告付款与判决) · [J3](#j3-讼费基础及即时评定) | 2023-07 Q4(c) |
| 制度＋补充资料：能否执行联权共有、已按揭的物业 | L4（题型 4 第 5 段） | [L4](#l4-押记与出售) | 2024-01 Q4(d) |
| 制度＋文件：Mareva 申请须披露什么、命令送达谁 | H4 → H6 → H8 | [H4](#h4-充分披露与撤令) · [H6](#h6-mareva-冻结) · [H8](#h8-令后转账与藐视) | 2025-08 Q3 |
| 制度＋期限：上诉许可与上诉通知的各个时钟 | M1／M2 → M9 → B8 | [M1](#m1-聆案官上诉) · [M9](#m9-许可之后的上诉程序) · [B8](#b8-期限计算) | 2025-08 Q4 |
| 境外送达＋认收＋抗辩期限＋第三方通知 | B6 → B7 → C1 → C4 → C10；Master 算日方法 | [B6](#b6-境外送达) · [B7](#b7-认收送达与管辖权异议) · [C1](#c1-诉答期限与关闭) · [C4](#c4-第三方与分担) · [C10](#c10-第三方通知后的程序) | 2025-01 Q1(c) |
| 网上视频或录音：能否加入诉状、须否披露、能否作为证据 | C6 → F1 → F7 → F8 | [C6](#c6-修改与过时效) · [F1](#f1-自动披露与遗失) · [F7](#f7-新证人与传闻) · [F8](#f8-专家与第二意见) | 2024-01 Q5(b) |
| 欠款大部分无争议：诉状部分承认＋余额简易判决＋中期付款 | D5 → D6 → D8 | [D5](#d5-承认事实直接入判) · [D6](#d6-简易判决入口) · [D8](#d8-中期付款) | — |
| 聆案官决定 → 向法官上诉 → 再向上诉庭（须许可） | M1 → M2 → M3 → M9 | [M1](#m1-聆案官上诉) · [M2](#m2-cfi-法官与区院上诉) · [M3](#m3-许可事实与裁量) · [M9](#m9-许可之后的上诉程序) | — |
| 制度＋补充资料：执行合伙经营的铺位及店内货物 | L4 → L2（题型 4 第 5 段） | [L4](#l4-押记与出售) · [L2](#l2-扣押动产) | 2024-01 Q4(e) |

### 联合模板（最高频组合，按调用顺序写，衔接句照抄）

**【送达 → 认收期限 → 缺席判决】**（往届 2022-08 Q1、2025-08 Q1 同型）

> 第一步写送达是否有效：翻 B2／B3／B4 对应送达方式，结论先行——「Service was [valid／not valid] because [对照]」。**送达无效则整条链断裂**：不要算日期，直接写缺席判决可被按权利撤销（翻 D3），全题转向。
> 送达有效才第二步：用 B8 期限句算认收期限——「The prescribed time for acknowledging service expired on [届满日]」，日期按 Master「算日方法」逐日推，写明起算日与所用规则。
> 第三步写入判：翻 D1「所需文件」逐项核对——查档无拟抗辩通知、送达誓章（邮寄须含 7 日知悉意见且未退件、O.13A 表格送达证明）、入判传票写对判决形态（定额 final／未定额 interlocutory damages to be assessed）。缺任何一份文件，写明补救而非强行入判。
> 衔接句：「Service being valid and the prescribed time having expired without acknowledgment, the plaintiff may enter judgment under O.13, provided that [文件条件] is satisfied.」

**【逾期接受付款 → 讼费命令】**（往届 2023-07 Q4(c)、2024-01 Q5(c) 同型）

> 先翻 I3 定接受是否需许可、许可后通常费用规则；再翻 I4「命令段框架」按触发结果选段；金额比较大或多份要约的，先用 I8 计算表填数。三段式衔接：接受效力（I3）→ 比较与触发（I8 表）→ 命令全段（I4）。

**【Mareva 申请或反对】**（往届 2023-01 Q4、2025-08 Q3 同型）

> 申请方：H6「所需证据」四项逐条核对誓章内容，缺项即写改进证据；H4 补全坦白披露要求；H8 写命令后的送达与银行处理。反对方：按同四项逐项攻击，漏报本身可撤销。


## A　接案、时效与诉前

依据卡：CO01 · CO14 · CO17

### A·0 主题规则总览（取自 A 卡，即 CO01）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **接案会见与取指示（LG2）**：面谈议程（故事→澄清→意见→下一步）、open→semi-closed→closed 漏斗提问、建议前须事实齐备、意见与决定分界、费用与讼费风险告知（Solicitors' Guide Principal 4.01）、SCIA 考核取向。
- **接案审查与授权**：利益冲突检索、Retainer、公司客户的董事会书面决议——授权谁委托律师、谁代表公司给指示。
- **诉前尽职调查**：PG-FLAP 五阶段、五层案情分析（area→cause of action→ingredients→material facts→evidence）、八项查册／取证手段（车辆登记、商业登记、公司注册处、裁判法院控罪书（MO s.35A(1)(h)）、私营查册代理、土地查册、破产清盘查册、CCTV／员工供词／损毁证据保存）。
- **程序三核验**：管辖（SCT ≤HK$75,000／DC ≤HK$3 million（净额）／CFI $3 million 以上＋DCO s.43(3) 移交）、时效（Cap. 347：合同与一般侵权 6 年、盖印契约 12 年、人身伤害 3 年）＋保护性令状（O.6 r.8 十二个月送达期）、当事人适格（独资／合伙 O.81／公司 O.5A r.2／直接受损主体／共同被告 O.15 r.4）。
- **LBA 起草与发出**：六段结构写法、双版本完整范本、合理期限 14–28 天（无法定答复期）、PD 18.1 仅限人身伤害、O.62 r.5(1)(e)/(2)(d) 诉前行为进入讼费裁量。
- **等待回应与分流决断**：对方沉默无程序后果；和解终结／保护性令状锁时效／正式向区域法院立案。
- **LBA ↔ 最终讼费归属**：LBA 的行文专业度直接影响数月甚至数年后法庭的讼费裁量——**裁量**依据是 *O.62 r.5(1)(e)、r.5(2)(d)*（考虑诉前行为，可判弥偿基准），**评定（taxation）基准**依据是 *O.62 r.28*（party and party／common fund／indemnity 三档，⚠️ 该三档条文文本在本库只见于**往届（2025-26）**讼费讲义）；ADR／和解条款在财产损失案中属**商业选择**而非 PD 18.1 的强制要求。
- **保护性令状 ↔ 送达时钟独立起算**：发出令状仅冻结时效，**并不立即启动被告 14 天确认送达（AOS）的倒计时**；只有当原告正式送达令状时，才启动 *Order 10 / Order 12* 的应诉时钟（案卷内区域法院 Acknowledgment of Service 随附说明即以 14 天为 AOS 期，惟令状并非由原告完全掌控送达时点）。
- **面谈 → 诉状（LG2 × LG4-05）**：客户故事中的细节不全部成为 material facts；诉状缺要件应回到面谈补问——五层分析 Level 4 的落点是 SoC（SG03 即这一转换的实际应用，见 0C.1），不从模板倒填事实。
- **LBA → 保全（LG13）**：发信可能提醒对方采取行动（转移资产），诉前通信与临时保障互相牵动——「担心转移资产」是讲义明文的不宜发信情形；保全本体在 CO13 临时救济卡。
- **事实调查 → 费用**：信息越零散，重复面谈和起草返工越多；用问题清单说明需要做的工作——Principal 4.01 要求解释工作量与所需时间，使费用与指示有清晰基础。
- **客户决定 → 后续陈述**：没有确定的事实和授权，不能在信件或法庭替客户作承诺——「choice is yours」的决定分界。

### A1 诉权与法院

> **本块回答**：谁该当原告或被告、该在哪个法院起诉。合同当事人以自己名义起诉，商号不是法律人；法院选择看申索总额是否超过区院上限，用答题框架组织答案。

**判断次序**
- 谁做原告或被告？
 - 合同由公司订立、损失由公司承受 → 公司以自己名义起诉（抄 A1-1、A1-2）
 - 董事没有个人担保 → 不告董事个人（抄 A1-4）
 - 起诉前取得签署的合同和商业登记资料（抄 A1-3）；整段答案见下方范文「公司以自己名义交易」
 - 对方只以商号经营 → 写成「公司全名 trading as 商号」（抄 A1-6）；整段答案见下方范文「对方只以商号经营」
- 在哪个法院起诉？先算申索总额：本金、损失加已累积的约定利息；整段答案见下方范文「算总额（本金、损失、已累积约定利息）」
 - 不超过区域法院的金额上限 → 在区域法院起诉（抄 A1-5）；整段答案见下方范文「一般债项在区院权限内」
 - 超过上限 → 在原讼法庭起诉，或放弃超出部分留在区域法院；整段答案见下方范文「超过区院上限」
 - 不超过 HK$75,000 的合约、准合约或侵权金钱申索 → 小额钱债审裁处，除非另求其他济助或属其不受理的事项（抄 A1-7）
 - 已在错误的法院起诉 → 区院移交或剔除、原讼法庭须移交、双方同意可移交区院（抄 A1-8）；整表见本卡 1A

**情形区分**：公司以自己名义交易；一般债项在区院权限内；超过区院上限。下面范文按这些情形分段。

<!-- BEGIN:compiled A1 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 1. 法院职能管辖权矩阵（CO01；答题块原文，深查看该节）

**答题框架**（「在哪个法院起诉／怎样命名当事人」题整段写）

【法院选择：先算申索总额】

> The choice of court turns on the total amount claimed: principal of HK$[本金] plus damages plus accrued contractual interest up to the issue of the writ — contracted interest counts towards the jurisdictional limit. If the total does not exceed the District Court limit, sue there; if it exceeds the limit, sue in the Court of First Instance, or abandon the excess to stay in the District Court.

【当事人命名】

> The contract was made by [公司全名] and the loss was suffered by it, so the company sues in its own name; the director is not joined absent a personal guarantee. Before suing, obtain the signed contract and business registration records. A defendant trading under a business name is sued as "[公司／个人全名] trading as [商号]".

**题面信号**：商号、集团、董事、合伙人混在一起，客户想以自己名字追款。

**给分句**
- A1-1　[Company] should sue [contracting party] in its own name.
- A1-2　The signature was given on behalf of the company and the loss was its own.
- A1-3　I would obtain the signed agreement and business registration particulars before issue.
- A1-4　No personal undertaking by [director] appears.
- A1-5　For an ordinary contract or tort claim of HK$[amount] within the District Court’s monetary jurisdiction, I would sue there under s.32 of the District Court Ordinance and plead the jurisdictional basis under PD 27 para.4.
- A1-6　Where a company carries on business under a business name, the plaintiff (or defendant) should be named as [company’s full name] trading as [business name], e.g. “Small Island Ltd trading as Small Island Souvenirs”; a business name is not a legal person.
- A1-7　A monetary claim founded in contract, quasi-contract or tort not exceeding HK$75,000 must be brought in the Small Claims Tribunal, unless it also seeks other relief such as a declaration or injunction; the Tribunal does not hear defamation, claims by licensed money lenders for money lent, matters within the Labour Tribunal’s jurisdiction or matrimonial maintenance agreements (Small Claims Tribunal Ordinance s.5(2)–(3), Schedule).
- A1-8　A District Court action outside its jurisdiction must be transferred to the Court of First Instance, or may be struck out on the defendant’s application if the plaintiff knew or ought to have known that the court lacked jurisdiction (DCO s.41(1)–(2)); the Court of First Instance must transfer a claim likely to fall within the District Court’s jurisdiction unless its importance or complexity requires otherwise (s.43(3); Chow Koon Tung v Sze Kwok Yiu Larry), and with the parties’ consent may transfer a claim above the limit to the District Court (s.44).

**常见错误**
- 单一董事没有当然个人责任。
- 先找个人保证、独立侵权或实际订约，再列他为被告。
- 低额案贸然上高院会招致移送和讼费风险。

**范文**

**【公司以自己名义交易】**

[真正签约方全名] should sue [应诉实体全名]. The contract identifies those parties. [姓名] signed for the company and gave no personal guarantee. I would not sue [姓名] personally on that signature alone.

**【一般债项在区院权限内】**

The contractual claim totals HK$[本金连可主张的约定利息]. It falls within the District Court’s monetary jurisdiction under s.32 DCO. I would plead that basis under PD 27 para.4.

**【超过区院上限】**

At HK$[本金连可主张的约定利息] the claim exceeds the District Court limit. I would issue in the Court of First Instance unless [真正签约方全名] instructs us to abandon the excess.

**【算总额（本金、损失、已累积约定利息）】**

The claim comprises the contract sum of HK$[本金连可主张的约定利息], damages of HK$[ ] and contractual interest already accrued of HK$[ ], totalling HK$[ ]. Contractual interest is part of the claim itself and counts towards the limit. Discretionary interest under s.48 HCO or s.49 DCO does not. If the total exceeds HK$3,000,000, issue in the Court of First Instance or abandon the excess to stay in the District Court.

**【对方只以商号经营】**

The defendant should be named as [应诉实体全名] trading as [the business name]. A business name is not a legal person. The business registration and company search identify [应诉实体全名] as the proprietor.





> **事实改变时**　If the apparent defendant only signed for a disclosed principal, I would correct the proposed title before issue. A business name alone does not identify who owes this debt.

**连带考点**：A2 · A5 · B9 · D1 · D4 · D6 · F10 · G1 · I2 · I8 · L5 · M6 · M8
<!-- END:compiled A1 -->

### A2 时效与保护性令状

> **本块回答**：申索有没有过时效、时效将尽时怎么办。简单合同六年从违约日起算；书面确认或部分付款可重新起算；来不及的先发保护性令状再补细节。

**判断次序**
- 简单合同的 6 年时效从哪天起算？从违约日起算，不是从发现损失之日（抄 A2-2）
- 时效是否已快届满？
 - 有符合 s.23 的书面确认或部分付款 → 时效重新起算，机制先写重新起算规则本身（抄 A2-6），再落到本案确认（抄 A2-3）；整段答案见下方范文「有符合条件的债项确认」
 - 只有来往信件 → 不能停止时效（抄 A2-4）；整段答案见下方范文「简单合同，无新确认」
 - 快到期又没有有效确认 → 马上发出保护性令状（抄 A2-1）；发出后可继续谈判，另行安排送达（抄 A2-5）；整段答案见下方范文「临界且未能确认」

**情形区分**：简单合同，无新确认；有符合条件的债项确认；临界且未能确认。下面范文按这些情形分段。

<!-- BEGIN:compiled A2 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 2. 法定时效与保全机制矩阵（CO01；答题块原文，深查看该节）

**题面信号**：客户仍在谈判，违约、发现损失、收到发票不是同一天。

**给分句**
- A2-1　Issue a protective writ against [correct defendant] by [date].
- A2-2　Under s.4 of the Limitation Ordinance, the six years for this simple contract claim run from [breach], even though the claimant learned of the loss on [later date].
- A2-3　Check whether [signed acknowledgment or part payment] relates to a qualifying debt under s.23.
- A2-4　Correspondence alone does not stop time.
- A2-5　Continue negotiations after issue and diary service separately.
- A2-6　Under s.23 of the Limitation Ordinance, if the intended defendant acknowledges the debt, for example by making part payment, time starts to accrue afresh as from the date of acknowledgement.

**常见错误**
- 不要把催款信当作中止时效。
- 若期限将届，先发 protective writ，记录独立的送达期限。
- 抗辩方应明示时效及起算事实。

**范文**

**【简单合同，无新确认】**

Issue by [起算日加六年]. Performance was due on [履行最后日]. The breach on [违约起算日] started the six years under s.4 of the Limitation Ordinance. Negotiations did not stop time.

**【有符合条件的债项确认】**

The signed acknowledgment on [确认尚欠债项日期] identified the outstanding debt. For that debt I would treat time as running afresh under s.23 and diary [确认后六年].

**【临界且未能确认】**

Issue a protective writ now. I would not risk the claim on whether the correspondence amounts to a qualifying acknowledgment.




> **事实改变时**　If limitation expires during the proposed reply period, I would obtain authority to issue now rather than rely on the debtor’s promise to respond.

**连带考点**：A1 · A3 · B1 · I2 · M1
<!-- END:compiled A2 -->

### A3 潜在损害与迟知

> **本块回答**：损害迟才发现时疏忽诉因是否仍有效。取「损害发生加六年」与「得知关键事实加三年」中较迟者；早期警告会提前得知日，等法律意见不会推迟。

**判断次序**
- 合同诉因已过时效？疏忽诉因可能仍未过（抄 A3-1）
- 疏忽诉因比较两个日期，取较后者：损害发生日加 6 年；得知相关事实及有权起诉之日加 3 年（抄 A3-2）
 - 较早时已有警告，把损害与被告联系起来 → 得知日从警告时起算（抄 A3-4）；等待正式法律意见不会推迟得知日（抄 A3-5）；整段答案见下方范文「已有早期警告」
 - 没有早期警告 → 迟知规则对客户有利；整段答案见下方范文「迟知有帮助」
- 最后检查 15 年的长停期，从疏忽的作为或不作为起算（抄 A3-3）；已过的就不能起诉；整段答案见下方范文「长停期已过」

**情形区分**：迟知有帮助；已有早期警告；长停期已过。下面范文按这些情形分段。

<!-- BEGIN:compiled A3 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 2. 法定时效与保全机制矩阵（CO01；答题块原文，深查看该节）

**题面信号**：设计、审计或楼宇缺陷数年后才显现，合同已过期。

**给分句**
- A3-1　The negligence claim may survive the contract claim.
- A3-2　Under ss.31–32 of the Limitation Ordinance compare [damage date plus six years] with [the earliest date of the requisite knowledge and right to sue plus three years].
- A3-3　Use the later date subject to the 15-year longstop from [relevant act or omission].
- A3-4　The warning on [date] matters because it linked substantial damage to [defendant].
- A3-5　Waiting for a definitive legal opinion does not postpone that knowledge.

**常见错误**
- 区分知道损害重要、可归因及责任人身份与取得完整专家意见。
- 被告可用早年警告证明合理查询早应发现。

**范文**

**【迟知有帮助】**

The ordinary six years from [首次实际损害日期] expire on [损害加六年]. The earliest sufficient knowledge was on [最早足以识别损害及归因的报告日期], giving [具备知识及诉权后加三年] under s.31. Applying the later date subject to the s.32 longstop on [过失行为加十五年], the claim must be brought by [比较后适用的届满日].

**【已有早期警告】**

The report of [最早足以识别损害及归因的报告日期] already identified substantial damage and its likely cause. Waiting for a final opinion did not postpone time.

**【长停期已过】**

The alleged negligent act is outside the fifteen-year limit which expired on [过失行为加十五年]. Later discovery does not rescue this claim.




> **事实改变时**　If the claimant could reasonably have identified the cause of the damage from [earlier report], time may already have run despite the later expert confirmation.

**连带考点**：A2 · M1
<!-- END:compiled A3 -->

### A4 人伤、死亡与未成年

> **本块回答**：人身伤害、死亡或未成年当事人案件的时效与起诉资格。人伤三年且有宽限；死者由遗产承办人起诉；起算时未成年或无能力的时效暂停。

**判断次序**
- 先查谁有资格起诉（抄 A4-1）
- 属于哪一类申索？
 - 人身伤害 → 从诉因产生或伤者较后得知之日起 3 年（抄 A4-2）；整段答案见下方范文「人伤」
 - 有人死亡 → 看死者死亡时的情况和每名受养人何时得知（抄 A4-3）；整段答案见下方范文「死亡」
 - 诉因产生时申索人未成年或精神上无行为能力 → 成年或恢复能力前时效不起算（抄 A4-7、A4-4）；未成年人由 next friend 起诉，和解须法院批准（抄 A4-6）；整段答案见下方范文「起算时未成年或无能力」
- 已过时效、要请法院酌情准许 → 解释迟延，说明记录和证人仍在（抄 A4-5）

**情形区分**：人伤；死亡；起算时未成年或无能力。下面范文按这些情形分段。

<!-- BEGIN:compiled A4 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 2. 法定时效与保全机制矩阵（CO01；答题块原文，深查看该节）

**题面信号**：受伤后才知病因，伤者年幼或已死亡，家属代办；伤者在诉因发生时未成年或为精神上无行为能力人，且该状态持续至今。

**给分句**
- A4-1　Check standing before issuing.
- A4-2　For personal injury, s.27 ordinarily allows three years from accrual or the injured person’s later date of knowledge.
- A4-3　For a fatal accident check the deceased’s position at death and each dependant’s knowledge under s.28.
- A4-4　If [claimant] was under disability at accrual, apply s.22 before seeking discretionary relief under s.30.
- A4-5　Explain the delay and show which records and witnesses remain available.
- A4-6　A minor sues by a next friend and any compromise requires approval under O.80 r.10.
- A4-7　Time does not start to run against a minor until majority, or against a mentally incapacitated person until that person is no longer mentally incapacitated, if ever (Limitation Ordinance s.22).

**常见错误**
- 诉因发生时已有 disability 才走相应延后规则。
- 逾期说明证据保存及双方损害，申请 s.30。
- 未成年人由 next friend 起诉，和解须法院批准。

**范文**

**【人伤】**

Under s.27 the relevant dates are [受伤日期] and [最早应知日]. The later starts the three years, giving [较迟者加三年].

**【死亡】**

Check whether the deceased could still sue at death. For the dependency claim under s.28, compare death on [死亡日] with this dependant’s knowledge on [受养人最早应知日] and use the later date.

**【起算时未成年或无能力】**

Apply s.22 first. The disability existed at accrual and ceased on [障碍消失日]. If the claim is still late, explain the delay and show what evidence remains available before seeking s.30 relief.




> **事实改变时**　For a dependent’s claim I would separately establish whether the deceased could still have sued immediately before death and when this dependant acquired the requisite knowledge.

**连带考点**：A5 · A6 · A7 · B3 · M1
<!-- END:compiled A4 -->

### A5 诉前信与调解

> **本块回答**：起诉前要不要发诉前信、写什么、要不要先调解。一般追款应发信写明错误与损失计算并附调解建议；时效迫近或对方可能转移资产的例外。

**判断次序**
- 应不应该发诉前信？
 - 一般追款 → 应该发：写明错误、损失金额和计算方法（抄 A5-1），限期回复并建议调解（抄 A5-2），和解建议另函发出（抄 A5-3）；整段答案见下方范文「普通追款」
 - 人身伤害 → 依 PD 18.1 预留诉前期间，除非时效迫近（抄 A5-4）；整段答案见下方范文「人伤」
 - 发信会让对方转移有文件证明的资产，或时效迫近 → 可以先申请紧急保全，并向法院说明为何没有先发信（抄 A5-5）；整段答案见下方范文「时效或预警危险」
- 不发信的后果：法院在讼费上可考虑诉前行为（抄 A5-7），行为不合理的可判弥偿讼费（抄 A5-8）
- 其他：任何人都可以发、没有固定格式（抄 A5-6）；回复期限一般 14 至 28 日（抄 A5-10）；对方不回复本身没有法律后果（抄 A5-9）

**情形区分**：普通追款；人伤；时效或预警危险。下面范文按这些情形分段。

<!-- BEGIN:compiled A5 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 0E.2 LBA 如何选择、写清及设期限（CO01；答题块原文，深查看该节）

**题面信号**：客户要求即日发信威胁、拒绝调解或担心走漏风声。

**给分句**
- A5-1　Send an open letter identifying [wrong], the loss of HK$[sum] and how it was calculated.
- A5-2　Require [remedy] by [date], invite a reasoned reply and propose mediation.
- A5-3　Send any genuine settlement proposal separately.
- A5-4　Under PD 18.1 allow the personal injury pre-action period unless limitation requires protective issue.
- A5-5　If notice would enable the transfer identified in [document], first seek urgent preservation and explain the departure to the court.
- A5-6　Anyone may send a letter before action, and there is no standard form or prescribed content for it.
- A5-7　A party’s conduct before the proceedings may be taken into account in the court’s costs discretion (O.62 rr.5(1)(e), 5(2)(d)).
- A5-8　If the court considers that a party acted unreasonably before action, it may order that party to pay the other party’s costs on an indemnity basis (O.62 rr.5(1)(e), 5(2)(d)).
- A5-9　Failure to respond to a letter before action has no specific legal consequence.
- A5-10　A reasonable time limit for a response to a letter before action is ordinarily 14 to 28 days.

**期限句**
- A5-T1　Master 期限表「人伤 LBA」行（期限表；算日按 Master「算日方法」八步）：PD 18.1 ¶¶15–21：通常开案前至少 4 个月先发；1 个月实质答复 若按期 substantive reply，则再用 3 个月交换资料；若无则核何时可起诉；将近时效先发 writ

**常见错误**
- 即将届满先保时效。
- 若通知会导致移资，先评估不通知申请。
- 和解条件另发 WP 函，保留可用于证明诉前行为的公开信。

**范文**

**【普通追款】**

Send an open letter demanding HK$[欠款或损失额] by [要求清偿日], identifying the obligation, breach and calculation. Invite a reasoned response and mediation. Keep any protected compromise separate.

**【人伤】**

Under PD 18.1 allow one month to [发信后一个月日期] for a constructive response and, if received, the next three months for exchange and negotiations. A bare acknowledgment is insufficient.

**【时效或预警危险】**

Limitation expires on [时效届满日]. Issue protectively before then. If advance warning would enable the threatened transfer, consider urgent preservation before writing.




> **事实改变时**　If the insurer supplies only an acknowledgment within the first month, identify what remains unanswered before applying the further three-month negotiation timetable.

**连带考点**：A1 · A4 · A6 · B8 · D1 · D4 · D6 · H6 · H7 · M1 · Master「算日方法」
<!-- END:compiled A5 -->

### A6 费用与诉讼资格

> **本块回答**：特殊当事人的起诉资格与费用安排。未成年人由 next friend 起诉、法援看未成年人本人经济状况；同时告公司与个人的按角色分别陈述。

**判断次序**
- 申索人是未成年人吗？
 - 是 → 由成年人作为 next friend 起诉（抄 A6-1）；法援看未成年人本人的经济状况（抄 A6-2）；和解须法院批准（抄 A6-6）；整段答案见下方范文「未成年人」
- 涉及公司和个人吗？
 - 公司不能申请一般法援（抄 A6-4）；个人可以自己申请（抄 A6-5）；整段答案见下方范文「公司及个人共同被告」
- 法援怎样审查：范围、经济状况、案情三项分开看（抄 A6-3）；个人被持牌放债人追债而作抗辩的，不在排除之列（抄 A6-7）
 - 律师须主动查明并建议申请（抄 A6-8）；经济审查门槛与案情审查标准（抄 A6-9）；小额钱债审裁处、劳资审裁处程序及诽谤不在范围内（抄 A6-11）；整套规则见本卡 3A
- 对方受法援 → 即使胜诉，讼费也可能追不回（抄 A6-10）

**情形区分**：未成年人；公司及个人共同被告。下面范文按这些情形分段。

<!-- BEGIN:compiled A6 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 3. 客户财务预期管理（CO01；答题块原文，深查看该节）

**题面信号**：受伤者未成年、出钱者是父母、共同被告有个人和公司。

**给分句**
- A6-1　The claimant is [child], suing by [adult] as next friend.
- A6-2　Check the minor’s own eligibility for legal aid rather than treating the representative’s means as the child’s.
- A6-3　Assess scope, means and merits separately.
- A6-4　[Company] is not a natural person eligible for ordinary legal aid under s.2 of the Legal Aid Ordinance.
- A6-5　[Individual] may apply personally.
- A6-6　Obtain approval under O.80 r.10 for a settlement in the proceedings.
- A6-7　Defending a claim by a licensed moneylender for recovery of a loan is not excluded under Schedule 2 of the Legal Aid Ordinance (Cap. 91), so an individual defendant may apply under the ordinary scheme if he satisfies the means test.
- A6-8　A solicitor must take the initiative to consider whether the client may be eligible for legal aid and, if so, inform the client of its availability and procedure and recommend an application (Solicitors’ Guide to Professional Conduct §4.01(9)).
- A6-9　Legal aid requires both a means test and a merits test: financial resources not exceeding HK$461,370 for the ordinary scheme, or above that figure but not exceeding HK$2,306,830 for the supplementary scheme (Legal Aid Ordinance ss.5, 5A; check the current figures), and reasonable grounds for taking or defending the proceedings, meaning a reasonable as opposed to a fanciful chance of success (s.10(3); Nguyen Trong Son v Director of Legal Aid).
- A6-10　Where costs are ordered against a legally aided defendant in favour of an unaided plaintiff, neither the aided person nor the Director is liable, save to the extent that the aided person’s contribution exceeds the costs incurred by the Director on his behalf (Legal Aid Ordinance s.16C(1)(b)(ii)); where an aided plaintiff loses to an unaided defendant, the Director pays those costs (s.16C(1)(b)(i)).
- A6-11　Legal aid is not available for proceedings in the Small Claims Tribunal or the Labour Tribunal, or for defamation except in defending a counterclaim for defamation (Legal Aid Ordinance Sch 2 Pt 2).

**常见错误**
- 未成年人自己申请，纯属代表的成年人不因此成为原告。
- 和解先取得批准。
- 问费用时另交代自付开支和败诉费用，不展开无关诉前事项。

**需索资料**（「费用担忧、法援／还需什么资料」题逐项写，每项给两种结果）

- [客户（未成年案件中是未成年人本人）的经济状况]：符合经济资格 → 可申请法援；代表人经济状况不作准（抄 A6-2）。
- [案情胜算的证据]：法援的范围、经济资格、案情三项独立评估（抄 A6-3）；胜算弱 → 法援难批。
- [当事人是自然人还是公司]：公司无普通法援资格（抄 A6-4）；个人可以自己名义申请（抄 A6-5）。
- [讼费估算与胜诉后不能回收的差额]：即使案情良好，客户须先知自付部分，再决定是否诉讼。
- [有无 ATE 保险或第三方资助安排]：有 → 法援之外的风险转移路径；无 → 法援为主要选项。

**范文**

**【未成年人】**

[未成年人姓名] sues by [代表人姓名] as next friend. Assess [未成年人姓名] as the legal aid applicant. [代表人姓名] does not become the substantive claimant merely by acting in that capacity.

**【公司及个人共同被告】**

[公司名] is not a natural person and cannot obtain ordinary legal aid. [个人被告姓名] should apply separately, addressing scope, means and merits. A corporate co-defendant does not determine the individual application.




> **事实改变时**　Even with a good claim, the client needs a separate estimate of unrecovered solicitor’s charges and the opponent’s costs at risk.

**连带考点**：A4 · A5 · F3 · F6 · F10 · L4
<!-- END:compiled A6 -->

### A7 未成年人和解

> **本块回答**：涉及未成年人的和解怎样才有效。父母签署的和解不约束未成年人；已起诉的依 O.80 r.10 申请批准，诉前达成的依 r.11 以原诉传票申请。

**判断次序**
- 父母签的和解协议对未成年人有约束力吗？没有（抄 A7-1）
- 已经起诉 → 依 O.80 r.10 申请法院批准（抄 A7-2）；整段答案见下方范文「已起诉」
- 还没起诉就达成和解 → 依 r.11 以原诉传票申请批准，并依 r.12 申请款项处理的指示（抄 A7-3）；整段答案见下方范文「诉前达成」
- 讼费条款：写明按 common fund 基础评定（抄 A7-R1）；只写 taxed if not agreed 不够（抄 A7-R2）；整段答案见下方范文「只写 taxed if not agreed」

**情形区分**：已起诉；诉前达成；只写 taxed if not agreed。下面范文按这些情形分段。

<!-- BEGIN:compiled A7 (来源：[CO01] Taking Instructions, Pre-Action Conduct & Drafting LBA.md 答题块，勿在此处修改) -->
**制度卡**：A 卡 · 3. 当事人适格与代理权矩阵（CO01；答题块原文，深查看该节）

**题面信号**：未成年人或无行为能力人的申索达成和解，监护人已签署文件。

**给分句**
- A7-1　Do not treat the parent’s signature as binding the child.
- A7-2　Obtain the court’s approval under O.80 r.10.
- A7-3　For a pre-action settlement proceed under r.11 by originating summons and seek directions for the money under r.12.

**后果句**
- A7-R1　Specify costs on the common fund basis, to be taxed if not agreed.
- A7-R2　The bare words “taxed if not agreed” leave the basis unresolved and did not protect the minor in this example.

**常见错误**
- 往届 Janet 讲评不接受只约定“不一致才评税”，因未写基准。
- 要求 common fund basis。
- 批准和怎样保管赔款是两项独立请求。

**范文**

**【已起诉】**

The agreement to pay HK$[拟付金额] cannot bind [未成年人姓名] without approval under O.80 r.10. Seek approval and directions for the money under r.12.

**【诉前达成】**

Issue a Form 10 originating summons under O.80 r.11 for approval of the proposed settlement for [未成年人姓名] and directions for its implementation.

**【只写 taxed if not agreed】**

The words “[拟定费用基准原文]” do not specify the protective basis. In this minor’s settlement I would seek taxation on the common fund basis if costs cannot be agreed.




> **事实改变时**　If money has already been paid into court, acceptance on behalf of the child still requires approval. Ask how the money will be held for the child.

**连带考点**：A4 · B3 · B8 · F11 · G4 · I2 · L6 · Master「算日方法」
<!-- END:compiled A7 -->

## B　令状、送达与管辖

依据卡：CO03 Service and AOS

**本主题的规则次序**：令状有效期 → 按被告身份选送达方式 → 推定送达日与反证 → 常规方式不行时的替代送达 → 被告在境外时的境外送达 → 被告认收与管辖权异议 → 期限计算 → 送达不当的后果。答题时先确定被告是谁、在哪里，再选方式、算日期。

**常见题型**：期限与日期计算（题型 2）、送达是否有效（题型 4）、怎样送达或怎样挑战管辖（题型 3）。

### B1 令状有效期与续期

> **本块回答**：令状十二个月有效期届满前后能否续期、怎么申请。期内以传票申请并附每次尝试送达的证据；已过期的按情形分别处理。

**判断次序**
- 为什么用令状起诉？事实有争议、需要审讯认定（抄 B1-1）
- 令状快要或已经过了 12 个月的有效期吗？（有效期从签发起算 12 个月，抄 B1-2）
 - 还在有效期内 → 期满前以传票申请续期，附上每次尝试送达的证据、失败原因和可行的送达方法（抄 B1-R1）
 - 续期要先说明未能送达的充分理由，再说明续期不会造成不公，包括对方是否已取得时效抗辩（抄 B1-3）；只是在谈判不构成理由（抄 B1-4）
 - 时间还够的 → 比较重新签发令状的成本（抄 B1-R3）
 - 已经过期 → 还要解释为什么没有及时申请（抄 B1-R2）

<!-- BEGIN:compiled B1 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 两个课堂日数计算例与SG06（CO03；答题块原文，深查看该节）

**题面信号**：令状将满一年，原告一直没找到被告。

**给分句**
- B1-1　Use a writ because [disputed conduct] requires findings on contested facts.
- B1-2　It is initially valid for service for 12 months beginning with issue under O.6 r.8.
- B1-3　Under Chow Ching Man first show good reason for non-service, then justify renewal in light of current prejudice, including any accrued limitation defence.
- B1-4　Negotiations alone are insufficient.

**后果句**
- B1-R1　Apply before expiry by summons with evidence of every attempt, the cause of failure and a workable method of service.
- B1-R2　If already late, explain the failure to apply in time as well.
- B1-R3　If time remains, compare the cost of fresh issue.

**期限句**
- B1-T1　Master 期限表「Writ 有效期」行（期限表；算日按 Master「算日方法」八步）：O.6 r.8(1)：12 个月 月份时钟，先记签发日与期满，倒排有效送达；不从客户指示算
- B1-T2　Master 期限表「Writ 延展」行（期限表；算日按 Master「算日方法」八步）：O.6 r.8(2)：通常在期满前申请；每次最多 12 个月 从原有效期核申请；如逾期须法院容许，披露尝试及限制时效影响

**范文**

> The writ issued on [签发日] remains valid for service through [有效期最后日]. Serve at [新查到的地址] now.

> Apply before [有效期最后日] under O.6 r.8. Exhibit the attempts between [首次尝试日] and [最近尝试日] and the new address [新地址].



**连带考点**：A2 · B2 · B5 · B8 · Master「算日方法」
<!-- END:compiled B1 -->

### B2 对个人送达的方式

> **本块回答**：怎样向个人被告送达才有效。首选亲自送达；不行的挂号邮寄或投信箱至通常或最后为人所知地址；每种方式都要留好证据。

**判断次序**
- 能亲自送达吗？
 - 能 → 亲自送达（抄 B2-1）；告诉对方是法院文件并留在他面前即可，不必让他接住（抄 B2-9、B2-11）
 - 不能 → 用挂号信或投入信箱，寄往通常或最后为人所知的地址（抄 B2-2）
 - 地址不限于住所，能以书面联系到他的地方都可以（抄 B2-6）
 - 原告知道他已不住在那里 → 不能这样送达，因为宣誓人无法说相信令状会送到他手上（抄 B2-10）
 - 送达日：寄出或投入后第 7 日，除非有相反证据（抄 B2-3）；有收件证据的写实际日期（抄 B2-4）；推定日的细节看 B4
- 合同约定了送达方法 → 按约定送达也有效（抄 B2-7）
- 什么时候必须亲自送达？只有规则明文要求或法院命令时（抄 B2-8）；单方原诉传票、收回土地的简易程序另有规则（抄 B2-12）
- 申请缺席判决前：附上送达记录，说明令状为何应已在 7 日内送到被告手上（抄 B2-5）

<!-- BEGIN:compiled B2 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 两个课堂讲法须替换为条文原文的点（CO03；答题块原文，深查看该节）

**题面信号**：被告是自然人；住处无人、本人拒收、有律师代表。

**给分句**
*答题主线*
- B2-1　Serve [D] personally if practicable.
- B2-2　Alternatively, use registered post or insert the writ through the letter box at the usual or last known address under O.10 r.1.
- B2-3　The presumptive date is the seventh day after posting or insertion unless the contrary is shown.
- B2-4　Here [delivery evidence] establishes [date].
- B2-5　Before seeking default judgment, exhibit the records and explain why the writ should have come to D’s knowledge within seven days.
*规则与依据*
- B2-6　An address is not confined to a residence and may be any location where written contact with the person can be established.
- B2-7　A contractually agreed method of serving originating process is valid even if it does not comply with O.10 r.1 (O.10 r.3).
- B2-8　Personal service is required only where the rules expressly require it or the court orders it (O.65 r.1(1)).
- B2-9　Personal service may be effected by informing the person of the nature of the document and leaving it in the person’s presence; actual corporeal possession is unnecessary (Cheung Ping v Cheung Wai Kit).
*条件与测试*
- B2-10　If the plaintiff knows that the defendant is no longer at the address, the deponent cannot state the required belief that the writ will have come to the defendant’s knowledge.
- B2-11　It is sufficient to describe the documents as court documents, but not sufficient merely to hand them over without saying what they are (Cheung Ping v Cheung Wai Kit).
*例外*
- B2-12　The general originating-process service rules do not apply to ex parte originating summonses or summary proceedings for possession of land.

**期限句**
- B2-T1　the date of service shall, unless the contrary is shown, be deemed to be the seventh day (ignoring Order 3, rule 2(5) ) after the date on which the copy was sent to, or as the case may be, inserted through the letter box for, the address in question; 　Master 期限表「O.10 邮寄／信箱」行（期限表；算日按 Master「算日方法」八步）

**范文**

> [被告] was served personally on [送达日]. The server should identify [被告] and describe delivery of the sealed writ and accompanying forms.

> Affixing a copy to the front door does not establish insertion through the letter box. Without a valid order authorising that method I would not rely on it for default judgment.



**连带考点**：B1 · B4 · B5 · B6 · B8 · D1 · D3 · Master「算日方法」
<!-- END:compiled B2 -->

### B3 对公司、合伙、海外公司与无行为能力人送达

> **本块回答**：被告是公司、合伙、海外公司或无行为能力人时向谁、用什么方式送达。本地公司留注册办事处，合伙送主要营业地，其余各有专门规则。

**判断次序**
- 被告是哪一类？
 - 本地有限公司
 - 把令状留在注册办事处 → 依《公司条例》s.827 送达有效（抄 B3-1）；附上查册结果和送达人的说明（抄 B3-2）
 - 寄去注册办事处 → 按 PD 19.2 的推定送达日，并查有无相反证据（抄 B3-3）
 - O.10 r.1(2) 与 s.827 是两种并行的方法（抄 B3-6）；也可以把文件交给公司的主席、秘书等高级人员（抄 B3-8）
 - 交给住在家中的股东、只留在地下大堂、只发电邮 → 不算对公司的送达（抄 B3-4、B3-10）；依赖代理人的，先核实其权限（抄 B3-5）
 - 以商号名义被告的合伙 → 必须用 O.81 r.3 所列方法，否则送达不规则，但法院可以补救（抄 B3-7）
 - 海外公司 → 送交其在港获授权代表的最后为人所知地址（抄 B3-9）

<!-- BEGIN:compiled B3 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 0E. 特殊主体与 substituted service（CO03；答题块原文，深查看该节）

**题面信号**：被告是有限公司、合伙商号、海外注册公司、未成年人；令状交给了保安、店员或走廊上的人。

**给分句**
- B3-1　The company was served when the writ was left at its registered office on [date] under s.827 of the Companies Ordinance.
- B3-2　Produce the search confirming that address and the server’s account.
- B3-3　If posted instead, apply the relevant corporate service presumption in PD 19.2 and check contrary evidence.
- B3-4　Delivery to a shareholder at home does not by itself establish service on the company.
- B3-5　Verify any agent’s authority before relying on it.
- B3-6　For a company, service under O.10 r.1(2) (as applied by O.65 r.3(2) to the registered or principal office) and service under s.827 of the Companies Ordinance are alternative methods (Wynn Resorts v Gold Winning Printing).
- B3-7　Service on a firm sued in its name must use one of the methods in O.81 r.3; otherwise it is irregular, although the court may cure the irregularity under O.2 r.1 (3D-Gold v PwC).
- B3-8　Personal service on a body corporate may be effected by leaving a copy with its chairman, president, clerk, secretary, treasurer or similar officer where no written law otherwise provides (O.65 r.3(1)).
- B3-9　An overseas company may be served by addressing the document to its authorized representative and leaving it at or posting it to the representative’s last known Hong Kong address (CO s.803(1)).
- B3-10　Leaving a writ at the ground-floor reception is not service under s.827 where the process server could have requested access to the registered office floor; email is also not s.827 service (China Medical Technologies Inc v Bank of China (Hong Kong) Ltd).

**期限句**
- B3-T1　the date of service shall, unless the contrary is shown, be deemed to be the seventh day (ignoring Order 3, rule 2(5) ) after the date on which the copy was sent to, or as the case may be, inserted through the letter box for, the address in question; 　Master 期限表「O.10 邮寄／信箱」行（期限表；算日按 Master「算日方法」八步）
- B3-T2　Master 期限表「公司 s.827」行（期限表；算日按 Master「算日方法」八步）：Cap.622 s.827／PD 19.2；挂号第 4、平邮第 2 工作日的推定 合规留置通常按当日；邮寄按具体路径；别套 O.10 的 7 日

**范文**

> Leaving the writ for [被告公司] at its registered office, [注册办事处地址], on [日期] effected service under s.827 of Cap.622.



**连带考点**：A4 · A7 · B8 · B9 · Master「算日方法」
<!-- END:compiled B3 -->

### B4 推定送达日与反证

> **本块回答**：邮寄或投信箱送达的，法律推定哪一天送达、被告能否推翻。推定为寄出后第七日；被告能证明首次知悉时间的，按是否身在香港分别处理。

**判断次序**
- 被告已经认收了吗？
 - 是 → 以认收日为送达日（抄 B4-1）；原告能证明更早送达的，用更早的日期（抄 B4-4）
 - 否 → 先算推定送达日：寄出或投入后第 7 日，周末照算（抄 B4-2）
 - 被告其实更早收到 → 用实际收到的日期（抄 B4-5）
 - 推定日那天被告不在香港 → 推定日不能算送达（抄 B4-6）
 - 他后来在香港时看到了令状 → 以看到那天为送达日（抄 B4-3）
 - 他一直没有在香港看到 → 这次邮寄送达无效，要重新送达
- 算出送达日以后：认收期限看 B7，日期怎么数看 B8

<!-- BEGIN:compiled B4 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 两个课堂日数计算例与SG06（CO03；答题块原文，深查看该节）

**题面信号**：题目问送达日；挂号信寄出日与实际收件日不同；邮件被退回；被告寄发时不在香港。

**给分句**
- B4-1　If a writ was not duly served but the defendant acknowledges service, it is deemed served on the acknowledgment date unless the contrary is shown (O.10 r.1(5)).
- B4-2　Where a writ is sent by registered post or inserted through the letter box, the date of service is, unless the contrary is shown, deemed to be the seventh day after posting or insertion, ignoring O.3 r.2(5) (O.10 r.1(3)).
- B4-3　The time of service is the deemed seventh day unless the contrary is shown; proof that the defendant acquired knowledge of the writ on another date while within the jurisdiction displaces the deemed date, so absence at the moment of posting does not by itself defeat service (Barclays Bank of Swaziland v Hahn; Wing Lung Bank v Ho Man Iam).
- B4-4　The plaintiff may show that the writ was actually served earlier than the date of acknowledgment.
- B4-5　Evidence that the defendant received the writ before the deemed seventh day replaces the deemed date with the actual date.
- B4-6　Service by posting or letterbox insertion is valid only if the defendant is within the jurisdiction at the time of service (Barclays Bank of Swaziland v Hahn).

**期限句**
- B4-T1　the date of service shall, unless the contrary is shown, be deemed to be the seventh day (ignoring Order 3, rule 2(5) ) after the date on which the copy was sent to, or as the case may be, inserted through the letter box for, the address in question; 　Master 期限表「O.10 邮寄／信箱」行（期限表；算日按 Master「算日方法」八步）
- B4-T2　Master 期限表「公司 s.827」行（期限表；算日按 Master「算日方法」八步）：Cap.622 s.827／PD 19.2；挂号第 4、平邮第 2 工作日的推定 合规留置通常按当日；邮寄按具体路径；别套 O.10 的 7 日

**需索资料**（「送达是否有效／还需什么资料」题逐项写，每项给两种结果）

- [被告首次知悉令状的时间与地点]：在香港且能证明日期 → 以实际知悉日为送达日（抄 B4-3、B4-5）；无证据 → 推定第七日不变。
- [被告在寄发或投入当日是否身在香港]：在港 → 送达有效；不在港且其后在港也未见到令状 → 送达无效，须重新送达（抄 B4-6）。
- [邮件是否被退回]：未退回 → 支持推定送达；已退回 → 推翻推定的有力证据。
- [被告是否已认收送达]：已认收 → 以认收日为送达日（抄 B4-1）；未认收 → 走推定日路径。
- [原告能否证明更早的实际送达]：能 → 用更早日期起算（抄 B4-4）；不能 → 维持推定日。

**范文**

> The writ was sent by registered post or inserted through the letter box at [被告地址] on [寄出日]. Under O.10 r.1(3) service is presumed on [第 7 日], absent contrary proof.

> The receipt shows that [被告] received this writ on [实际收件日]. I would use [实际收件日] rather than the presumptive date of [第 7 日].



**连带考点**：B2 · B5 · B8 · C9 · D1 · D3 · J7 · Master「算日方法」
<!-- END:compiled B4 -->

### B5 替代送达

> **本块回答**：一般方式送不到时能否改用替代送达、程序怎么走。须先证明一般送达不可行，再提出能合理使被告知悉的替代方式；程序步骤框架按申请次序写。

**判断次序**
- 一般方法为什么送达不了？
 - 多次上门不遇、多方查询都找不到 → 说明一般送达不可行（抄 B5-2）
 - 被告已知在境外 → 先确立境外送达的依据，看 B6（抄 B5-6）；营业地在内地的，除非他为逃避送达而离港，一般不批替代送达（抄 B5-9）
 - 收回物业而无人占用 → 可申请许可，把令状张贴在物业显眼处（抄 B5-7）
- 怎样申请？依 O.65 r.4 以单方传票申请，附誓章和命令草稿（抄 B5-1）
 - 建议的方法要可能使被告得知（抄 B5-8）；例如被告回复过的电话或电邮，可以把他和该账户联系起来（抄 B5-3）
 - 命令写明文件、地址、具体步骤和推定送达日（抄 B5-4）；保存每一步的证据（抄 B5-5）
- 法院也可以免除亲自送达的要求（抄 B5-10）

<!-- BEGIN:compiled B5 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 0E. 特殊主体与 substituted service（CO03；答题块原文，深查看该节）

**程序步骤框架**（「怎样替代送达／为何申请被驳回」题按步编号写）

【替代送达申请】

> (1) Show first that service by ordinary means is impracticable: [多次上门不遇／多方查询无果的具体尝试]. (2) If the defendant is known to be outside Hong Kong, substituted service is generally refused — the proper route is leave for service out of the jurisdiction under O.11 (see B6), unless he left Hong Kong to evade service. (3) Apply by ex parte summons under O.65 r.4 with an affidavit and a draft order. (4) Propose a method likely to bring the proceedings to the defendant's attention: [他回复过的电邮或电话／最后为人所知的地址], explaining the link between him and the account or address. (5) The draft order must specify the documents, the address or account, the exact steps and the deemed date of service; keep evidence of every step taken. (6) For recovery of unoccupied premises, leave may be sought to affix the writ at a conspicuous part of the property.

**题面信号**：多次上门不遇；被告仍用同一电话、WhatsApp 或电邮回复。

**给分句**
- B5-1　Apply ex parte under O.65 r.4 by summons supported by an affidavit and draft order.
- B5-2　Visits at [different dates and times] and [inquiries] show why ordinary service is impracticable.
- B5-3　D’s replies identifying [transaction] connect D to [account].
- B5-4　Seek an order specifying the documents, address, exact steps and deemed date.
- B5-5　Preserve proof of each step.
- B5-6　If D is known to be abroad, first establish the jurisdictional basis for service out.
- B5-7　For recovery of premises or land where nobody appears in possession, the plaintiff may seek leave to serve by affixing the writ conspicuously on the premises (O.10 r.4).
- B5-8　The proposed substituted method must be likely to bring the document to the notice of the person to be served (Chan Yeuk Mui v Ng Shu Chi).
- B5-9　Where the defendant’s place of business is in the Mainland, substituted service is generally not ordered unless the defendant left the jurisdiction to evade service (Wilding v Bean).
- B5-10　The court may dispense with a requirement for personal service (O.65 r.1(2)).

**期限句**
- B5-T1　Master 期限表「替代或域外送达」行（期限表；算日按 Master「算日方法」八步）：O.65 r.4／O.11；按 leave 和 order 的实际条款 先核 gateway、实体门槛、适当法院及当地法；替代方式的 deemed date 按命令

**范文**

> Apply ex parte under O.65 r.4. The failed visits on [到访日期] at the only address found, [地址], show impracticability.



**连带考点**：B1 · B2 · B4 · B6 · B7 · B8 · C9 · D1 · Master「算日方法」
<!-- END:compiled B5 -->

### B6 境外送达

> **本块回答**：被告在境外时如何取得送达许可。须证明案件属于许可情形、香港是适当法院且有良好可争辩案情；在港有订约代理人的可简化路径。

**判断次序**
- 被告在香港有代理人代他订约吗？
 - 有 → 可申请许可向该代理人送达（抄 B6-8、B6-9）；命令要定明认收期限，命令和令状都要寄给海外的被告（抄 B6-10）
 - 没有 → 申请许可在境外送达（抄 B6-1）
 - 三项要证明：符合 O.11 r.1(1) 某一项理由（抄 B6-2）；有须审讯的严肃争议（抄 B6-3）；香港显然是合适的审讯地（抄 B6-4）
 - 附上被告所在地的证据，并披露对方的论点（抄 B6-5）；取得送达、翻译和认收的指示（抄 B6-6）
 - 合同约定的境外送达方法，不免除 O.11 的许可要求（抄 B6-11）
- 在哪里送达、怎样送达？
 - 送往内地 → 依 O.11 r.5A 向登记处提交请求和文件（抄 B6-14）；文件须附经核证的中文译本（抄 B6-7）
 - 其他地方 → 不得违反当地法律；按当地法律送达的，不必亲自送达（抄 B6-12）
- 事先没有取得许可就送达了 → 有充分理由时，法院可追溯给予许可（抄 B6-13）

<!-- BEGIN:compiled B6 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 内地↔香港送达新安排（CO03；答题块原文，深查看该节）

**程序步骤框架**（「怎样向境外被告送达」题按步编号写）

【申请许可境外送达】

> (1) Apply for leave to serve the writ out of the jurisdiction, proving three matters: the claim falls within a head of O.11 r.1(1) ([适用项]); there is a serious issue to be tried; and Hong Kong is clearly the appropriate forum. (2) Support with evidence of the defendant's whereabouts and give full and frank disclosure of the opposing arguments. (3) Obtain directions on the method of service, translation and the time for acknowledgment. (4) For service in the Mainland, lodge the request and documents at the Registry under O.11 r.5A with a certified Chinese translation; elsewhere, comply with the local law of the place of service. (5) If service was effected without prior leave, apply for retrospective leave showing good reason. A contractual method of service abroad does not dispense with O.11 leave.

【被告在港有订约代理人】

> Alternatively, apply for leave to serve the agent in Hong Kong who contracted on the defendant's behalf; the order must fix the time for acknowledgment, and the order and writ must be sent to the defendant abroad.

**题面信号**：被告是境外公司或身在境外；合约在港订立或在港违约；需追加外地当事人。

**给分句**
*答题主线*
- B6-1　Seek leave to serve [D] out.
- B6-2　There is a good arguable case within O.11 r.1(1)[limb] because [connecting fact].
- B6-3　The contemporaneous [record] raises a serious issue to be tried on [cause].
- B6-4　Hong Kong is clearly the appropriate forum given [witnesses, performance and applicable law], despite [foreign connection].
- B6-5　File supporting evidence of D’s whereabouts and disclose the competing case.
- B6-6　Obtain directions for service, translation and acknowledgment.
*规则与依据*
- B6-7　Every copy of the writ lodged must be in Chinese or accompanied by a Chinese translation certified as correct by the translator (O.11 r.5A).
- B6-8　Where an overseas principal has an agent residing and carrying on business in Hong Kong who entered into the contract, service may be effected on that agent with leave (O.10 r.2).
- B6-9　Leave to serve the agent of an overseas principal is sought by ex parte application with full explanation (O.10 r.2).
- B6-10　The order must fix the time for acknowledgment and both the order and writ must be posted to the overseas principal (O.10 r.2).
- B6-11　A contractual method extending outside Hong Kong does not remove the need to consider leave for service out under O.11.
*例外*
- B6-12　Service out of the jurisdiction must not contradict the law of the place of service, and a writ served in accordance with that law need not be served personally (O.11 r.5(2)–(3)).
- B6-13　If a writ is served out without prior leave, the court may grant retrospective leave under O.2 r.1 to cure the irregularity where good cause is shown (China Medical Technologies Inc v Paul Weiss).
*期限与程序*
- B6-14　A person who wishes to serve a writ in the Mainland under O.11 r.5A must lodge in the Registry a request for such service, together with two copies of the writ and two additional copies for the person to be served.

**范文**

> Seek leave under O.11. Signature at [签约地点] supports r.1(1)(d)(i). Non-performance at [在港履行地点] supports r.1(1)(e). The record in [违约文件] raises a serious issue to be tried.



**连带考点**：B2 · B5 · B7 · B8 · C1 · C4 · C10 · Master「算日方法」
<!-- END:compiled B6 -->

### B7 认收送达与管辖权异议

> **本块回答**：被告认收送达的期限与方式、想挑战管辖权怎么做。本地送达十四日、境外按许可命令；提异议须在认收时表明并在限期内申请。

**判断次序**
- 认收期限是哪天？
 - 本地送达 → 送达后 14 日，包括送达当日（抄 B7-4）；送达日看 B4，日期怎么数看 B8
 - 高等法院、期间跨 8 月 → 令状附有申索陈述书的，认收期限照常计算；一般背书令状的，8 月不计（看 B8）
 - 境外送达 → 按许可命令所定的期限（抄 B7-5）；境外送达的许可和方式看 B6
 - 逾期认收 → 抗辩期限不因此延长（抄 B7-11）
- 被告不想在香港应讼吗？
 - 是 → 先认收并表明拟抗辩（抄 B7-1），在抗辩期限内依 O.12 r.8 以传票加誓章申请（抄 B7-2、B7-12），期间不要就实质问题答辩（抄 B7-3）
 - 申请什么：撤销送达或许可（抄 B7-R1），或者暂缓香港的诉讼（抄 B7-R2）
 - 没有在期限内申请 → 认收被视为服从香港管辖（抄 B7-9）
- 用什么理由？
 - 合同有专属外地管辖条款 → 想在香港诉讼的一方负很重的举证责任，香港诉讼很可能被暂缓（抄 B7-6）
 - 合同有非专属的香港管辖条款 → 要有很强的理由才能说香港不合适（抄 B7-10）
 - 没有管辖条款 → 按不方便法院原则，被告要证明另一地明显更合适（抄 B7-7），法院再看原告是否会失去在港诉讼的利益（抄 B7-8）

<!-- BEGIN:compiled B7 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 6. 一页极速记忆与速查公式（CO03；答题块原文，深查看该节）

**题面信号**：被告收到令状，问认收期限；被告不接受香港管辖，担心认收即服从。

**给分句**
*答题主线*
- B7-1　Acknowledge service indicating an intention to defend and reserve the jurisdiction objection.
- B7-2　Apply under O.12 r.8 within the time for serving the Defence, with affidavit evidence.
- B7-3　Do not plead to the merits meanwhile.
- B7-4　For local service the 14-day acknowledgment period includes [service date], so the last day is [date].
- B7-5　For service out use the period in the order.
*条件与测试*
- B7-6　Where the parties agreed an exclusive jurisdiction clause, there is a heavy burden on the party seeking to escape it: if the clause names another forum and the action is started in Hong Kong, there is a strong case to stay the Hong Kong action.
- B7-7　For forum non conveniens, the defendant must show both that Hong Kong is not the natural or appropriate forum and that another available forum is clearly or distinctly more appropriate (The Spiliada).
- B7-8　If another forum is clearly more appropriate, the court considers whether the plaintiff would be deprived of a personal or juridical advantage of litigating in Hong Kong (The Spiliada).
*例外*
- B7-9　Unless the defendant applies under O.12 r.8(1) or (2) within the time limited for service of a defence, or withdraws the acknowledgment by leave, the acknowledgment of service is treated as a submission to the jurisdiction (O.12 r.8(7); Re Resource 1).
*后果*
- B7-10　Where Hong Kong is named in a non-exclusive jurisdiction clause, very strong reasons are needed to show that Hong Kong is not the appropriate forum.
- B7-11　Late acknowledgment does not extend the time for serving the Defence (O.12 r.6(2)).
*期限与程序*
- B7-12　An application to stay on the ground of an agreement excluding the jurisdiction, such as an exclusive foreign jurisdiction clause, is made under O.12 r.8(2) and (2A)(b) by summons stating the grounds and supported by affidavit (O.12 r.8(3)–(4)).

**后果句**
- B7-R1　Seek to set aside [service or leave] for [defect].
- B7-R2　Alternatively seek a stay.

**期限句**
- B7-T1　Master 期限表「管辖权异议」行（期限表；算日按 Master「算日方法」八步）：O.12 r.8：Defence 时限内申请 先提交拟抗辩通知；按 O.18 r.2 的较迟锚计算，再发 summons；及时申请的程序后果另查

**范文**

> Acknowledge service by [认收最后日], counting [送达日] as day one. Indicate an intention to defend and reserve the objection. Apply by summons with affidavit evidence under O.12 r.8 by [抗辩书最后日], before pleading to the merits.

> If service was valid, seek a stay on forum grounds, not an order declaring the mode of delivery invalid.



**连带考点**：B5 · B6 · B8 · C1 · C4 · C10 · Master「算日方法」
<!-- END:compiled B7 -->

### B8 期限计算

> **本块回答**：任何期限从哪天数、怎么数。起算当日一般不计，「完整日」两端都不计；配合期限册的算日方法逐日推。

**判断次序**
- 起算事件和日期是什么？（抄 B8-1）
- 期间是「之后若干日」还是「之前若干日」、是否「完整日」？
 - 起算当日一般不计（抄 B8-R1）；完整日两端都不计（抄 B8-R2）
- 期间是 7 日或以下吗？
 - 是 → 排除周六、周日、公众假期（抄 B8-2）；黑雨或八号风球日也排除（抄 B8-5）
- 届满日法院登记处不开门 → 顺延到下一个开门日（抄 B8-3）
- 是送达给对方的文件吗？
 - 在指明日子或工作日下午 4 时后送达 → 视为下一个工作日送达（抄 B8-6）
 - 须在聆讯前若干日送达 → 从聆讯日倒数，宁早勿迟（抄 B8-4）
- 案件在高等法院、期间跨 8 月吗？
 - 暑期规则只适用于高等法院，不适用于区域法院（抄 B8-7）；法院可以命令照常计算（抄 B8-8）
 - 诉答文书的送达、存档、修改期间 → 8 月不计（抄 B8-9）
 - 其他不超过一个月的期间（例如传票通知期、上诉通知）→ 8 月同样不计（抄 B8-10）
 - 认收期限：令状附有申索陈述书的，照常计算；一般背书令状的，8 月不计（抄 B8-11）

<!-- BEGIN:compiled B8 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 两个课堂日数计算例与SG06（CO03；答题块原文，深查看该节）

**题面信号**：题面出现 within、after、before、clear days、周末、公众假期、八月、恶劣天气。

**给分句**
- B8-1　The trigger is [event] on [date].
- B8-2　For a period of seven days or less omit specified days, including Saturdays, Sundays and public holidays.
- B8-3　If a registry act falls due when the registry is closed, apply O.3 r.4.
- B8-4　For service before a hearing, work backwards and serve earlier if necessary.
- B8-5　Any day throughout or for part of which a black rainstorm or gale warning is in force is a specified day (IGCO s.71(2)).
- B8-6　A document other than an originating process served on a specified day or after 4 p.m. on a business day is deemed served on the next day that is not a specified day (O.65 r.7).
- B8-7　The summer vacation rule applies only to the High Court and not to the District Court.
- B8-8　The court may direct that time run during the summer vacation under O.3 r.3 and HCO s.31(1).
- B8-9　In the High Court, unless the court otherwise directs, the Summer Vacation (1 to 31 August) is excluded in reckoning any period for serving, filing or amending a pleading (O.3 r.3).
- B8-10　Under HCO s.31(1), where a period not exceeding one month is allowed for doing an act or taking a proceeding, such as serving a summons or a notice of appeal, the days in the Summer Vacation are not counted unless the court otherwise directs.
- B8-11　The proviso to HCO s.31(1) does not extend the time for acknowledging service of a writ endorsed with a statement of claim; where the writ is generally indorsed, the August days are not counted in the fourteen-day period.

**后果句**
- B8-R1　Exclude that day under O.3 r.2 unless the applicable rule includes it.
- B8-R2　For clear days exclude both endpoints.

**期限句**
- B8-T1　Where, apart from this paragraph, the period in question, being a period of 7 days or less, would include a specified day , that day shall be excluded. ( 35 of 1998 s. 5 ; 18 of 2016 s. 5 ) 　Master 期限表「O.3 r.2／Cap.1 s.71」行（期限表；算日按 Master「算日方法」八步）
- B8-T2　Master 期限表「高院暑期」行（期限表；算日按 Master「算日方法」八步）：RHC O.3 r.3、HCO s.31；诉答及不超过一月的相关期间分别核 DC 不套高院暑期；高院可命照跑；AOS 等先核适用规则及是否附 SoC
- B8-T3　the date of service shall, unless the contrary is shown, be deemed to be the seventh day (ignoring Order 3, rule 2(5) ) after the date on which the copy was sent to, or as the case may be, inserted through the letter box for, the address in question; 　Master 期限表「O.10 邮寄／信箱」行（期限表；算日按 Master「算日方法」八步）
- B8-T4　O.3 r.2(2): Where the act is required to be done within a specified period after or from a specified date, the period begins immediately after that date.
- B8-T5　O.3 r.2(3): Where the act is required to be done within or not less than a specified period before a specified date, the period ends immediately before that date.
- B8-T6　O.3 r.2(4): Where the act is required to be done a specified number of clear days before or after a specified date, at least that number of days must intervene between the day on which the act is done and that date.
- B8-T7　O.3 r.2(5): Where, apart from this paragraph, the period in question, being a period of 7 days or less, would include a specified day , that day shall be excluded. A specified day means a Saturday, a general holiday, a gale warning day, a black rainstorm warning day, or (where the act is to be done at an office of the Court) another day on which the office is closed (O.3 r.2(6)).

**范文**

> Posting on [寄出日] gives presumptive service on [第 7 日] under O.10 r.1(3). Counting service as day one gives [第 14 日]. Allow filing up to [登记处开门的最后日] after the registry adjustment. Recheck the file before seeking judgment on [可申请日].



**连带考点**：B4 · C1 · D1 · H4 · H8 · H10 · M1 · M9 · Master「算日方法」
<!-- END:compiled B8 -->

### B9 送达不当的后果

> **本块回答**：送达有瑕疵时程序是否失效。瑕疵只是不规则、可补救；但没有有效送达而取得的缺席判决可被撤销。

**判断次序**
- 送达有瑕疵怎么办？瑕疵只是不规则，法院可依 O.2 r.1 补救；但在没有有效送达下取得的缺席判决可被撤销（抄 B9-1）
- 被告已经被入判 → 撤销判决看 D3；送达日看 B4

<!-- BEGIN:compiled B9 (来源：[CO03] Service and AOS.md 答题块，勿在此处修改) -->
**制度卡**：B 卡 · 送达如何牵动缺席判决、抗辩期与管辖异议（CO03；答题块原文，深查看该节）

**题面信号**：被告称从未收到令状；原告已取得缺席判决；送达有程序瑕疵。

**给分句**
- B9-1　Defective service is an irregularity: the court may cure it under O.2 r.1 (HSBC v Ong; 3D Gold; China Medical v Paul Weiss), but a default judgment entered without valid service is liable to be set aside.

**范文**

> Once due service is proved under O.13 r.7, P can enter judgment after the prescribed time expired on [认收期限届满日].



**连带考点**：A1 · B3 · D1 · D3 · G1
<!-- END:compiled B9 -->

## C　诉答、追加与修订

依据卡：CO04-05-10 · CO06-09

### C·0 主题规则总览（取自 C 卡，即 CO04-05-10）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **Level 4（实质事实 - Material Facts）**：支撑 Level 3 每一项要件的具体事实（**即必须写入 SOC 的内容**）。
- C1、C2 先看需答哪份文书。只争执 Defence 可依 implied joinder，要抗辩反申索则须实际答辩。
- C3、C4、C9、C10 先核谁向谁要判决。先查 O.15 r.3 再决定是否用 O.16。
- C5、C7 区分欠缺详情、需要证据和诉因在法律上不能成立。
- C6、C8 区分修改对象。改变已诉版本须说明依据，另查时效及是否需许可。

### C1 诉答期限与关闭

> **本块回答**：每一份诉状该在哪天前送达、诉答何时关闭。用期限速查表逐份对照；关闭日起算后续程序时钟。

**判断次序**
- 现在算的是哪一份诉状的期限？
 - 申索陈述书：若令状采用一般背书 → 被告送达拟抗辩通知后 14 日内送达，除非已随令状送达（抄 C1-1）；内容可包括令状已经提及的诉因，或由同一事实产生的诉因（抄 C1-7）
 - 抗辩书：认收期限届满后 28 日，或申索陈述书送达后 28 日，取较迟者（抄 C1-2）；如有反申索，应随抗辩书一并送达（抄 C1-3）
 - 反申索抗辩书：反申索送达后 28 日（抄 C1-4）
 - Reply 如有必要，须在 Defence 送达后 28 日内送达。也抗辩反申索时合写（C2-5）。
- 诉答什么时候关闭？
 - 有 Reply，或只有反申索抗辩书 → 自该文书送达后 14 日关闭（抄 C1-5）；整段答案见下方范文「有回应」
 - 两种文书都没有 → 抗辩书送达后 28 日关闭（抄 C1-6）；整段答案见下方范文「无 Reply 亦无反申索抗辩」
 - 抗辩书其后经修订 → 原告可在修订送达后 14 日内送达或修订 Reply；规则没有明文说明 28 日是否重新起算，因此按较早日期安排并写明另一种算法（抄 C1-9）
 - 一般背书并伴随反申索的综合情形，整段答案见下方范文「一般背书并反诉」
- 诉状的其他要求
 - 每份诉状须有真实性陈述；缺失真实性陈述的，法院可命令补上或剔除（抄 C1-10、C1-11）；虚假陈述可构成藐视法庭（抄 C1-12）
 - 法律推定的事实、由对方举证的事实不必陈述（抄 C1-8）；未提出申索的济助，法院不能判给（抄 C1-13）
- 认收期限见 B7；日期计算方法见 B8

**情形区分**：一般背书并反诉；无 Reply 亦无反申索抗辩；有回应。下面范文按这些情形分段。

<!-- BEGIN:compiled C1 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0C.6 诉答生命周期、时限表与诉答完结（CO04-05-10；答题块原文，深查看该节）

**期限速查**（题型 2 应先识别诉状类型，再查本行，最后按 Master「算日方法」逐日计算）

| 诉状 | 期限规则 | 起算点 |
| --- | --- | --- |
| 申索陈述书（一般背书令状） | 14 日 | 被告送达拟抗辩通知；已随令状送达则无需再次送达 |
| 抗辩书 | 28 日，取较迟者 | 认收期限届满之日／申索陈述书送达之日 |
| 反申索 | 随抗辩书一并送达 | — |
| 反申索抗辩书 | 28 日 | 反申索送达之日 |
| 诉答关闭（有 Reply 或反申索抗辩书） | 14 日后关闭 | 该份文书送达之日 |
| 诉答关闭（两者皆无） | 28 日后关闭 | 抗辩书送达之日 |

抗辩书其后经修订的，原告可在修订送达后 14 日内送达或修订 Reply；规则没有明文说明 28 日期限是否重新计算，因此应按较早日期安排，并在答案中写明两种算法。每份诉状均须有真实性陈述；缺失真实性陈述的，法院可命令补上或将诉状剔除。算出的日期还须覆核 Master「算日方法」的顺延规则。

**题面信号**：一般背书令状，实际认收早于最后期限，其后又出现反申索。

**给分句**
*答题主线*
- C1-1　P must serve the Statement of Claim by [notice plus 14 days] unless it accompanied the writ.
- C1-2　D’s Defence falls due on the later of [acknowledgment deadline plus 28 days] and [service of claim plus 28 days].
- C1-3　Serve the counterclaim with the Defence.
- C1-4　P’s Defence to Counterclaim is due by [service plus 28 days].
- C1-5　Under O.18 r.20 pleadings close 14 days after service of the Reply or, if there is none, the Defence to Counterclaim.
- C1-6　If neither a Reply nor a Defence to Counterclaim is served, pleadings close 28 days after service of the Defence under O.18 r.20(1)(b). The parties ordinarily exchange lists of documents within 14 days and file and serve their timetabling questionnaires within 28 days of that same close date.
*条件与测试*
- C1-7　A statement of claim may include a cause of action mentioned in the generally endorsed writ or arising from the same, included or constituent facts (O.18 r.15(2)).
*例外*
- C1-8　A fact presumed by law, or a fact which the opponent bears the burden of proving, need not be pleaded (O.18 r.7(3)).
*后果*
- C1-9　Where an amended defence is served, the plaintiff may serve or amend its reply within 14 days after service of the amended defence (O.20 r.3(3)); the rules do not say whether the 28-day period in O.18 r.20(1)(b) restarts, so compute your own deadlines from the original defence and state the alternative.
- C1-10　If a document is not verified, the court may order it to be verified by a statement of truth (O.41A r.8).
- C1-11　A pleading may be struck out if it is not verified by a statement of truth (O.41A r.6).
- C1-12　A false statement of truth may constitute contempt of court, including where signed by the legal representative (O.41A r.9(1)).
- C1-13　The court cannot grant relief which has not been claimed at all (Belmont Finance Corp Ltd v Williams Furniture Ltd).

**期限句**
- C1-T1　Unless the court orders otherwise, P must serve a separate SoC by [notice of intention to defend + 14 days] if none was served with the writ (O.18 r.1).
- C1-T2　Following amendment under O.20 r.3, D must serve the Defence or amended Defence by the later of [original deadline] and [service of amended SoC + 14 days].
- C1-T3　Under O.18 r.20, use [Reply served + 14 days], or [Defence to Counterclaim served + 14 days] if that alone was served. If neither was served, use [Defence served + 28 days].

**常见错误**
- 依 O.18 r.20，有 Reply 时，自 Reply 送达日起加 14 日；只有反申索抗辩书时，自该抗辩书送达日起加 14 日；两者皆无时，期限为 Defence 送达后 28 日。
- further and better particulars 请求不会停止期限计算。
- 不得在前述期限之外再机械加一次 14 日。
- 诉答关闭后接续 O.24 披露和 O.25 案件管理程序。

**范文**

**【一般背书并反诉】**

Under O.18 rr.1–3 notice on [实际拟抗辩通知日] makes the Statement of Claim due on [通知后14日]. Compare [AOS 法定届满加28日] and [实际 SoC 送达加28日]. D must serve the Defence and Counterclaim by [两者较迟日]. The Defence to Counterclaim is due on [反申索送达加28日].

**【无 Reply 亦无反申索抗辩】**

Under r.20(1)(b) pleadings close on [按本题情形计算的关闭日], 28 days after service of the Defence. An outstanding request for particulars does not stop that clock.

**【有回应】**

Under r.20(1)(a) pleadings close on [按本题情形计算的关闭日], 14 days after service of the Reply or, where there is no Reply, the Defence to Counterclaim.



> **事实改变时**　An outstanding request for particulars does not postpone deemed closure under O.18 r.20(2). Continue to diary discovery and case management.

**连带考点**：B6 · B7 · B8 · C3 · C4 · C10 · F1 · G1 · G3 · I3 · M1 · Master「算日方法」
<!-- END:compiled C1 -->

### C2 逐段回应与 Reply

> **本块回答**：收到抗辩书后原告要不要回复、怎么写 Reply。纯粹否认不必回复；抗辩书提出积极新事实而原告要靠另一事实反驳的，须在 Reply 明确陈述。

**判断次序**
- 被告的抗辩书只是否认原告的说法吗？
 - 是 → 原告不必回复（抄 C2-1）；没有 Reply 时，抗辩书的每项重要主张都视为有争议（抄 C2-2）；整段答案见下方范文「仅不承认」
 - 抗辩书提出了新的积极事实（例如免责条款）→ 原告需要依靠另一项新事实反驳时，应在 Reply 中明确陈述，并与申索一致（抄 C2-3）；与申索矛盾的，要修订申索（抄 C2-4）；整段答案见下方范文「另有积极版本」
 - 原告要抗辩反申索，须送达 Defence to Counterclaim。若同时送达 Reply，两者必须合写（C2-5，范文「附有反申索」）。
- 被告写抗辩书时要注意什么？
 - 承认属实的部分，对有争议的事实具体否认或不承认。漏答先核 r.13(6)（C2-6）。
 - 要陈述自己的正面案情，否则审讯时不能提出相反的事实证据（抄 C2-7）
 - 否认或不承认的主张，原告在审讯时要证明（抄 C2-8）

**情形区分**：仅不承认；另有积极版本；附有反申索。下面范文按这些情形分段。

<!-- BEGIN:compiled C2 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0E.4 Reply的必要性与争点默示成立（CO04-05-10；答题块原文，深查看该节）

**题面信号**：被告的 Defence 只否认原告的说法，或提出新的积极事实、免责条款或其他抗辩理由，原告问是否须 Reply。

**给分句**
- C2-1　P need not reply merely to dispute D’s account.
- C2-2　Under O.18 r.14(1) and (4) implied joinder puts each material allegation in the Defence in issue.
- C2-3　If P relies on [new positive fact defeating the exclusion], plead it expressly in a Reply consistent with the claim.
- C2-4　If the new case contradicts the claim, seek amendment.
- C2-5　If P contests the counterclaim, P must serve a Defence to Counterclaim. If P also serves a Reply, both must be in the same document under O.18 r.3(2)–(3).
- C2-6　Under O.18 r.13, admit what is true and specifically traverse disputed facts. An unanswered allegation is generally admitted unless the pleading already sets out the nature of the party’s case on that issue under r.13(6).
- C2-7　A defendant must plead a positive case in the Defence and otherwise is not entitled to call evidence of fact contrary to the plaintiff’s case.
- C2-8　Traversing by either denial or non-admission requires the plaintiff to prove the allegation at trial.

**常见错误**
- 如果原告想引入新的积极事实反驳免责条款，必须送达 Reply，且不得与原诉状矛盾。
- 对反申索必须送达独立的 Defence to Counterclaim；针对 Defence 发生的默示争点不能替代该抗辩。

**范文**

**【仅不承认】**

P need not reply merely to dispute D’s reliance on [所依赖的免责内容]. Under O.18 r.14(1) and (4) implied joinder operates as a non-admission of material allegations in the Defence.

**【另有积极版本】**

P relies on the further assurance “[原告另有的保证或误导性原话]”. Plead it expressly in a Reply if consistent with the claim. If it contradicts the pleaded case, seek amendment instead.

**【附有反申索】**

Service of the counterclaim on [反申索送达日] requires a Defence to Counterclaim by [抗辩截止日]. Implied joinder on the Defence does not answer it. If P also serves a Reply, combine both in one document.



> **事实改变时**　If D has also counterclaimed, implied joinder on the Defence leaves that separate claim unanswered. Plead a Defence to Counterclaim by its own deadline.

**连带考点**：C4 · L6
<!-- END:compiled C2 -->

### C3 抵销与反申索

> **本块回答**　先核法律抵销，再核衡平抵销。若被告还要取得付款判决，另提反申索。

**判断次序**
- 被告对原告有反向的金钱申索吗？
 - 双方是同一身份、互相到期的定额债务 → 法律上的抵销（抄 C3-2）；整段答案见下方范文「同身份相互到期定额债」
 - 反申索与原告的申索出自同一履约、关系密切 → 衡平法上的抵销，要说明不考虑它就执行原告的申索会明显不公（抄 C3-3）；整段答案见下方范文「同一履约紧密关联」
 - 两类抵销条件均不满足 → 只能作独立的反申索，它本身不能阻止简易判决（抄 C3-4）；有具体风险时可申请暂缓执行（抄 C3-R1）；整段答案见下方范文「独立余额或无关联债」
- 要求法院判原告付款时，反申索须列明完整请求。另有抵销依据时，在 Defence 中明示（C3-1、C3-5）。

**情形区分**：同身份相互到期定额债；同一履约紧密关联；独立余额或无关联债。下面范文按这些情形分段。

<!-- BEGIN:compiled C3 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0F.1 Set-off与counterclaim（CO04-05-10；答题块原文，深查看该节）

**题面信号**：同一交易有损失，客户还要追回超过原告申索的差额。

**给分句**
- C3-1　D should counterclaim for the full amount of [debt] and plead any available set-off separately in the Defence. Set-off alone cannot yield a judgment in D’s favour.
- C3-2　A legal set-off requires mutual liquidated debts due in the same capacities.
- C3-3　For equitable set-off explain why [cross-claim] is so closely connected that enforcing the demand without it would be manifestly unjust.
- C3-4　An independent counterclaim under O.15 r.2 does not itself defeat summary judgment.
- C3-5　D must add the Counterclaim to the Defence in the same document under O.15 r.2(1).

**后果句**
- C3-R1　Seek a stay of execution if [concrete risk] warrants it.

**期限句**
- C3-T1　A reply to any defence must be served by the plaintiff before the expiration of 28 days after the service on him of that defence, and a defence to counterclaim must be served by the plaintiff before the expiration of 28 days after the service on him of the counterclaim to which it relates. ( L.N. 152 of 2008 ) 　Master 期限表「Reply／Defence to Counter」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 单纯反申索未必阻却 O.14。
- 答案应说明抵销后的净额、是否另有付款请求，以及申请 stay 的具体理由。

**范文**

**【同身份相互到期定额债】**

D should plead legal set-off. The mutual liquidated debts of HK$[索偿额] and HK$[反向债额] are due in the same capacities. Only the net difference of HK$[扣后净额的绝对数] remains in dispute.

**【同一履约紧密关联】**

The cross-claim concerns the very performance for which P seeks payment under [双方共同交易名称]. It would be manifestly unjust to enforce that demand without taking the connected loss into account.

**【独立余额或无关联债】**

Counterclaim under O.15 r.2 for affirmative relief. An independent cross-claim alone does not defeat summary judgment on P’s debt.



> **事实改变时**　If the two demands concern different parties or capacities, identify why mutuality fails. Do not subtract the cross-claim from the debt without a separate basis.

**连带考点**：B8 · C1 · C4 · I3 · Master「算日方法」
<!-- END:compiled C3 -->

### C4 第三方与分担

> **本块回答**　先查被告有无对原告的反申索及 O.15 r.3 条件。不能反申索时，对已在案者查 r.8，对案外人查 r.1。

**判断次序**
- 被告想把责任转给谁？
 - 已经是本案当事人、且可以用反申索追究 → 必须用反申索，不能发分担通知（抄 C4-7、C4-11；分拣根据抄 C4-17）
 - 对已在案者，若符合 r.8(1) 且不能以反申索提出，用 contribution notice（C4-17）。
 - 对案外人，先查能否加入已有的反申索。若循 O.16 r.1，须已表明拟抗辩并有适用依据。
 - 求弥偿须证明权源和范围。求分担须说明双方如何就同一损害负责（C4-1、C4-2、C4-6）。
 - 整段答案见下方范文「有明示弥偿」「共同造成同一损害」或「只是不同损害」
- 什么时候发、要不要许可？
 - writ 案中被告已表明拟抗辩，并在送达 Defence 前发出通知，可免许可（C4-12）。
 - 否则 → 申请许可，附证据说明申索和时间（抄 C4-3）
 - 送达通知和所需诉状，需要境外送达的另取许可（抄 C4-4）；已在主诉讼认收的，不必再认收（抄 C4-14）
- 第三方回应以后
 - 第三方拟抗辩 → 申请指示，决定共同争点和分摊（抄 C4-5）；原告不是第三方程序的当事人，但法院可命令双方之间的披露（抄 C4-8，拟制根据抄 C4-18）
 - 第三方不拟抗辩 → 视为承认通知中的申索，受判决约束（抄 C4-16）；被告只可就分担申请判决，弥偿判决另依 O.16 r.7（抄 C4-13）
- 结果
 - 原告的申索失败 → 只为转嫁责任的第三方申索可能失去意义（抄 C4-15）
 - 执行：被告先清偿原告的判决，才能对第三方执行，法院许可的除外（抄 C4-10）；讼费由法院酌情决定（抄 C4-9）

**情形区分**：有明示弥偿；共同造成同一损害；只是不同损害。下面范文按这些情形分段。

<!-- BEGIN:compiled C4 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0F.5 O.16入口、实体基础及许可（CO04-05-10；答题块原文，深查看该节）

**程序步骤框架**（遇到「怎样发第三方通知／分担责任」类题目时，按步骤编号作答）

【被告对案外人发第三方通知】

> (1) Identify the basis under O.16 r.1: contribution for [same damage] under s.3 of Cap.377, or indemnity under [source and scope of indemnity]; or relief substantially the same as claimed by the plaintiff; or a common question to be determined. (2) Issue the third party notice: if D has given notice of intention to defend and issues before serving the Defence in a writ action, no leave is required; otherwise apply for leave with evidence explaining the claim and the timing. (3) Serve the notice with the pleadings on the third party; for service out of the jurisdiction obtain separate leave. (4) If the third party intends to defend, apply for directions on the common issues and apportionment; if he does not, he is deemed to admit the claim in the notice and is bound by the judgment. (5) Note for the answer: the notice governs the issues between D and T — it cannot give the plaintiff a direct judgment against the third party; for that the plaintiff must join him as a defendant.

**题面信号**：被告承认可能承担责任，制造商、分包商或共同侵权人也有责任。

**给分句**
*答题主线*
- C4-1　D should claim [indemnity under clause X or contribution under s.3 of Cap.377] from T.
- C4-2　Both are answerable for [same damage] because [facts].
- C4-3　Otherwise seek leave with evidence explaining the claim and timing.
- C4-4　Serve the notice and required pleadings, obtaining leave for service out if needed.
- C4-5　After acknowledgment seek directions to determine the common issues and any apportionment.
*规则与依据*
- C4-6　Contribution is founded on general principles of justice and does not spring from contract, although contract may qualify it (Dering v Earl of Winchelsea).
- C4-7　If the claim against an existing party could be made by counterclaim, the defendant must counterclaim rather than issue a contribution notice (O.16 r.8(2)).
- C4-8　The plaintiff is not a party to third party proceedings, but the court may order discovery or interrogatories between plaintiff and third party (Eden v Weardale).
- C4-9　The court may make any order as to the costs of third party proceedings as justice requires, normally but not invariably following the event.
- C4-10　Execution against a third party may not issue until the defendant has satisfied the plaintiff’s judgment, unless the court grants leave (O.16 r.7(2)).
*条件与测试*
- C4-11　The choice between counterclaim and contribution notice depends on whether the other party is liable with the plaintiff on the counterclaim or the relief relates to the original subject matter.
*例外*
- C4-12　D must first give notice of intention to defend. Leave to issue is unnecessary only if the action began by writ and D issues the notice before serving the Defence (O.16 r.1(1)–(2)).
- C4-13　On a third party’s deemed admission the defendant may apply for judgment only for contribution; indemnity judgment is available under O.16 r.7 (O.16 r.5).
- C4-14　Acknowledgment is not necessary where the recipient of a contribution notice has already acknowledged service in the main proceedings (O.16 r.8(3)).
*后果*
- C4-15　If the plaintiff’s claim fails, a third party claim dependent on passing on the defendant’s liability may no longer be viable.
- C4-16　If a third party does not give notice of intention to defend, the third party is deemed to admit the claim in the notice and is bound by relevant judgments or decisions (O.16 r.5).
- C4-17　D1 may join D2 to a counterclaim against P if D2 is liable with P on its subject matter or the relief against D2 is connected with the original subject matter (O.15 r.3). If the claim can be made that way, O.16 r.8(2) excludes a contribution notice. Otherwise use r.8 for a qualifying claim against an existing party.
- C4-18　By O.16 r.1(3) the third party is treated as if he had been duly sued in the ordinary way by the defendant, not by the plaintiff; the notice creates no claim between plaintiff and third party.

**期限句**
- C4-T1　Master 期限表「Third Party Notice」行（期限表；算日按 Master「算日方法」八步）：依 O.16 r.1(2)，在 writ 案中，只有在送达 Defence 前发出 TPN，才可无须申请许可。是否需要许可以及送达要求应分别审查。TPN 使用 Form 20／21，并随附经调整的 Form 14。域内 AOS 期限通常为 14 日，且包括送达日；域外送达须另按 O.11 审查。

**常见错误**
- 应核对原告是否已起诉该人、送达地点以及独立时效。
- 送达通知及诉讼材料后，应申请 directions。
- 原告不会因此自动取得对第三方的判决。

**范文**

**【有明示弥偿】**

Claim an indemnity against [追偿对象] under clause [弥偿条款编号]. The work allocated to [追偿对象] was [该方实际负责的工作], and the loss alleged against D falls within that allocation. Seek reimbursement to the extent provided by the clause.

**【共同造成同一损害】**

Claim contribution from [追偿对象] under s.3 of Cap.377. Both parties face liability for [主案所涉同一项损害] arising from the way [该方实际负责的工作] was performed. Seek a just allocation. This does not reduce P’s rights against D.

**【只是不同损害】**

If the loss attributed to [追偿对象] is distinct from [主案所涉同一项损害], do not rely on contribution for the same damage.



> **事实改变时**　Contribution reallocates the same damage between responsible parties. Indemnity requires a basis for shifting the specified liability in full.

**连带考点**：B6 · B7 · B8 · C1 · C2 · C3 · C9 · C10 · E3 · F7 · F8 · I3 · J3 · L6 · Master「算日方法」
<!-- END:compiled C4 -->

### C5 详情与剔除

> **本块回答**：对方诉状细节不足时如何索取详情。先去信指明缺什么，被拒后依 O.18 r.12(3A) 申请命令；欺诈类指控必须写明何时何地谁说了什么。

**判断次序**
- 对方诉状缺少细节（例如欺诈没写何时何地谁说了什么）吗？
 - 是 → 先依 O.18 r.12(6) 去信，指明段落并要求说明谁、对谁、何时、何地、说了什么（抄 C5-1）；理由是缺少这些事实就无法答辩（抄 C5-R1）；整段答案见下方范文「缺少 particulars」
 - 对方拒绝 → 依 r.12(3A) 申请命令，说明对公正处理或节省讼费有必要（抄 C5-R2）；整段答案见下方范文「拒绝后接写」
 - 抗辩书送达前，除非答辩所必需，一般不会命令提供详情（抄 C5-3）
 - 只是想知道对方会怎样证明 → 不能要求提供证据（抄 C5-2）；整段答案见下方范文「只想知道对方如何证明」
- 对方不遵从详情命令 → 可再作附带后果的命令（抄 C5-5）；没有详情的诉状，法院可拒绝在审讯中接纳相关证据（抄 C5-6）
- 依赖刑事定罪 → 定罪经证明后，推定被告犯了该罪，除非他证明相反（抄 C5-4）

**情形区分**：缺少 particulars；拒绝后接写；只想知道对方如何证明。下面范文按这些情形分段。

<!-- BEGIN:compiled C5 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0G.4 进一步及更详细详情（CO04-05-10；答题块原文，深查看该节）

**题面信号**：诉状只说欺诈，不说何时何地、谁对谁说什么。

**给分句**
- C5-1　D should first write under O.18 r.12(6), identifying paragraph [x] and asking who made each representation, to whom, when, where and in what terms.
- C5-2　Do not demand the evidence by which P intends to prove the representation.
- C5-3　Further and better particulars will not normally be ordered before service of the Defence unless necessary or desirable to enable the defendant to plead or for some other special reason (O.18 r.12(5)).
- C5-4　If a relevant criminal conviction is proved, the defendant is taken to have committed the offence and its constituent acts unless the contrary is proved (EO s.62(2)).
- C5-5　If a party fails to comply with an order for particulars, a further order may be made on an unless basis (Tenzer v Goh).
- C5-6　The court may refuse permission to adduce evidence at trial on an unparticularised pleading (Discreet Ltd v Cubiertas y Mzov SA).

**后果句**
- C5-R1　Without those facts D cannot identify the transaction or plead a proper response.
- C5-R2　If P refuses, apply under r.12(3A) and show necessity for fair disposal or saving costs under r.12(3B).

**常见错误**
- F&BP 用于澄清已经提出的申索，不能借此索取证据或替对方补造诉因。
- 只有在对方所述即使全部属实仍无可诉基础时，才转而评估剔除。

**范文**

**【缺少 particulars】**

D should first request particulars of paragraph [诉状段号] by letter under O.18 r.12(6). Ask who made the statement about [声称失实的具体事项], when, where, to whom, in what terms and why it was false.

**【拒绝后接写】**

Apply under r.12(3A). There were several dealings during [涉多次相似交易的期间]. D cannot identify the occasion to admit or deny. The particulars are necessary for fair disposal or saving costs under r.12(3B).

**【只想知道对方如何证明】**

The pleaded transaction is identifiable. A demand for the supporting witness accounts would seek evidence, not necessary particulars.



> **事实改变时**　If P cannot identify even the statement relied on, seek an order requiring a proper pleading. Missing proof of an adequately pleaded fact belongs at a different stage.

**连带考点**：C7
<!-- END:compiled C5 -->

### C6 修改与过时效

> **本块回答**　先核修改对象、时效及次数，再选关闭前首次修改、各方书面同意或法院许可。

**判断次序**
- 诉答关闭了吗？
 - 未关闭、第一次修改 → 不需要许可，修订并送达（看 C8 与 O.20 r.3）；整段答案见下方范文「尚未关闭，首次修改」
 - 已关闭或已用过一次机会，先查书面同意（C6-11）。不能用同意路径时以传票申请许可（C6-1，范文「已关闭」）。
 - 法院一般准许，让真正的争议得到审理，除非对方的损害不能用讼费或指示弥补（抄 C6-R1）
 - 太迟、要对方重新准备或要撤销审讯日期的，可被拒绝（抄 C6-9）
- 修改的内容是否与之前的诉状不一致？
 - 不得提出与先前诉状不一致的事实或新理由（抄 C6-5）；「不一致」指新的或不同的事实，不必互相排斥，可以作择一陈述（抄 C6-7）
- 新加的诉因已过时效吗？
 - 是 → 要说明与原有事实重叠（抄 C6-2、C6-3）；整段答案见下方范文「另加已过时效诉因」
 - 更改身份（抄 C6-6）或更正当事人名称（抄 C6-8）另有条件
- 讼费和手续：提出承担修改引起的讼费，送达标明修改的版本，并附真实性陈述（抄 C6-4）；通常的讼费命令见 C6-10

**情形区分**：尚未关闭，首次修改；已关闭；另加已过时效诉因。下面范文按这些情形分段。

<!-- BEGIN:compiled C6 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0G.5 诉答修改（CO04-05-10；答题块原文，深查看该节）

**程序步骤框架**（「怎样修改诉状加入新内容」题按步编号写）

> (1) Check whether pleadings have closed: if not closed and this is the first amendment, amend and serve without leave. (2) If all parties agree in writing, use r.12 unless the amendment adds, removes or substitutes a party. Where leave is needed, apply by summons for leave, exhibiting the draft amended pleading and evidence explaining the delay ([时间解释]). (3) The court generally allows amendments so that the real controversy is tried, unless the prejudice cannot be compensated in costs or directions — e.g. requiring the opponent to prepare afresh or vacating the trial date. (4) The amendment must not be inconsistent with the earlier pleading: a new or different fact may be pleaded in the alternative, but a contradictory one may not. (5) If the new cause of action is time-barred, show that it arises out of substantially the same facts as those already pleaded. (6) Offer to pay the costs occasioned by the amendment, serve the amended version showing the alterations, and include a fresh statement of truth. (7) Then re-make any dependent application on the amended pleading — e.g. a summary judgment summons must be based on the amended statement of claim, since an affidavit cannot cure an omission in the pleading itself.

**题面信号**：加诉欺诈、改当事人、临近审讯才发现新版本。

**给分句**
- C6-1　P should apply by summons with the proposed pleading and evidence explaining the delay.
- C6-2　After limitation, identify the factual overlap under r.5(5).
- C6-3　The same statements already particularised support amendment, but an unrelated transaction would not.
- C6-4　Offer the costs occasioned by amendment, serve the marked version and verify it by a statement of truth.
- C6-5　A party shall not in any pleading make any allegation of fact, or raise any new ground of claim, inconsistent with a previous pleading of his (O.18 r.10(1)).
- C6-6　After limitation, the court may allow alteration of capacity if the new capacity existed at commencement or has since been acquired (O.20 r.5(4)).
- C6-7　“Inconsistent” means new or different facts; the allegations need not be mutually exclusive (Goldon Investment). Inconsistent allegations may be pleaded in the alternative under O.18 r.12A only where there is a reasonable basis for doing so.
- C6-8　After limitation, the court may allow correction of a party’s name if satisfied the mistake was genuine and not misleading or reasonably doubtful as to identity (O.20 r.5(3)).
- C6-9　An amendment may be refused where its lateness requires the other party to prepare a new case or causes trial dates to be vacated (Subba Alvin v Houng Kee (Asia) Ltd).
- C6-10　The usual costs order allocates the costs of and occasioned by the amendment to the other party in any event, and the costs of the amendment hearing to the party successful on leave (Lessy SARL v Pacific Star Development Ltd).
- C6-11　Under O.20 r.12, all parties may agree in writing to amend a pleading at any stage, except to add, remove or substitute a party.

**后果句**
- C6-R1　Under O.20 r.5 the court can permit a genuine issue to be tried unless [specific prejudice] cannot be cured by costs or directions (Ketteman).

**期限句**
- C6-T1　the period for service of his defence or amended defence, as the case may be, shall be either the period fixed by or under these rules for service of his defence or a period of 14 days after the amended statement of claim is served on him, whichever expires later. 　Master 期限表「Amendment」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 时效后新诉因须来自相同或实质相同已诉事实。
- 更名误称与加入全新被告另核。
- 修改依次用红、绿、紫、黄标示，并重新核实 Statement of Truth。

**范文**

**【尚未关闭，首次修改】**

Amend once without leave and serve under O.20 r.3. D may challenge by [服务修订稿后14日] under r.4. The later of [服务修订稿后14日] and [原 Defence 期限] makes the Defence due on [两者较迟日].

**【已关闭】**

Obtain written agreement under r.12 or seek leave under r.5 by summons with the marked draft and supporting evidence. Identify work still possible before [审讯日]. Offer costs and time to respond. Injustice not curable by costs weighs against leave.

**【另加已过时效诉因】**

Paragraph [原诉状段号] already pleads [原有陈述或交易名称]. The new claim rests on the same or substantially the same facts, so leave remains available under r.5(2) and (5). A different transaction would fall outside that exception.



> **事实改变时**　If the new claim depends on a different conversation and a new loss, list those additional issues. Mere identity of parties will not supply the required factual overlap.

**连带考点**：B8 · C8 · F1 · F7 · F8 · I3 · I4 · Master「算日方法」
<!-- END:compiled C6 -->

### C7 剔除与滥用

> **本块回答**：怎样申请剔除对方诉状。所述事实全属实也不成立的用 r.19(1)(a) 且不接纳证据；重复诉讼或压迫性的用其余各项并附证据。

**判断次序**
- 要剔除对方的诉状，用哪一项理由？
 - 即使所述事实全部属实也不成立 → 依 O.18 r.19(1)(a)（抄 C7-R1，门槛与性质抄 C7-6）；这一项不接纳证据（抄 C7-1）；整段答案见下方范文「即使属实也不成立」
 - 重复诉讼或压迫性的诉状 → 依 (b) 至 (d) 项，附证据（抄 C7-2）；指出先前的裁决和实际的滥用（抄 C7-3）；整段答案见下方范文「重复诉讼」
 - 补充详情或修订就能补救 → 申请较窄的命令，不要以简易方式裁决有争议的事实（抄 C7-4）；整段答案见下方范文「可修补」
- 程序：聆讯前至少 5 个完整工作日，书面告知对方申请的大致理由（抄 C7-5）

**情形区分**：即使属实也不成立；重复诉讼；可修补。下面范文按这些情形分段。

<!-- BEGIN:compiled C7 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0G.5 诉答修改（CO04-05-10；答题块原文，深查看该节）

**题面信号**：即使所述属实仍无权利，或改头换面重复诉讼。

**给分句**
- C7-1　No evidence is admissible on that limb.
- C7-2　For [repeated proceedings or oppressive pleading], rely separately on the appropriate limb in (b)–(d) with supporting evidence.
- C7-3　Identify the earlier determination and the actual abuse.
- C7-4　If particulars or amendment can cure the defect, seek that narrower order instead of deciding disputed facts summarily.
- C7-5　An applicant for striking out must write to the respondent with the broad grounds of the intended application at least five clear working days before the hearing (PD 19.1 para.5).
- C7-6　Striking out is a drastic power to be used sparingly and only in plain and obvious cases: the claim must be hopeless and unsustainable, almost incontestably bad and bound to fail; a slim chance of success is enough to defeat the application.

**后果句**
- C7-R1　Seek striking out under O.18 r.19(1)(a) only if the case fails even taking the pleaded facts at their highest.

**常见错误**
- 有可信事实争议须审讯。
- 可补救时要求限期修订。
- 与 O.14 对证据进行有限审查区分。

**范文**

**【即使属实也不成立】**

Strike out paragraph [拟剔段号] under O.18 r.19(1)(a). Even taken at its highest, it does not plead [缺少的法定或诉因要件名称]. No evidence is admissible on that limb.

**【重复诉讼】**

Rely separately on abuse under r.19(1)(d). Produce the determination in [前案编号] and identify [已裁争点名称] as the very issue already decided.

**【可修补】**

Seek particulars or a properly limited amendment. The court should not decide this disputed fact by striking out the pleading.



> **事实改变时**　If the defect is evidential rather than a failure to plead a sustainable case, limb (a) is the wrong route. Identify the proper evidential application.

**连带考点**：B8 · C5 · Master「算日方法」
<!-- END:compiled C7 -->

### C8 改令状与改认收

> **本块回答**　改令状查 O.20 r.1，改认收查 r.2，改诉答查 C6。

**判断次序**
- 要改的是什么？
 - 令状上的地址 → 一次无须许可的修订仍可用时，依 O.20 r.1 修改（抄 C8-1）；已送达的，修订后的令状要再送达每名被告（抄 C8-2）；整段答案见下方范文「只改地址」
 - 替换当事人或更改身份 → 送达后要走另一程序（抄 C8-3），看 C6；整段答案见下方范文「实际替换当事人」
 - 认收书勾错了 → 依 r.2 重新提交认收书（抄 C8-4）；由「不抗辩」改为「抗辩」，必须在判决前（抄 C8-5）；整段答案见下方范文「改认收意向」

**情形区分**：只改地址；实际替换当事人；改认收意向。下面范文按这些情形分段。

<!-- BEGIN:compiled C8 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0G.5 诉答修改（CO04-05-10；答题块原文，深查看该节）

**题面信号**：原告地址写错、被告名称写错或认收时误勾不抗辩。

**给分句**
- C8-1　Correct the address on the writ under O.20 r.1 if the single amendment remains available.
- C8-2　If already served, serve the amended writ on each defendant unless the court dispenses with service.
- C8-3　A change of party or capacity after service requires a different route.
- C8-4　For an erroneous acknowledgment, lodge a fresh acknowledgment under r.2.
- C8-5　A switch from no contest to contest without leave must precede judgment.

**常见错误**
- r.2 可免许可改勾相反抗辩意向，但原勾不抗辩者必须赶在入判前。
- 其他认收修改先求许可。
- 入判后走 D3。

**需索资料**（「令状／认收写错怎么改＋还需什么资料」题逐项写，每项给两种结果）

- [令状是否已送达]：未送达 → 一次修订即可；已送达 → 修订后的令状须再送达每名被告（抄 C8-2）。
- [要改的是地址、当事人还是身份]：地址等小错 → 一次无须许可修订（抄 C8-1）；替换当事人或更改身份 → 另一程序（抄 C8-3）。
- [一次无须许可修订是否已用掉]：未用 → 无须许可；已用 → 须申请许可。
- [要改的是否认收意向]：错误认收 → 依 r.2 重新提交（抄 C8-4）；由不抗辩转抗辩 → 须在判决前且须许可（抄 C8-5）。
- [判决是否已取得]：已取得 → 修改认收本身不能除去判决，须另走撤销程序；未取得 → 仍可按上路径改。

**范文**

**【只改地址】**

Correct [原地址] to [正确地址] under O.20 r.1 if the single amendment remains available. If already served, serve the amended writ on [已送达人] and all other defendants unless the court dispenses with service.

**【实际替换当事人】**

This changes the party rather than correcting an address. After service the ordinary r.1 shortcut is unavailable. Apply for the appropriate leave.

**【改认收意向】**

The acknowledgment states “[原来所勾选项]”. Lodge a fresh acknowledgment under r.2. A switch from no contest to contest without leave must be made before judgment.



> **事实改变时**　If D has already suffered judgment, filing an amended acknowledgment will not itself remove that judgment. Seek an order first.

**连带考点**：C6 · D3 · F8 · G1 · G3
<!-- END:compiled C8 -->

### C9 直接被告与第三方

> **本块回答**：原告想直接向第三人索偿与被告只想找人分担，是两条不同的路。前者把第三人加为被告并处理合并条件；后者的第三方通知只保障被告自己的追索。

**判断次序**
- 原告想直接向第三人取得判决吗？
 - 是 → 把第三人加为被告（抄 C9-1），陈述其责任、违反和损失，并处理 O.15 的合并条件（抄 C9-2）；法院可在任何阶段加入必要的当事人（抄 C9-5）；整段答案见下方范文「原告要直接赔偿」
 - 否，只是被告想分担 → 被告的第三方通知只保障被告自己的追索（抄 C9-3，规则根据抄 C9-7）；整段答案见下方范文「只为被告分担」
- 为什么不能只靠第三方通知？依 O.16 r.1(3) 的拟制，通知只在被告与第三人之间创设请求，对原告不产生任何请求（抄 C9-7）；依 r.7 法院只能在被告与第三人之间下判，不能判第三方向原告赔偿（抄 C9-8、C9-6）；被告胜诉时，分担申索对原告也没有用（抄 C9-4）；原告即使胜诉，判决仅针对被告，被告无资力时可能一无所获（抄 C9-9）

**情形区分**：原告要直接赔偿；只为被告分担。下面范文按这些情形分段。

<!-- BEGIN:compiled C9 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0F.3 第三方通知、送达、directions与追偿（CO04-05-10；答题块原文，深查看该节）

**题面信号**：产品由一方出售、另一方检验或制造；原告想直接向被告所指的第三方追偿。

**给分句**
- C9-1　P should join T as an additional defendant if P wants judgment directly against T.
- C9-2　Plead the duty, breach and resulting loss attributable to T and address the joinder conditions under O.15.
- C9-3　D’s O.16 notice protects D’s own recourse.
- C9-4　If D defeats P’s claim, a contribution claim by D may achieve nothing for P, even if T’s testing was negligent.
- C9-5　At any stage the court may order any person who ought to have been joined as a party, or whose presence is necessary to determine all matters in dispute, to be added as a party (O.15 r.6(2)).
- C9-6　Third party proceedings exist only between the defendant and the third party; the court cannot give judgment for the plaintiff against a third party, so a plaintiff who wants relief against that person must join him as a defendant.
- C9-7　By O.16 r.1(3), T is treated as if he had been duly sued in the ordinary way by D, not by P; the notice creates a claim between D and T only, and none between P and T.
- C9-8　Under O.16 r.7 the court may give judgment only for D against T or for T against D, as the nature of the case may require; it cannot enter judgment for P against T.
- C9-9　Even if P succeeds, his judgment is against D alone; D's recovery from T belongs to D, and by r.7(2) execution cannot issue without leave until D has discharged his liability to P — if D is impecunious, P's victory may be empty.

**期限句**
- C9-T1　Master 期限表「Third Party Notice」行（期限表；算日按 Master「算日方法」八步）：依 O.16 r.1(2)，在 writ 案中，只有在送达 Defence 前发出 TPN，才可无须申请许可。是否需要许可以及送达要求应分别审查。TPN 使用 Form 20／21，并随附经调整的 Form 14。域内 AOS 期限通常为 14 日，且包括送达日；域外送达须另按 O.11 审查。

**常见错误**
- 第三方程序没有替原告提出请求。
- 如果被告不对原告承担责任，原告可能无法取得任何赔偿。
- 分担请求与全额弥偿请求必须分别证明。

**需索资料**（遇到「第三人责任路径／还需什么资料」类题目时，应逐项分析，并分别写出每种事实结果的法律后果）

- [原告对第三人有无独立诉因]：有 → 把第三人加为被告直接求判（抄 C9-1）；无 → 第三方程序只在被告与第三人间存在，原告不能借此直接取得判决（抄 C9-6）。
- [谁要取得判决] 原告有直接诉因时申请加入被告。被告追偿时先查 C4-17 的反申索条件，再按对象是否已在案选 r.8 或 r.1。
- [主案损害与第三人所致是否同一损害]：同一 → 可依 Cap.377 分担；不同 → 分担不成立。
- [弥偿权源] 查明合同、法例或其他弥偿依据。若无弥偿权，只有双方须对同一损害负责时才可请求法定分担。
- [第三人违约或疏忽的证据（检测报告、通讯记录）]：齐备 → 支持加入或发通知；缺 → 先取证再定路径。

**范文**

**【原告要直接赔偿】**

[受害人姓名] should join [拟加入的另一责任人] as an additional defendant and plead an independent cause of action concerning [导致损害的具体产品或服务]. A claim over by [主被告] protects [主被告], not [受害人姓名]. If [主被告] defeats the action, it may leave [受害人姓名] without recovery. Even if [受害人姓名] succeeds against [主被告], the judgment is against [主被告] alone; if [主被告] cannot pay, recovery under the notice belongs to [主被告], not to [受害人姓名].

**【只为被告分担】**

If only [主被告] seeks recourse against [拟加入的另一责任人] for the same loss, use O.16. There is no reason to manufacture a direct claim by [受害人姓名].



> **事实改变时**　If P has no independent right against T, do not plead D’s contractual right to indemnity as if it belonged to P.

**连带考点**：B4 · B5 · B8 · C4 · D1 · Master「算日方法」
<!-- END:compiled C9 -->

### C10 第三方通知后的程序

> **本块回答**　writ 案已表明拟抗辩且在送达 Defence 前发出第三方通知才免许可。送达及指示另算。

**判断次序**
- 被告已经送达抗辩书了吗？
 - 已送达 → 发第三方通知须申请许可；申请时须附证据，说明主诉讼、案件进度、被告申索的依据与范围、第三方名称和地址（抄 C10-1）；整段答案见下方范文「Defence 已送」
 - 未送达 → writ 案已表明拟抗辩且在送达 Defence 前发出通知才免许可（看 C4）；整段答案见下方范文「尚未送 Defence」
- 送达给第三方：通知、令状、已送达的诉状和认收表格（抄 C10-2）
- 第三方回应以后
 - 拟抗辩 → 被告以传票申请指示，送达所有其他当事人（抄 C10-3）；整段答案见下方范文「第三方已拟抗辩」
 - 被告不申请指示 → 第三方可在 7 日后申请指示或撤销通知（抄 C10-4）

**情形区分**：Defence 已送；尚未送 Defence；第三方已拟抗辩。下面范文按这些情形分段。

<!-- BEGIN:compiled C10 (来源：[CO04-05-10] Pleadings, Defence, Counterclaims and Third Party Proceedings.md 答题块，勿在此处修改) -->
**制度卡**：C 卡 · 0F.6 通知、送达、AOS与directions（CO04-05-10；答题块原文，深查看该节）

**题面信号**：被告已送 Defence，第三方是否须出庭，谁负责取得指示？

**给分句**
- C10-1　As D has already served its Defence, apply for leave with evidence of the main claim, the stage reached, the basis and extent of D’s claim and T’s name and address.
- C10-2　Serve T with the notice, writ, pleadings already served and acknowledgment form.
- C10-3　If T indicates an intention to defend, D must seek directions by summons served on all other parties.
- C10-4　In default T may apply after the seven-day interval for directions or to set the notice aside.

**常见错误**
- 第三方表示拟抗辩时，发出 notice 的被告应向所有其他方送达 summons 并申请 directions。
- 如果被告不采取上述行动，第三方可在表示拟抗辩起至少 7 日后申请指示或撤销通知。

**范文**

**【Defence 已送】**

As the Defence was served on [Defence 送达日], seek leave under O.16 r.2. The affidavit should identify [主申索内容], the present stage, the facts supporting recourse and [第三方姓名] of [地址].

**【尚未送 Defence】**

After giving notice of intention to defend in this writ action, D should issue the third party notice against [第三方姓名] before serving the Defence. Serve it with the writ, pleadings already served and acknowledgment form.

**【第三方已拟抗辩】**

On receipt of the indication dated [第三方表示抗辩日期], D should seek directions by summons served on all other parties. If D fails to do so, T may apply after the seven-day interval for directions or discharge.



> **事实改变时**　Apply for directions on the common question, whether T may defend P’s claim and when the claim over should be determined.

**连带考点**：B6 · B7 · C1 · C4 · J3
<!-- END:compiled C10 -->

## D　审讯前取得判决与中期付款

依据卡：CO06-09 · CO11

### D·0 主题规则总览（取自 D 卡，即 CO06-09）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **不规则撤销仍有剩余裁量**：缺席判决即使属不规则，法庭仍保留不予撤销的剩余裁量（residual discretion）；作答写 may，不写 as of right。讲义旧稿的相反表述已不适用，往届评分模板同样写 subject to residual discretion。依据案为 Po Kwong Marble Factory（2025 年 11 月课堂口述，案名未经判决原文核实）。展开见 0E。
- **第一问：为什么有 O.14 却不让它随时可用？** 原告若确无对手，"走过场"的 11 步程序（ pleadings→discovery→WS→CMC→PTR→trial）是纯浪费——"justice delayed is justice denied"；但反过来，不经审讯即终局判决是"最严重的后果"。制度折中是把入口钉在两件程序事实上（SoC 送达＋抗辩意向），把实体门槛交给"可信性"标准；排除类别（诽谤等有陪审团事实问题的案种）则直接关闸。
- **第二问：为什么标准是 believable 而不是 believed？** 若要求法官此时认定被告"将被相信"，等于用誓章作小型审讯——这正是 Ng Shou Chun 对 Murjani 被滥用所作的限制；但 believable 也不是"任说即过"——法院不搁置批判力，用同时期文件与内在可信性卡掉"老赖宪章"。
- **第三问：为什么 conditional leave 的条件是"付款入庭"？** 被告若只是"虚影"而非"不可信"，制度不想关死他，但要对原告被拖的风险定价——款项入庭把"拖"的现金流好处拿走（Man Earn 对拖延动机的描述），也给被告一个用钱自证抗辩诚意的机会。
- **第四问：为什么 O.29 不需要先定责任？** 因为中期付款是"账户上的"预付、可回吐（审讯结果逆转时须连息偿还——往届学生稿口径），风险结构天然保守（reasonable proportion 上限＋分担过失／抵销扣减＋PI 被告类别限制）。它不是低配版简易判决，而是风险定价完全不同的另一种工具。
- **核验时限届满（Prescribed Time）**：送达日后 **14 整天**（计送达当日，O.12 r.5）。

### D1 未认收与不拟抗辩

> **本块回答**：被告不认收或表明不抗辩时，原告能否直接取得缺席判决、需要什么文件。先查登记处，再按所需文件清单逐项备齐；判决形态按定额、未定额或混合分别选择。问最早入判日的，先按 B4 定送达日、B7 定认收期限、B8 数日。

**判断次序**
- 先算最早可以入判的日期：送达日看 B4（送达方式是否有效看 B2、B3、B5），认收期限看 B7，日期怎么数看 B8；送达无效的不能入判，已经入判的看 D3
- 被告在认收期限内做了什么？
 - 没有认收 → 期限届满后，申索属 O.13 范围的，原告可作为权利入判（抄 D1-13）
 - 先查登记处确认没有拟抗辩通知，并证明已妥为送达（抄 D1-1）；写明期限在哪天届满（抄 D1-2）；订明期限的含义见 D1-14
 - 入判范围：定额申索、未定额损害赔偿、交还货物、收回土地或这些的组合（抄 D1-9）；定额部分作最终判决，未定额部分作待评估的中间判决（抄 D1-3）；其他济助送达诉状后依 r.6 处理（抄 D1-4）
 - 送达后一年未采取任何步骤 → 入判前要先给一个月的通知（抄 D1-15）
 - 整段答案见下方范文「无人认收且查档仍无抗辩通知」
 - 认收并表明不打算抗辩 → 原告可以入判（看 D1-14 的订明期限）
 - 被告承认责任、只想省讼费 → 应认收并表明不抗辩（抄 D1-11）；只有需要分期付款时才用 O.13A 的 Form 16（抄 D1-10，详见 D4）
 - 整段答案见下方范文「及时明示不抗辩」
- 证明送达：可以用被告的认收书、送达誓章，或被告律师在令状上的背书（抄 D1-8）
 - 邮寄或投信箱送达的，誓章要说明原告认为令状会在 7 日内送到被告手上（抄 D1-6），邮件没有被退回（抄 D1-7）；这个看法不合理的，法院可拒绝入判（抄 D1-12）
- 入判前核对：承认表格和利息计算（抄 D1-5）；选用哪一句救济，见下方范文「选适用的救济句」

**情形区分**：无人认收且查档仍无抗辩通知；及时明示不抗辩；选适用的救济句。下面范文按这些情形分段。

<!-- BEGIN:compiled D1 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0C.1 原告依 O.13 申请默认判决（CO06-09；答题块原文，深查看该节）

**所需文件**（「申请缺席判决需要什么文件」题逐份列，每份说明作用；漏一份即属程序缺陷）

1. **入判传票**：按申索类别写明判决形态——定额申索作 final judgment，未定额损害赔偿作 interlocutory judgment（damages to be assessed），附承认表格核对和利息计算。
2. **送达证明**（三选一）：被告的认收书／送达誓章／被告律师在令状上的背书。邮寄或投信箱送达的，送达誓章必须载明「原告认为令状会在 7 日内为被告知悉」的意见，并述明邮件没有退回；缺此意见或已退件的，法院可拒绝入判。
3. **O.13A 自认表格送达证明**：按 PD 24.1 第 8 段，誓章须证明相关 O.13A 表格已随令状及认收书一并送达。
4. **登记处查档**：确认认收期限届满且无拟抗辩通知；写明期限届满日。
5. **收回土地案件另附**：律师证明书或誓章，声明本诉讼不含 O.88 抵押收楼救济；对所有被告取得判决前不得对单一被告执行。
6. 送达后逾一年未采取任何步骤的：入判前须先向被告发出一个月的通知。

**程序步骤框架**

【无认收：O.13 入判步骤】

> (1) Search the Registry and confirm that no notice of intention to defend has been filed and that the prescribed time for acknowledging service expired on [届满日]. (2) Prove service by [the acknowledgement of service／the affidavit of service／the endorsement of the defendant's solicitors on the writ]; where service was by post or letterbox, the affidavit states the plaintiff's belief that the writ would come to the defendant's knowledge within 7 days and that it was not returned, and deposes that the O.13A forms were served with the writ (PD 24.1 para 8). (3) File the request for judgment: final judgment for the liquidated sum of HK$[金额] with interest and costs; interlocutory judgment with damages to be assessed for the unliquidated part. (4) For possession of land, produce the solicitor's certificate that no O.88 relief is claimed.

**题面信号**：被告收到令状后沉默，或交回不拟抗辩的 AOS。

**给分句**
*答题主线*
- D1-1　P may enter judgment under O.13 only after checking the registry for a notice of intention to defend and proving due service under r.7.
- D1-2　The prescribed time expired on [date] under r.6A.
- D1-3　Enter final judgment for [liquidated demand] and interlocutory judgment for damages to be assessed for [unquantified loss].
- D1-4　Deal with any other relief under r.6 after serving the pleading as required.
- D1-5　Check the accompanying admission forms and the computation of interest before entry.
*规则与依据*
- D1-6　Where the writ was served by post or insertion through the letter box, the affidavit must state the plaintiff’s opinion that it would have come to the defendant’s knowledge within seven days (O.13 r.7).
- D1-7　Where service was by post, the affidavit or affirmation of service must also state that the letter has not been returned undelivered (O.10 r.1(3)(b)).
- D1-8　Under O.13 r.7, service may be shown by the defendant’s acknowledgment of service, an affidavit proving due service, or a writ endorsed by the defendant’s solicitor confirming service.
*条件与测试*
- D1-9　Default judgment in default of acknowledgment is available only for liquidated claims, unliquidated damages, detention of goods, recovery of land, or a mixture of those claims (O.13 rr.1–5).
- D1-10　Use O.13A (Form 16) only where the defendant needs time to pay or wishes to propose instalments; a past marking scheme treated an O.13A admission as the wrong answer where the defendant simply did not intend to contest.
*例外*
- D1-11　A defendant who accepts the claim and does not wish to incur the costs of a defence should acknowledge service and indicate in the acknowledgment that it does not intend to contest the proceedings; O.13A is not available once the defendant has indicated in the acknowledgment that it does not intend to defend.
*后果*
- D1-12　If the court considers the plaintiff’s opinion about notice within seven days unreasonable, it may hold service improper and refuse default judgment (Law Kwok Hung v Tse Ping Man).
*期限与程序*
- D1-13　If the defendant fails to acknowledge service within 14 days after service, the plaintiff may enter default judgment as of right where the claim falls within O.13.
- D1-14　The prescribed time under O.13 is the time limited for acknowledgment of service or, if the defendant returns an acknowledgment stating no intention to contest, the date it is received at the Registry (O.13 r.6A).
- D1-15　If a year has elapsed since service of the writ and the plaintiff has taken no step, a month’s notice of intention to proceed must be given before signing default judgment (O.3 r.6).

**常见错误**
- 定额债入 final，未定额损害先取 interlocutory 再 O.37。
- 混合请求逐项查 r.5，其他救济转 r.6，不能由登记处直接给禁令。

**范文**

**【无人认收且查档仍无抗辩通知】**

Once due service is proved under O.13 r.7, P can enter judgment after the prescribed time expired on [AOS 届满日]. The registry check confirms [拟抗辩通知是否缺失].

**【及时明示不抗辩】**

The registry received D’s acknowledgment declining to contest on [收到明确不抗辩通知日]. That is the prescribed date under O.13 r.6A. P does not have to await [AOS 届满日].

**【选适用的救济句】**

Enter final judgment for the liquidated HK$[定额本金]. For [未定额损失项目], seek interlocutory judgment with damages to be assessed under O.37.




> **事实改变时**　If D filed a late acknowledgment indicating an intention to defend before entry, check the live Defence position instead of treating the original silence as continuing.

**连带考点**：A1 · A5 · B2 · B4 · B5 · B8 · B9 · C9 · D2 · D3 · D4 · D6 · G1 · J7 · Master「算日方法」
<!-- END:compiled D1 -->

### D2 未交 Defence

> **本块回答**：被告认了收却逾期不交抗辩书时，原告如何依 O.19 入判。多数情形须先发两个完整日的书面通知；法院已定或已延期限、被告无律师又无本地地址的例外。抗辩期限先看 B7、C1，日期怎么数看 B8。

**判断次序**
- 先算抗辩期限：认收期限看 B7，抗辩书的期限看 C1，两个完整日怎么数看 B8
- 被告已认收并表明拟抗辩，但逾期没有交抗辩书吗？
 - 是 → 依 O.19 入判（抄 D2-R1）；入判前再确认抗辩书仍未送达（抄 D2-3）
- 入判前要不要先发两个完整日的书面通知？
 - 一般要 → 送达给被告的记录律师或被告，至少隔两个完整日，并提交送达誓章（抄 D2-1）；整段答案见下方范文「通常须预告」
 - 不要的情形：法院已定出或延长抗辩期限，或者被告没有律师、也没有香港送达地址（抄 D2-2、D2-8）；整段答案见下方范文「法院已定或已延抗辩期限」或「既无律师也无本地送达地址」
- 申索属于哪一类？
 - 属 O.19 rr.2–5 所列 → 每项申索可入相应的判决（抄 D2-4）
 - 不属 → 要以传票加誓章向法院申请判决（抄 D2-5）；还要证明已妥为送达令状（抄 D2-6）；实务上可用一份誓章交代送达至聆讯的每一步（抄 D2-7）

**情形区分**：通常须预告；法院已定或已延抗辩期限；既无律师也无本地送达地址。下面范文按这些情形分段。

<!-- BEGIN:compiled D2 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0C.2 原告依 O.19 申请默认判决（CO06-09；答题块原文，深查看该节）

**题面信号**：有拟抗辩 AOS，后来逾期，或原告没有回应反申索。

**给分句**
- D2-1　Serve written notice of intention to enter judgment on [solicitor of record or D], allow at least two clear days and file an affidavit of service.
- D2-2　Check r.8A(2) for a court order prescribing or extending time or an unrepresented party with no local service address.
- D2-3　Recheck that the pleading remains outstanding before entry.
- D2-4　Where the writ contains two or more claims within O.19 rr.2–5 and no other claim, the plaintiff may enter the judgment appropriate to each claim (O.19 r.6).
- D2-5　For a claim outside O.19 rr.2–5, the plaintiff must apply to the court for judgment by summons supported by affidavit (O.19 r.7).
- D2-6　For an O.19 application, the plaintiff must also prove due service of the writ so that the court is satisfied the proceedings were properly brought to the defendant’s attention.
- D2-7　In practice, the plaintiff may file an affidavit covering every step taken from service of the writ to the hearing so that the court has the full picture before entering default judgment.
- D2-8　The two-clear-day notice is not required where the defendant failed to give notice of intention to defend or is unrepresented and has no Hong Kong address for service (O.19 r.8A(2)).

**后果句**
- D2-R1　Use O.19 because D indicated an intention to defend but failed to serve a Defence by [date].

**期限句**
- D2-T1　after such acknowledgment of service or counterclaim has been filed, and not less than 2 clear days before entering judgment, the party intending to enter judgment has served notice in writing of his intention to do so on the party against whom judgment is sought or, if that party is legally represented, on his solicitor; 　Master 期限表「O.13／19 default」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- r.8A(2) 明文例外是法院已命令指定或延长有关抗辩期限，或无记录律师且没有提供境内送达地址。
- 未认收通常另走 O.13。

**范文**

**【通常须预告】**

D indicated an intention to defend on [拟抗辩通知日] but failed to serve a Defence by [Defence 届满日]. Under O.19 r.8A serve written notice on [记录律师或本人姓名]. Service on [书面通知送达日] permits entry no earlier than [留足两个净日后可入判日]. File an affidavit of service and check again before entry.

**【法院已定或已延抗辩期限】**

The court itself prescribed or extended the defence deadline to [Defence 届满日]. The notice requirement is displaced by r.8A(2)(a), but P must still establish default.

**【既无律师也无本地送达地址】**

The two conditions in r.8A(2)(b) are met. D has neither a solicitor of record nor a local address for service.




> **事实改变时**　Do not confuse a letter threatening proceedings before issue with the written notice required after notice of intention to defend.

**连带考点**：B8 · D1 · D3 · Master「算日方法」
<!-- END:compiled D2 -->

### D3 撤销缺席判决

> **本块回答**：被告申请撤销缺席判决能否成功。先查判决是否不规则——期限未到即入判、送达无效等，不规则则可按权利撤销；规则的判决看抗辩实质与迟延解释。

**判断次序**
- 这个缺席判决的程序有没有问题？以下任何一项成立，就是有问题（不规则判决）：
 - 入判时，被告认收或交抗辩书的期限其实还没到（认收期限看 B7，抗辩期限看 C1）
 - 令状没有有效送达（判断标准抄 D3-10、D3-11）；各种送达方式是否有效看 B2、B3、B5，送达不当的后果看 B9
 - 原告入判前，没有按 O.19 提前两个完整日书面通知被告（规则看 D2）
 - 入判申请虽在认收期限后提出，但盖印前被告已经认收（抄 D3-8）
- 程序有问题（不规则判决）
 - 先下结论：抄 D3-1，把方括号换成上面缺的那一项
 - 再写那一项的规则（见上一层括号内的句号）
 - 后果：法院按权利撤销，不审查被告有没有抗辩理由（抄 D3-6）
 - 但法院保留少量裁量权，情况特殊时可以拒绝撤销或附加条件（抄 D3-7）
 - 整段答案见下方范文「判决早于截止日」或「O.19 漏必要预告」
- 程序没有问题（规则判决）
 - 先下结论：被告有真实的抗辩，抄 D3-2，把方括号换成支持抗辩的文件和争点
 - 规则：法院自行决定，主要看有没有真实抗辩，也看迟延原因（抄 D3-13、D3-12）
 - 被告要做的：附上抗辩书草稿、解释迟延（抄 D3-3），并愿意付讼费（抄 D3-4）
 - 整段答案见下方范文「规则入判」
- 两种情况都要写
 - 马上申请暂停执行判决（抄 D3-R1）
 - 讼费由谁付：不规则判决通常原告付，规则判决通常被告付（抄 D3-14）
 - 附加条件：原告可以要求（抄 D3-5），法院可以施加（抄 D3-9）

**情形区分**：判决早于截止日；O.19 漏必要预告；规则入判。下面范文按这些情形分段。

<!-- BEGIN:compiled D3 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0E.2 被告申请撤销默认判决（CO06-09；答题块原文，深查看该节）

**题面信号**：法院已入判，被告称从未收件、时间未到或有真实抗辩。

**给分句**
*答题主线*
- D3-1　Entry was irregular because [mandatory prerequisite] was missing.
- D3-2　Alternatively, [record] gives D a real prospect of defending [issue].
- D3-3　Exhibit the draft Defence and explain both the original default and every material period since discovery.
- D3-4　Offer prompt service and the costs thrown away.
- D3-5　P may seek conditions to address demonstrated prejudice.
*规则与依据*
- D3-6　An irregular judgment may be set aside ex debito justitiae (as of right) without considering the merits of the defence (Po Kwong Marble Factory v Wah Yee Decoration).
- D3-7　The court nevertheless retains a residual discretion to decline to set aside an irregular judgment, or to impose terms, where the circumstances call for it (Po Kwong Marble; Russell Peter Brown v Lehman; Seres Properties v Lee Hock Pun [2025] HKCFI 5750).
- D3-8　A default judgment applied for after expiry of the acknowledgment period but sealed after the defendant had actually acknowledged service may be set aside (Kwan Tat Chung v Ho Cheuk Kwan).
- D3-9　The court may set aside a default judgment on such terms as it thinks just (O.13 r.9; O.19 r.9).
*条件与测试*
- D3-10　The test for regularity of service is whether the writ was brought to the defendant’s notice, not merely whether it was delivered to the usual or last known address (Chu Kam Lun v Yap Lisa Susanto).
- D3-11　The court will usually accept a defendant’s convincing evidence that it did not know of the writ unless that assertion is not credible (BOC(HK) Ltd v Cheung King Fung).
- D3-12　In deciding whether to set aside a regular judgment, the court considers the nature of and reasons for default, the defendant’s conduct and delay, and any prejudice to third parties (Wong Pak v Ng Po Chui).
- D3-13　The most important consideration is whether the defendant shows a potential defence with a real prospect of success or some degree of conviction, not merely an arguable defence (Young Bing Ching v Chow Yung Fong).
*后果*
- D3-14　Where an irregular default judgment is set aside, the plaintiff ordinarily pays the defendant’s costs; where a regular default judgment is set aside, the defendant ordinarily pays the plaintiff’s costs of obtaining and setting it aside.

**后果句**
- D3-R1　Apply immediately by summons for a stay and to set aside under [O.13 r.9 or O.19 r.9].

**常见错误**
- 立即求 stay。
- 交原始信件、拟抗辩及宣誓时间表，解释违约和知情至申请两个期间。
- 原告以拖延、证据流失、空泛否认回应。

**范文**

**【判决早于截止日】**

The judgment of [入判日] was premature. D had until [真正截止日]. Seek a stay and setting aside as of right by summons with the service evidence.

**【O.19 漏必要预告】**

No r.8A exception applies. P entered judgment without the required written notice and proof. D should seek to set it aside under O.19 r.9.

**【规则入判】**

Apply promptly under the applicable setting-aside rule. D learned of judgment on [何时得知判决] and applied on [申请日]. The entry “[文件中反驳欠款或责任的原话]” in [同期文件及日期] contradicts P’s case and gives D a real prospect of defending it. Exhibit the draft Defence, explain both periods of delay and offer costs thrown away.




> **事实改变时**　If service was regular, an affidavit saying only that D was busy will not demonstrate a defence. Identify the disputed transaction and exhibit the contemporary record.

**连带考点**：B2 · B4 · B9 · D1 · D2 · J7 · L6 · M4 · M5
<!-- END:compiled D3 -->

### D4 正式承认与分期

> **本块回答**：被告用 Form 16 系列承认债务时的程序效果。定额用 Form 16、未定额用 Form 16C；可附分期建议，原告可接受金额而反对分期条款。

**判断次序**
- 被告用哪一种表格承认？
 - 定额申索 → Form 16；未定额申索 → Form 16C，可只承认责任，也可承认责任并提出赔偿金额（抄 D4-5、D4-6）
 - 表格要列出财务状况；要求分期的，写明时间、金额和理由（抄 D4-7）
 - 什么时候承认：在抗辩期限前；逾期但原告还没有取得缺席判决的，仍可承认（抄 D4-8）
- 原告收到承认后怎样回应？14 日内回应，否则诉讼暂停（抄 D4-R1）
 - 先写结论：被告已承认什么（抄 D4-1）；按情形选表格：全部债务 16A、部分 16B、只认责任 16D、接受报价 16E（抄 D4-2）
 - 全部或部分承认定额申索 → 接受部分承认作全数清偿的，诉讼结束；不接受的，诉讼作为有抗辩的案件继续（抄 D4-10）；不同意金额的，明确说明并保留余额（抄 D4-4）；整段答案见下方范文「定额全认或部分」
 - 只承认未定额申索的责任 → 入责任判决，损害赔偿另行评估（抄 D4-11）；整段答案见下方范文「仅认未定额责任」
 - 承认责任并报价或要求分期 → 原告接受报价的，按承认或报价的金额入判（抄 D4-12）；只争付款条件的，由法院按财务证据决定（抄 D4-3）；整段答案见下方范文「认责兼报价或分期」
- 判决后
 - 没有定付款日期或分期 → 判决债务和讼费须即时支付（抄 D4-9）
 - 命令或同意分期 → 被告遵守期间暂缓执行（抄 D4-13）

**情形区分**：定额全认或部分；仅认未定额责任；认责兼报价或分期。下面范文按这些情形分段。

<!-- BEGIN:compiled D4 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0D.1 被告依 O.13A 自认与分期偿付申请（CO06-09；答题块原文，深查看该节）

**题面信号**：纯金钱案：被告承认欠款但需分期（被告以 Form 16 或 16C 承认），或原告收到 Form 16、16C 后要回应。

**给分句**
*答题主线*
- D4-1　D has admitted [sum or liability] under O.13A.
- D4-2　Use [16A for the whole debt, 16B for part, 16D for liability alone or 16E for an offered sum].
- D4-3　If the dispute concerns payment terms, seek determination on the financial evidence under r.9.
- D4-4　If P disputes the amount offered in full satisfaction, say so expressly and preserve the disputed balance.
*规则与依据*
- D4-5　In an unliquidated claim Form 16C is used either to admit liability only (O.13A r.6) or to admit liability and offer a stated sum in satisfaction (O.13A r.7); in the second case the plaintiff may accept the sum, or reject it and request judgment on liability with damages to be assessed, by Form 16E.
- D4-6　A defendant who admits a money claim files an admission in Form 16 (liquidated claim) or Form 16C (unliquidated claim) in the Registry and serves a copy of the admission on the plaintiff (O.13A r.4(2)).
- D4-7　On either form the defendant must set out his financial position and, if proposing instalments, the exact time and rate of payment and the reason why he can only pay by instalments (O.13A r.9).
- D4-8　The admission should be made by the deadline for filing the Defence (O.13A r.3(1)(a)), but it may still be made later so long as the plaintiff has not obtained default judgment (O.13A r.3(2)(a)).
*后果*
- D4-9　If no date or instalment arrangement is specified, the judgment debt and costs are payable immediately (O.13A r.4(7)).
- D4-10　If the plaintiff does not accept a part admission in satisfaction of the whole claim, the action proceeds as a defended claim.
- D4-11　After acceptance of an admission of liability for the whole unliquidated claim, judgment on liability is entered with damages to be assessed (O.13A rr.6(5)–(6)).
- D4-12　Where the plaintiff accepts the defendant’s offered sum, the court enters judgment for the amount admitted or offered upon the plaintiff’s request (O.13A rr.7(7)–(8)).
- D4-13　Where payment by the proposed date or instalments is ordered or agreed, execution is stayed while the defendant complies with those terms (O.13A r.9(7)).

**后果句**
- D4-R1　Respond within 14 days of receipt or the action will be stayed until the response is filed.

**期限句**
- D4-T1　Master 期限表「O.13A admission」行（期限表；算日按 Master「算日方法」八步）：O.13A rr.3–7：通常 Defence 期限内承认；原告收到后通常 14 日回应 入判前的晚承认仍可核 r.3；OS 查回复誓章；区分 Form 16A／B／D／E

**常见错误**
- 逾期会 stay 至回应。
- 部分款是否作全案清偿与是否接受还款期是两个问题。
- 要求入息负债资料。
- 违一期查 r.9(8)。

**需索资料**（「承认、分期／还需什么资料」题逐项写，每项给两种结果）

- [被告承认的范围]：全部 → Form 16A；部分 → 16B，原告可拒绝接受为全部清偿（抄 D4-10）；仅责任 → Form 16C，量子留评估（抄 D4-5）。
- [被告的财务状况证明]：求分期必须开列财务状况、每期金额、时间与理由（抄 D4-7）；无 → 分期无从主张，判即时支付（抄 D4-9）。
- [原告是否接受报价为全部清偿]：接受 → 按报价入判（抄 D4-12）；不接受 → 明确声明并保留争议部分继续诉讼（抄 D4-4、D4-10）。
- [原告回复期限]：收到承认后 14 日内回复；不回复 → 程序暂缓至回复为止（抄 D4-R1）。
- [被告是否只想谈金额不认责任]：是 → 不应以表格报价，表格报价本身构成责任承认；改用其他谈判路径。

**范文**

**【定额全认或部分】**

For the [索款是否已算定] demand D admitted HK$[承认额] on Form 16. Having received it on [原告收表日期], P should respond by [收后14日]. Use Form 16A for full admission or Form 16B for part. Otherwise proceedings are stayed pending response.

**【仅认未定额责任】**

Request judgment for damages to be assessed on Form 16D following the Form 16C admission of liability.

**【认责兼报价或分期】**

Use Form 16E to respond to the proposed satisfaction figure. If the dispute is only over instalments of [分期额及频次], put D’s financial evidence before the court under O.13A r.9.




> **事实改变时**　If D wishes to negotiate quantum without admitting liability, do not offer a figure by a form that also admits liability.

**连带考点**：A1 · A5 · B8 · D1 · D6 · D9 · F1 · F11 · M1 · Master「算日方法」
<!-- END:compiled D4 -->

### D5 承认事实直接入判

> **本块回答**：被告在函件或会议中承认了关键事实，原告能否不等审讯直接入判。明确无保留的承认可依 O.27 r.3 入判；只承认部分事实或保密议和中的表述不算。

**判断次序**
- 被告在哪里、用什么方式承认了事实？
 - 公开的函件、诉状或会议中明确承认欠款 → 依 O.27 r.3 申请就承认部分入判（抄 D5-1）；引用原话并说明它无保留地确立了关键事实（抄 D5-2）；不必等其他争议决定（抄 D5-3）；整段答案见下方范文「明确认债」
 - 只承认部分事实（例如只承认收货）→ 不等于承认价款，也不放弃已陈述的抵销（抄 D5-4）；整段答案见下方范文「仅认事实」
 - 在保密的和解谈判中承认 → 不能作为公开承认使用（抄 D5-R1）；整段答案见下方范文「仅属保密议和」

**情形区分**：明确认债；仅认事实；仅属保密议和。下面范文按这些情形分段。

<!-- BEGIN:compiled D5 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0D.1 被告依 O.13A 自认与分期偿付申请（CO06-09；答题块原文，深查看该节）

**题面信号**：电邮、诉状或公开会议中承认决定性事实，未填 O.13A。

**给分句**
- D5-1　Apply under O.27 r.3 for judgment limited to [admitted relief].
- D5-2　D’s open statement that “[words]” establishes [essential facts] without qualification.
- D5-3　The court need not wait for determination of the remaining issues.
- D5-4　If the statement only acknowledges delivery, it does not admit the agreed price or waive the pleaded set-off.

**后果句**
- D5-R1　A protected settlement concession cannot be used as an open admission.

**常见错误**
- 确认是否 WP、带条件、只认交货而不认欠款。
- 承认可分时限于无争议部分，余下审理。

**范文**

**【明确认债】**

The open statement “[准确原句]” admits liability for HK$[承认所指金额] without qualification. Seek judgment for that amount under O.27 r.3 now, leaving [仍争议的交易或项目] for trial.

**【仅认事实】**

The words “[准确原句]” acknowledge performance of one step only. They leave [仍争议的交易或项目] unresolved and do not establish entitlement to judgment.

**【仅属保密议和】**

This was a conditional concession during genuine compromise negotiations. It cannot be used as an open admission of liability.




> **事实改变时**　Read the whole communication. An offer conditional on a full release may not contain the unqualified admission needed for judgment.

**连带考点**：D6 · D8
<!-- END:compiled D5 -->

### D6 简易判决入口

> **本块回答**：原告能否用 O.14 简易判决跳过审讯。已送申索陈述书且被告表明拟抗辩是入场前提；诽谤等类别排除在外；用答题框架组织「能否＋取决于什么」的答案。

**判断次序**
- 能不能用 O.14 申请简易判决？
 - 前提：已送达申索陈述书，被告已发出拟抗辩通知（抄 D6-1）；认收书表明不抗辩的，不能用 O.14（抄 D6-R2）
 - 诽谤、恶意检控、非法禁锢等申索不能用 O.14（抄 D6-9）；整段答案见下方范文「诽谤」；只陈述了欺诈，本身不排除这个程序（抄 D6-R1）
 - 原告明知被告有可争辩的抗辩、应获无条件许可，就不能诚实地说相信没有抗辩（抄 D6-7）；只为逼被告披露抗辩而申请，属滥用程序（抄 D6-14）
 - 整段答案见下方范文「符合 O.14」；被告没有发出拟抗辩通知的，见下方范文「无拟抗辩通知」
- 怎样申请？
 - 传票加誓章：核实交易、履约和欠款，并声明相信没有抗辩（抄 D6-2）；誓章由原告或获授权的人作出，并写明获授权（抄 D6-6）；写明信息来源和相信的依据，否则申请可能有缺陷（抄 D6-11）
 - 传票、誓章和证物在回讯日前至少 10 个完整日送达，完整日怎么数看 B8（抄 D6-3）
 - 只有责任清楚的 → 申请责任判决，损害赔偿另行评估（抄 D6-4）；就反申索申请简易判决，要先送达反申索（抄 D6-8）
- 结果
 - 被告到聆讯时仍未提交证据 → 聆案官可以入判，除非原告的案有缺陷（抄 D6-10）；被告迟交誓章，通常会被反对（抄 D6-12）
 - 原告不符合 O.14 的范围或程序 → 传票会被驳回（抄 D6-13）；明知被告应获无条件许可仍申请的，可被即时判付讼费（抄 D6-15）
 - 讼费：入判的，判原告讼费；驳回的，判被告讼费（抄 D6-5）
- 被告怎样反对，看 D7

**情形区分**：符合 O.14；无拟抗辩通知；诽谤。下面范文按这些情形分段。

<!-- BEGIN:compiled D6 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0F.5 准入（CO06-09；答题块原文，深查看该节）

**答题框架**

【能否申请简易判决＋取决于哪些事实】

> [Plaintiff] may apply for summary judgment under O.14: the statement of claim has been served and the defendant has given notice of intention to defend. The summons is supported by an affidavit verifying the transaction, performance and non-payment, deposing the source and grounds of the deponent's belief that there is no defence, and made by the plaintiff or a person authorised on his behalf; the summons, affidavit and exhibits must be served at least 10 clear days before the return day. Whether judgment follows depends on: (1) whether the defence discloses a triable issue — bare assertions without exhibits carry little weight; (2) whether the plaintiff honestly believes there is no defence — if the plaintiff knows of an arguable defence, the application is an abuse and may attract immediate costs; (3) if the claim is for defamation, malicious prosecution or false imprisonment, O.14 is not available at all. Even a successful defendant may be granted leave to defend conditionally, e.g. on payment into court. Further instructions needed: [the defence pleaded and its evidence]; [the exhibits available to verify the claim]; [the deponent's authority].

【被告方：改善反对誓章】

> The opposing affidavit should exhibit the documents relied on rather than assert conclusions: hearsay statements of what tests or third parties showed, without exhibits or first-hand evidence, carry little weight at the substantive hearing. [Defendant] should obtain and exhibit [测试报告／合约／往来信件], and have the deponent state facts within his own knowledge or properly attribute hearsay with its source.

**题面信号**：已经认收，欠款有签收记录，对方只称稍后再解释。

**给分句**
*答题主线*
- D6-1　P can seek summary judgment under O.14 after serving the Statement of Claim and receiving notice of intention to defend.
- D6-2　Verify [transaction, performance and outstanding amount] by affidavit and state the belief that there is no defence to [claim or part].
- D6-3　Serve the summons, affidavit and exhibits at least ten clear days before the return day.
- D6-4　If liability alone is clear, seek judgment with damages to be assessed.
*规则与依据*
- D6-5　On an O.14 application the usual order is judgment for the plaintiff with costs where judgment is entered, and costs to the defendant where the application is dismissed.
*条件与测试*
- D6-6　The supporting affidavit must be made by the plaintiff or a duly authorised person and must itself state that the deponent is authorised to make it.
- D6-7　A plaintiff who knows that the defendant has an arguable defence entitling it to unconditional leave cannot honestly state a belief that there is no defence.
- D6-8　The defendant must serve the counterclaim before seeking summary judgment on it (O.14 r.5).
*例外*
- D6-9　An action including a claim for libel, slander, malicious prosecution, false imprisonment or seduction is excluded from O.14 (O.14 r.1(2)(a)).
*后果*
- D6-10　If the defendant files no evidence by the callover hearing, the Master may enter judgment for the plaintiff unless the plaintiff’s case is defective.
- D6-11　Failure to state the sources and grounds of information or belief may make the summary judgment application defective.
- D6-12　Late filing of an affirmation in a summary judgment application will normally be contentious because adjournments of substantive hearings are to be avoided (Dutfield International Group Co Ltd v Nine Dragon Investment Ltd).
- D6-13　If the plaintiff fails to satisfy the scope or procedural requirements of O.14, the summons will be dismissed, although defects may sometimes be cured by a later affirmation (Hongkong Chinese Bank Ltd v Delon Photo & Hi-Fi Centre Ltd).
- D6-14　It is an abuse to apply for summary judgment knowing the application has no chance of success merely to compel disclosure of the defence (M Pocock v ADAC).
- D6-15　If the case is outside O.14 or the plaintiff knew the defendant was entitled to unconditional leave, the court may dismiss the application with costs payable forthwith (O.14 r.7).

**后果句**
- D6-R1　The pleaded fraud does not itself exclude the procedure.
- D6-R2　If the acknowledgment states no intention to defend, O.14 r.1(1) is unavailable.

**期限句**
- D6-T1　Master 期限表「O.14 summary judgment」行（期限表；算日按 Master「算日方法」八步）：O.14 r.2(3)：return day 前 ≥10 clear days 两端排除；10 日间的周末或公假一般仍计；反对材料按方向，课堂例 callover 前约 3 日

**常见错误**
- 原告先以有权作证者核实申索及无抗辩信念。
- O.14 r.2(3) 聆讯前至少 10 clear days 送 summons、affidavit 及附件。

**需索资料**（简易判决题逐项写，每项给两种结果）

- [被告抗辩书的内容与证物]：有具体事实加证物支持 → 有可审争议，简易判决难成；空泛断言无证物 → 支持入判。
- [申索性质]：诽谤、恶意检控、非法禁锢 → O.14 不可用；普通债务或违约 → 可用。
- [原告是否明知有可争辩抗辩]：明知仍申请 → 滥用程序兼付讼费；确实相信无抗辩 → 程序正当。
- [责任与数额是否同样清楚]：只责任清楚 → 先入责任判决， damages to be assessed；两者皆清 → 最终判决。
- [被告付款能力]（关乎 conditional leave）：能缴款 → 法院可能附条件许可抗辩；无力缴付且有证据 → 有条件许可等同剥夺抗辩，可反对。

**范文**

**【符合 O.14】**

Following service of the claim on [SoC 送达日] and notice of intention to defend on [拟抗辩通知日], P may apply under O.14 r.1(1) for HK$[所求判额]. Have [证人职务和姓名] verify performance and the outstanding balance and state the belief that there is no defence. Serve the summons, affidavit and exhibits by [最后送传票日], ten clear days before the return day.

**【无拟抗辩通知】**

O.14 r.1(1) is unavailable because D has not indicated an intention to defend. Check O.13 instead.

**【诽谤】**

O.14 r.1(2) excludes libel and slander. A weak defence cannot overcome that exclusion.




> **事实改变时**　Do not start with the apparent weakness of the Defence if the claim is for libel or slander. O.14 r.1(2) excludes it.

**连带考点**：A1 · A5 · B8 · D1 · D4 · D5 · D7 · D8 · D10 · G8 · H4 · H6 · H8 · M1 · M2 · Master「算日方法」
<!-- END:compiled D6 -->

### D7 抵御 O.14

> **本块回答**：被告面对简易判决申请时怎样取得许可抗辩。举证责任在被告，须显示有真实的须审讯争议；证据冲突须靠盘问解决的给无条件许可，弱抗辩可附条件。

**判断次序**
- 被告能不能取得许可抗辩？举证责任在被告：要显示有须审讯的争议，有真实的抗辩和合理的成立可能（抄 D7-9、D7-12、D7-11）
 - 证据有实质冲突、要靠盘问解决 → 无条件许可抗辩（抄 D7-1、D7-2、D7-3）；整段答案见下方范文「须审讯」
 - 看的是抗辩可不可信，不是最终会不会被相信（抄 D7-13）；可信与否以无争议的背景事实衡量（抄 D7-14）；对原告案的怀疑必须是实质的（抄 D7-15）
 - 抗辩含糊、证据薄弱 → 法院可附加被告能做到的条件（抄 D7-4）；不能做到的条件，看 D10
 - 只争部分金额 → 就清楚的部分入判；整段答案见下方范文「只争部分」
 - 只有独立的反申索、没有抗辩 → 就清楚的部分入判，考虑暂缓执行至反申索决定（抄 D7-R1）；整段答案见下方范文「只有独立反诉」
- 抗辩的类型
 - 口头附带协议改变书面合同 → 被告要严格证明（抄 D7-5）；条款太含糊的可不予执行（抄 D7-6）
 - 以欺诈作抗辩 → 要提出足够明确的欺诈事实（抄 D7-10）
- 被告的誓章要怎样写？
 - 要就整个申索或部分申索提出具体细节，笼统否认不够（抄 D7-7）；传闻可以，但要写明来源和依据（抄 D7-8）
 - 依赖的文件要作为证物出示（抄 D7-16）；证据在重要方面不可信的，就没有真实抗辩（抄 D7-17）
- 讼费：给予有条件或无条件许可的，通常是 costs in the cause（抄 D7-18）

**情形区分**：须审讯；只争部分；只有独立反诉。下面范文按这些情形分段。

<!-- BEGIN:compiled D7 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0F.15 Triable Issue 与举证责任的分配（CO06-09；答题块原文，深查看该节）

**题面信号**：被告提出口头变更、证人矛盾、可疑抗辩或独立反申索。

**给分句**
*答题主线*
- D7-1　D should have unconditional leave to defend.
- D7-2　[D’s contemporaneous document] supports [D’s version] and conflicts with [P’s evidence].
- D7-3　Where the affidavit evidence conflicts on a material fact, the conflict should be resolved by cross-examination at trial, not by a mini-trial on affidavits.
- D7-4　If the defence is merely shadowy, the court may impose a proportionate condition that D can meet.
*规则与依据*
- D7-5　Where the defence rests on a collateral oral agreement whose sole effect is to vary or add to the terms of a written document, the defendant must adduce evidence and strictly prove it (Bank of India v Surtani).
- D7-6　On a summary judgment application the court may find the terms of the alleged collateral contract too vague and uncertain to be enforceable.
- D7-7　The defendant’s affirmation must condescend upon particulars in relation to the entire claim or part of it; general denials and the mere assertion of fact will not normally suffice.
- D7-8　Hearsay is admissible in the defendant’s affirmation provided the sources or grounds of information or belief are disclosed (O.41 r.5(2)).
*条件与测试*
- D7-9　In an O.14 application the defendant bears the burden of showing a triable issue (O.14 r.3).
- D7-10　A defendant raising fraud by way of defence must give sufficiently definite facts pointing to fraud to make it reasonable to allow that defence (Wallingford v Mutual Society).
- D7-11　Unless the application is dismissed or the defendant shows an issue or question which ought to be tried, or some other reason for trial, the court may give judgment for the plaintiff (O.14 r.3(1)).
- D7-12　The defendant bears the burden of showing a real or bona fide defence and a fair or reasonable probability that such a defence exists (Bhagwandas Kewalram Murjani v Bank of India).
- D7-13　At the summary stage the question is whether the defendant’s assertions are believable, not whether they will ultimately be believed (Ng Shou Chun v Hung Chun San).
- D7-14　Credibility is assessed against the background facts which are undisputed or beyond reasonable dispute (Re Safe Rich Industries Ltd).
- D7-15　A doubt about the plaintiff’s case must be material in the sense that, if confirmed, it would or would tend to impeach the validity of the claim (Nolan v Wright).
*后果*
- D7-16　Documents relied on should be exhibited, each with an exhibit certificate (O.41 r.11; see 附卡 誓章); a defence asserted without documents or other evidence is liable to be treated as shadowy.
- D7-17　If the defendant’s evidence is incredible in any material respect, there is no fair or reasonable probability of a real or bona fide defence (Yung Wai Man v Leung Kwok Pong).
- D7-18　Where conditional or unconditional leave to defend is granted, the usual costs order is costs in the cause.

**后果句**
- D7-R1　If no defence exists, enter judgment on the clear part and consider staying execution pending determination of the independent counterclaim.

**常见错误**
- 真正争点给 unconditional leave。
- 可疑但尚非虚假才考虑 conditional leave，金额须可履行。
- 独立反诉考虑判后 stay，无争部分可先判。

**范文**

**【须审讯】**

The statement “[其中与对方冲突的原文]” in [同期文件名称] contradicts P’s account. Resolving the discrepancy requires oral evidence. D should have unconditional leave under O.14 r.3.

**【只争部分】**

Enter judgment for the undisputed HK$[不争议金额] and give leave on the remainder. If the cross-claim arising from [反申索与主债共同的交易] amounts to a set-off, account for it before identifying the undisputed balance.

**【只有独立反诉】**

An independent counterclaim is no defence to the debt. Consider a stay of execution rather than refusing judgment merely because a counterclaim exists.




> **事实改变时**　If only part is genuinely disputed, identify the undisputed balance and give separate reasons for granting or refusing leave on the residue.

**连带考点**：D6 · D10 · M1 · M2 · M7
<!-- END:compiled D7 -->

### D8 中期付款

> **本块回答**：原告能否在审讯前取得部分款项。被告已认责、已有待评估判决、或原告在审讯时将获相当赔偿的满足门槛；之后按需要与比例核额。

**判断次序**
- 中期付款的门槛满足了吗？
 - 被告已承认责任、已有待评估的判决，或原告在审讯时会取得相当的赔偿（抄 D8-3）；整段答案见下方范文「已认责或判待评」
 - 申索的是欠款而非损害赔偿 → 原告在审讯时会取得相当数额的判决即可（抄 D8-7）
 - 人身伤害案 → 另要满足 r.11(2) 的条件（抄 D8-4）：被告须有保险、属公共机构等（抄 D8-9）
 - 被告未承认责任、原告只是急需资金 → 不足以取得中期付款；整段答案见下方范文「未认责且只有资金需要」
- 怎样申请？认收期限届满后，以传票申请（抄 D8-1）；誓章核实金额和理由，并出示文件证据（抄 D8-8）；传票和誓章在回讯日前至少 10 个完整日送达（抄 D8-2）
- 金额多少？扣除共同疏忽、抵销和反申索后，取可能净赔偿额的合理比例（抄 D8-5）；审讯时可再调整（抄 D8-6）；整段答案见下方范文「已越过门槛后核额」

**情形区分**：已认责或判待评；未认责且只有资金需要；已越过门槛后核额。下面范文按这些情形分段。

<!-- BEGIN:compiled D8 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0G.4 准入（CO06-09；答题块原文，深查看该节）

**题面信号**：责任已认、已判待评、欠款大部分无争议，或庭审前急需现金（损害赔偿或债务）。

**给分句**
- D8-1　Seek an interim payment of HK$[amount] under O.29 after expiry of the acknowledgment period.
- D8-2　Serve the summons and supporting affidavit at least ten clear days before the return day.
- D8-3　[Admission, judgment for assessment or proof of substantial damages at trial] satisfies r.11.
- D8-4　In a personal injury case establish the additional r.11(2) qualification.
- D8-5　Deduct [contributory fault, set-off and counterclaim] and justify the sum as a reasonable proportion of the likely net award.
- D8-6　It remains adjustable at trial.
- D8-7　For a claim for a sum other than damages, such as a debt, an interim payment may be ordered if, were the action to proceed to trial, the plaintiff would obtain judgment for a substantial sum of money apart from any damages or costs (O.29 r.12(c)).
- D8-8　The supporting affidavit must verify the amount and grounds of the application and exhibit the documentary evidence relied on (O.29 r.10(3)).
- D8-9　In a personal injuries action, no interim payment may be ordered unless the defendant is insured or backed by a specified motor insurer or bureau, is a public authority, or has means and resources to make the payment (O.29 r.11(2)).

**期限句**
- D8-T1　Master 期限表「O.29 interim payment」行（期限表；算日按 Master「算日方法」八步）：O.29 r.10：return day 前 ≥10 clear days 倒排传票、支持誓章及文件；没有统一的付款日期，按实令

**常见错误**
- 估最终净额，扣共同疏忽、抵销反申索，取合理比例。
- 其他款按 r.12 查算账、占用或实质款项。
- 紧迫不代替门槛。

**范文**

**【已认责或判待评】**

After [AOS 届满日], apply by summons under O.29 r.10 with sworn evidence. Liability is already established and only damages remain. Serve the papers at least ten clear days before the return day.

**【未认责且只有资金需要】**

Financial need does not show that P would obtain substantial damages at trial. Identify evidence of liability before seeking an interim payment under r.11(1)(c).

**【已越过门槛后核额】**

Deduct HK$[分担过失或抵销扣额] from HK$[预估最终额]. Seek HK$[本次请求额] as a reasonable proportion of the net HK$[估计净额], allowing for uncertainty at trial. In a personal injury claim rely on [保险人或赔付能力证据] for the additional r.11(2) requirement.




> **事实改变时**　If an award of damages is still speculative, identify the missing evidence of liability or quantum. Need for cash alone cannot establish substantial recovery.

**连带考点**：B8 · D5 · D6 · M1 · Master「算日方法」
<!-- END:compiled D8 -->

### D9 认责、失权与重新报价

> **本块回答**：被告 Form 16C 报价后，原告接受或拒绝的程序后果；unless order 制裁生效后能否重新出价。接受可得责任判决留评估；制裁生效后须先处理宽免。

**判断次序**
- 被告用 Form 16C 提出了一个金额，这算不算承认责任？算（抄 D9-1、D9-5）
 - 原告可以拒绝该金额，同时以 Form 16E 请求责任判决（抄 D9-2）
- 判决和 unless order 的制裁是否都已生效？
 - 还没有入判 → 被告要报价又保留抗辩的，改用正式付款（sanctioned payment）（抄 D9-4）；整段答案见下方范文「尚未入判」
 - 都已生效 → 先在违反后 14 日内依 O.2 rr.4–5 申请宽免（抄 D9-3）；获准后再申请撤销中间判决，并解释错误的承认（抄 D9-R1）；整段答案见下方范文「判决及制裁均生效」

**情形区分**：尚未入判；判决及制裁均生效。下面范文按这些情形分段。

<!-- BEGIN:compiled D9 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0D.1 被告依 O.13A 自认与分期偿付申请（CO06-09；答题块原文，深查看该节）

**题面信号**：被告误用 O.13A 表格（例如以 Form 16C 报价却未保留责任）而被入判，或判决与 unless order 制裁同时生效，需要依次解除后再改用正式要约或付款。

**给分句**
- D9-1　The figure in Form 16C did not reserve liability.
- D9-2　D admitted liability and P could reject the sum while requesting judgment on liability by Form 16E.
- D9-3　As the unless deadline has passed, apply first for relief within 14 days of default under O.2 rr.4–5.
- D9-4　To offer money while maintaining the defence use a sanctioned payment instead.
- D9-5　Form 16C admits liability whether or not it states a sum; if the stated sum is rejected, the plaintiff may still request judgment on liability by Form 16E (O.13A rr.6–7).

**后果句**
- D9-R1　If granted, seek to set aside the interlocutory judgment and explain the mistaken admission.

**期限句**
- D9-T1　Master 期限表「O.13A admission」行（期限表；算日按 Master「算日方法」八步）：O.13A rr.3–7：通常 Defence 期限内承认；原告收到后通常 14 日回应 入判前的晚承认仍可核 r.3；OS 查回复誓章；区分 Form 16A／B／D／E

**常见错误**
- 不能以正式承认代替不承认责任的报价。
- 争责任又想保费用用 O.22 sanctioned payment。

**范文**

**【尚未入判】**

D’s Form 16C admitted liability despite the proposed figure of HK$[收到的 Form 16C 报价]. P may reject that figure and seek judgment on liability using Form 16E. Do not confuse a proposal as to quantum with a denial of liability.

**【判决及制裁均生效】**

The deadline of [unless 履行最后日] has passed. Apply for relief from sanctions by [违令后14日期限], then seek to set aside the interlocutory judgment and explain the admission. If D intends to contest liability while offering HK$[客户本拟正式和解金额], use a sanctioned payment instead.




> **事实改变时**　Correcting the proposed sum does not undo the admission or the sanction. Identify the order needed at each stage before submitting a fresh settlement proposal.

**连带考点**：B8 · D4 · F1 · F11 · G4 · I2 · Master「算日方法」
<!-- END:compiled D9 -->

### D10 诉状本身残缺与有条件许可

> **本块回答**：简易判决申请遇到诉状本身残缺或许可附条件时双方怎么办。原告须先修补诉状再申请；被告以文件支持抗辩；反对无法履行的条件用答题框架。

**判断次序**
- 代表哪一方？
 - 代表原告：诉状本身漏了必要事实 → 撤回传票（抄 D10-1），修订诉状、送达后再申请（抄 D10-2）；誓章不能补救诉状的遗漏（抄 D10-R1）；整段答案见下方范文「代表原告」
 - 代表被告：出示支持抗辩的文件，不要只是断言（抄 D10-3）；整段答案见下方范文「代表被告」
- 法院要求付款入法院作为许可抗辩的条件，被告付不出吗？
 - 是 → 说明被告和可能协助的人都无法满足这个条件（抄 D10-4）；须全面坦白披露财力，证明是做不到而不只是困难（抄 D10-6）
 - 做不到的条件等于判决（抄 D10-5）；证明后应给无条件许可，即使抗辩含糊（抄 D10-7）；整段答案见下方范文「反对无法履行的条件」

**情形区分**：代表原告；代表被告；反对无法履行的条件。下面范文按这些情形分段。

<!-- BEGIN:compiled D10 (来源：[CO06-09] Pre-Trial Judgments, Admissions and Interim Payment.md 答题块，勿在此处修改) -->
**制度卡**：D 卡 · 0F.23 Conditional leave 的条件形态（CO06-09；答题块原文，深查看该节）

**答题框架**

【反对付入法院的条件】

> [Defendant] should oppose the condition of payment into court. A condition which the defendant genuinely cannot perform amounts in substance to judgment for the plaintiff. The defendant must make full and frank disclosure of his means — exhibiting [账目／资产表／筹资失败的证据] — and show that neither he nor those who might assist him ([股东／关联公司]) can meet the condition: inability, not mere difficulty, must be proved. If that is shown, unconditional leave to defend should be granted even though the defence is shadowy. Conversely the plaintiff may argue the defence is so weak that only a conditional order is justified.

**题面信号**：原告在 O.14 誓章中补充诉状没有写的要件或新增损失；被告反对誓章只有空泛否认、没有证物；或法院拟以付款入法院作为许可抗辩的条件而被告无力缴付。

**给分句**
- D10-1　Withdraw the summons if the pleaded claim omits [essential fact].
- D10-2　Amend, serve and apply again.
- D10-3　D should exhibit [documents supporting its defence] rather than merely assert [compliance].
- D10-4　If a condition is proposed, show why neither D nor a realistic source of assistance can meet it.
- D10-5　An impossible condition would amount to judgment (Kwong Key Construction v Sunlink).
- D10-6　A defendant relying on impecuniosity must make full and frank disclosure of its means and show that compliance with the condition is impossible, not merely difficult, including that it cannot raise the money from relatives, friends or institutions.
- D10-7　Once that is shown, the correct order is unconditional leave even if the defence is shadowy, because a condition requiring payment of the full sum into court amounts to refusing leave (Unic v Centus; Kwong Key Construction v Sunlink).

**后果句**
- D10-R1　An affidavit cannot repair that omission for O.14 purposes (Wong Chow Hoi Sze Elsie v Crown Wine Cellars).

**常见错误**
- 若拟命付款担保，证明被告本人及实际可用资助来源均无力履行。
- 条件等于直接败诉时请求无条件许可。

**范文**

**【代表原告】**

The pleading omits [SoC 缺哪一事实如交货到期日]. Withdraw the O.14 summons, amend and serve the claim, then apply afresh. Sworn evidence alone cannot cure the omission (Wong Chow Hoi Sze).

**【代表被告】**

Exhibit [被告检验记录]. The finding “[相关结果原文]” directly answers the pleaded defect. A bare assertion of merchantability would not identify the triable issue.

**【反对无法履行的条件】**

Available resources total HK$[可动用资金]. On the evidence of inability to obtain further funds, a condition of HK$[拟付款条件金额] would be equivalent to judgment. Seek unconditional leave (Kwong Key).




> **事实改变时**　If D can provide some security but not the amount suggested, put actual means and a workable alternative before the court.

**连带考点**：D6 · D7
<!-- END:compiled D10 -->

## E　中间申请及命令

依据卡：CO07 · CO14

### E·0 主题规则总览（取自 E 卡，即 CO07）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **传票起草与定性（O.32 r.1–r.3）**：非正审申请的法定介质——标准抬头、左栏 margin note 叙文（载明依据，缺失者登记处可拒绝受理或盖印）、relief 命令项须达"法官可原样签成令"的精度；传票经登记处存档盖印发出（issue）后，非经法庭许可不得修改或撤回（O.32 r.2(2)）。
- **送达时限（O.32 r.3＋O.3 r.2＋O.65 r.7）**：一般传票须于聆讯前至少 **2 clear days** 送达每一其他方；仅申请延长／缩短期限的时间传票可在聆讯前一日送达；O.14 简易判决传票须 **10 clear days**；下午 4 点后（或指定日）送达视为下一非指定日送达。
- **管辖分流与聆讯（PD 14.2 Part A＋O.32 r.5）**：除另有规定外一切非正审申请以传票向**聆案官**提出（禁制令保留予法官：O.32 r.11(1)(d)／O.29 Pt I）；聆案官内庭传票通常只列 3 分钟 call over（Law Society Circular 03-141）；一方缺席时法庭可在其缺席下审理，但以**已送达**传票为前提、不得免除送达（*Westminster*）。
- **命令文书流（O.42＋PD 16.1）**：carriage 归**发起申请的一方**（7 日内未起草→其他受影响方可起草，r.5(5)）；律师亲自签署、宣判后 7 日内提交批核；须起草的命令通常盖印后才送达正式文本／使用（r.5(6)）；**同意命令**（r.5A：By Consent＋各方律师背书、无须到庭）与**同意传票**（r.5A 以外事项、仍须排 inter partes 聆讯）之分，及 Tomlin Order；Penal Notice 背书在**命令**上而非传票上。
- **讼费担保攻防（RHC O.23＋Cap. 622 s.905）**：四事由（r.1(1)(a)–(d)，个人与公司原告**均**涵盖）与 s.905 公司原告事由**可并列援引**（r.3）；s.905 须誓章可信显示公司无力支付（*Dongguan Harris*）；金额按草拟讼费纲要单估算并为评税与可能和解打折、通常分阶段并由法院酌定期限（讲义28日仅示例）；命令通常附"未提供担保前诉讼中止"；原告侧五大抗辩（stifling 坦白／因果关系／在港资产／反诉地位／被告迟延）。
- **上诉阶段 S4C（O.59 r.10(5)）**：答辩人应先致函上诉人索取担保再向上诉庭申请，否则申请的讼费可能不获判给；上诉人资力不足可为判令理由，但须显示实际无力支付（*Chan Man Shun*）。
- **中间讼费处理（O.62 r.9A＋PD 14.3）**：裁决后即席评定、14 日付款、五种 costs terms 术语——出处全在**往届** LG17 讼费讲义（本届未讲，仅供参照）。
- **原则**：非正审申请除纯法律争议外，涉及事实陈述、财务状况或诉讼理由者，**必须附连支持誓章（Affidavit / Affirmation in Support）**。
- **s.905 的举证门槛**：申请须由**誓章支持**，可信且合理地显示原告公司将无力支付胜诉被告的讼费（*Dongguan Harris Plastic Products Co Ltd v Chan Dai Chung*，HCA 289/1999；讲义 L1153）。可用的取证线索包括**净资产为负、查册无资产、未清偿的其他判决、已进入清盘程序**——该清单整理自 *Akai* 上诉庭借 s.357（s.905 前身）作出的目的性解释（讲义 L1155），属非官方指引，讲义未逐项列举。
- **金额基础**：申请方须计算"将会支出、以及可能已经支出"的合理金额，故担保可涵盖**已花**与**将花**讼费；例外情况下该申请亦可能在审讯进行中提出（*Henrik Andersen*，讲义 L1163–1165）。
- **时间与缴付方式**：金额与缴付日期由法庭按情况决定，实务上通常为 7 日的倍数、即 28 日，**缴存法院**；偶以 bond、股份押记、保证（guarantee）甚至就货物设定押记的方式提供（讲义 L1159；方式、时间与条件均由法庭指示，O.23 r.2，L1094）。实例：*Charter View* 第 11 段为 28 日；*Henrik Andersen* 上诉庭第 26 段改为 14 日。
- **中止效力**：命令**通常**同时规定"未提供担保前诉讼中止"，以防原告滥用（讲义 L1159）；s.905(2)(b) 亦明文授权法庭中止全部程序至担保提供为止（讲义 L1145–1146）。

### E1 普通传票与排期

> **本块回答**：中间申请用什么文书、提前多久送达、时间不够怎么办。双方传票写明所求命令连同证据送达，一般至少两个完整日。

**判断次序**
- 要提出中间申请吗？以双方传票提出，写明所求命令，连同支持证据一并送达（抄 E1-1）
- 传票要提前多久送达？
 - 一般 → 至少两个完整日，完整日怎么数看 B8（抄 E1-2）；整段答案见下方范文「普通争议申请」
 - O.14 或中期付款 → 至少 10 个完整日（看 D6、D8）；整段答案见下方范文「O.14 或中期付款」
 - 来不及按规定时间通知 → 明确申请缩短期限（抄 E1-R1）；整段答案见下方范文「已经不够时间」
- 一般有争议的内庭聆讯要准备什么？先核 PD 5.4 的适用门槛：排期 30 分钟或以上的有争议传票才适用，3 分钟 call over 不适用（抄 E1-9）；适用时依 PD 5.4 倒数：申请人 72 小时前交陈词纲要，答辩人 48 小时前（抄 E1-3）；准备聆讯文件册、命令草稿和讼费清单（抄 E1-4）
- 其他问题
 - 传票没有正确的旁注 → 登记处可拒绝存档或盖印（抄 E1-7）
 - 对方缺席 → 法院可先要求证明已妥为送达（抄 E1-5）；缺席下作出的命令未完成前，法院可重新聆讯（抄 E1-6）
 - 传票已被驳回 → 不能再发新传票重提，只能上诉（抄 E1-8）

**情形区分**：普通争议申请；O.14 或中期付款；已经不够时间。下面范文按这些情形分段。

<!-- BEGIN:compiled E1 (来源：[CO07] Drafting Summonses, Interlocutory Applications, Orders & Security for Costs.md 答题块，勿在此处修改) -->
**制度卡**：E 卡 · 0C.4 LG7 课堂技术、例外与 SG06 应用（CO07；答题块原文，深查看该节）

**题面信号**：客户要中间命令，法院已定聆讯日。

**给分句**
- E1-1　Issue an inter partes summons specifying [operative relief] and serve it with supporting evidence.
- E1-2　Unless a special rule or direction applies, leave at least two clear days under O.32 r.3.
- E1-3　For the ordinary contested chambers hearing check PD 5.4, working back 72 hours for the applicant’s skeleton and 48 for the respondent’s.
- E1-4　Prepare the hearing bundle, draft order and costs schedule.
- E1-5　Before proceeding in absence, the court may require proof that the summons or resumed-hearing notice was duly served (O.32 r.5(2)).
- E1-6　If the court proceeded in a party’s absence and the order has not been perfected, it may rehear the summons where just (O.32 r.5(3)).
- E1-7　Without the correct margin note, the court registry may reject filing or sealing of the summons.
- E1-8　Once a summons has been heard and dismissed, the unsuccessful applicant may not re-litigate it by filing a fresh summons; the proper course is appeal.
- E1-9　PD 5.4 applies only to contested interlocutory summonses listed for 30 minutes or more; the ordinary 3-minute call over attracts no skeleton or bundle obligations, and interlocutory injunctions remain governed by PD 5.3.

**后果句**
- E1-R1　Seek abridgment expressly if proper notice cannot be given.

**期限句**
- E1-T1　A summons asking only for the extension or abridgement of any period of time may be served on the day before the day specified in the summons for the hearing thereof but, except as aforesaid and unless the Court otherwise orders or any of these rules otherwise provides, a summons must be served on every other party not less than 2 clear days before the day so specified. 　Master 期限表「一般 interlocutory summons」行（期限表；算日按 Master「算日方法」八步）
- E1-T2　Master 期限表「普通争议 chambers skeleton」行（期限表；算日按 Master「算日方法」八步）：PD 5.4：通常申请方 72 小时、答辩方 48 小时 核 PD 项目、排除规定日及法院方向；同时安排 bundles、名单及送达

**常见错误**
- 禁令适用 PD 5.3，O.14 及 interim payment 通知更长。
- 核实际 directions、短期及假日，反推最迟日期并附 costs schedule。

**范文**

**【普通争议申请】**

Issue a summons requiring [传票所求具体动作及对象]. For the hearing on [聆讯日期] serve the summons and evidence by [最迟送达日], allowing two clear days under O.32 r.3. Under the applicable PD 5.4 timetable lodge the respective skeletons by [申请方 skeleton 日期时刻] and [回应方日期时刻], with the costs material and hearing bundle.

**【O.14 或中期付款】**

The ordinary two-day timetable is insufficient. Allow ten clear days for service of the summons and supporting evidence.

**【已经不够时间】**

Seek an express abridgment with reasons or a new hearing date. Do not assume the opponent’s silence cures short notice.




> **事实改变时**　If the specific rule requires ten clear days, two clear days will not suffice even though the matter is commenced by summons.

**连带考点**：B8 · M1 · Master「算日方法」
<!-- END:compiled E1 -->

### E2 讼费担保

> **本块回答**：被告能否以原告公司无清偿能力为由申请讼费担保、法院会如何裁量。公司无力偿付只是入场门槛，真正决胜通常在于原告在香港有无资产、担保会不会压垮诉讼、法律援助等衡平因素；用下方答题框架填空成文。

**判断次序**
- 被告能不能申请讼费担保？用哪一项理由？
 - 原告通常居于香港以外 → O.23 r.1(1)(a)，举证责任在被告（抄 E2-7）；问「能否」见范文「通常居外」；问「能否＋取决于什么／反对担保」用上方答题框架「原告反对担保」
 - 原告是香港有限公司 → 有可信证据显示公司败诉时付不起讼费的，依《公司条例》s.905（抄 E2-5、E2-R1）；问「能否」见范文「香港有限公司」；问「能否＋取决于什么／还需什么资料」用上方答题框架「香港有限公司原告」
 - 其他理由：名义原告、令状地址缺漏或错误、为逃避后果而改地址（抄 E2-11）
 - 不适用的情形：被告只是抗辩；有通常居港的共同原告就同一诉因起诉；原告获法援（抄 E2-6）
- 即使有理由，法院也会酌情决定
 - 考虑迟延、申索的强弱、行为等（抄 E2-8）；原告申索的强弱（抄 E2-9）；在原告所在地执行讼费命令的难度（抄 E2-10）
 - 原告在港有足够资产 → 一般不会命令担保（抄 E2-12）
 - 原告说担保会扼杀真实的申索 → 原告要说明现有资产、筹资努力和为何该金额会扼杀申索（抄 E2-3）；完整反对路径（法律援助＋stifling）用上方答题框架「原告反对担保」
- 怎样申请？
 - 尽快申请（抄 E2-1）；说明执行困难并提供分阶段的讼费估算（抄 E2-2）
 - 要求以某种形式、在某日前提供担保，并明确要求在提供前暂缓诉讼（抄 E2-R2）；申请本身不会停止时间的计算（抄 E2-4）
 - 不提供担保的后果：极端情况下，命令可规定不付即驳回诉讼（抄 E2-13）

**情形区分**：通常居外；香港有限公司；真实申索将被扼杀。下面范文按这些情形分段。

<!-- BEGIN:compiled E2 (来源：[CO07] Drafting Summonses, Interlocutory Applications, Orders & Security for Costs.md 答题块，勿在此处修改) -->
**制度卡**：E 卡 · 0F.1 Security for costs（CO07；答题块原文，深查看该节）

**答题框架**

【香港有限公司原告：能否申请＋取决于哪些事实】

> [Defendant] may apply for security for costs. Under s.905 of the Companies Ordinance (Cap. 622), security may be ordered against a corporate plaintiff where credible evidence shows that it will be unable to pay the defendant's costs if the defendant succeeds (Dongguan Harris Plastic Products Co Ltd v Chan Dai Chung). [The net liabilities of HK$[金额] and cash of only HK$[金额]] constitute such credible evidence. However, the court retains a discretion even where the gateway is made out. Three facts are decisive: first, if [Plaintiff] has sufficient assets within Hong Kong, security is generally refused; secondly, if its impecuniosity was caused by the Defendant's own conduct, security may be refused; thirdly, if the security sought would stifle a genuine claim, the court may refuse or reduce it, but [Plaintiff] bears the burden of proving its assets, its efforts to raise funding and why that sum would stifle the claim. Further instructions are required on [the latest audited accounts], [the cash flow position], [any third-party funding or insurance], and [the Defendant's staged costs estimate].

【原告反对担保（法律援助与 stifling）】

> [Plaintiff] may take two routes. First, he may apply for legal aid: a plaintiff who is legally aided will normally not be ordered to give security for costs, because the chance of non-recovery by the defendant is then minimal. Secondly, he may oppose on affidavit evidence: exhibit his latest accounts, explain his available assets and cash flow, describe his efforts to borrow or raise funding from [banks／family／third parties], and show that the security sought would stifle a genuine claim which has reasonable prospects. The bare assertion of impecuniosity is not enough; the court expects evidence of both the financial position and the funding attempts. Where the impecuniosity was itself caused by the defendant's wrongdoing, evidence of that causation should also be given.

**题面信号**：原告常居海外、空壳、地址虚假或靠他人出资。

**给分句**
*答题主线*
- E2-1　D should apply promptly for security under [gateway].
- E2-2　Show the enforcement difficulty and provide a staged costs estimate.
- E2-3　P should explain available assets, efforts to obtain funding and why the proposed sum would stifle a genuine claim.
- E2-4　The application alone does not stop time.
*规则与依据*
- E2-5　For a corporate plaintiff, s.905 of the Companies Ordinance (Cap. 622) also applies where credible evidence on affidavit shows that the company will be unable to pay the defendant’s costs if the defendant succeeds (Dongguan Harris Plastic Products Co Ltd v Chan Dai Chung).
- E2-6　Security is not ordered against a defendant who is merely defending, and is not usually ordered where a co-plaintiff ordinarily resident in Hong Kong sues on the same cause of action or where the plaintiff is legally aided.
*条件与测试*
- E2-7　Under O.23 r.1(1)(a) the court may order security for costs where the plaintiff, of whatever legal status, is ordinarily resident out of the jurisdiction; the burden of proof lies on the defendant.
- E2-8　Even where a ground is made out, the order is discretionary: the court considers whether it is just, having regard to delay, the strength of the claim, the conduct of the litigation, assets in Hong Kong, enforceability of costs abroad and genuine evidence that security would stifle the claim.
- E2-9　The strength and merits of the plaintiff’s claim are relevant when considering security against a foreign plaintiff (Lauria v Le Salon Orient (Hong Kong) Ltd).
- E2-10　The court considers the difficulty of enforcing a costs order against the plaintiff in the relevant jurisdiction (Wong Kwok Mei Sanrita v Eversonic Inc).
*例外*
- E2-11　Security may also be ordered against a nominal plaintiff suing for another’s benefit (O.23 r.1(1)(b)), a plaintiff whose address is not stated or is incorrectly stated in the writ unless the omission was innocent (O.23 r.1(1)(c)), or a plaintiff who changed address to evade the consequences of the litigation (O.23 r.1(1)(d)).
*后果*
- E2-12　Security is unlikely where the plaintiff has substantial assets within Hong Kong sufficient to cover the security claimed (AG v Vianini Lavori SpA).
- E2-13　In an extreme case, the order may provide that default in payment results in dismissal of the action.

**后果句**
- E2-R1　[Accounts and unsatisfied demands] give credible reason to believe the corporate plaintiff cannot pay D’s costs if unsuccessful under s.905 of Cap.622.
- E2-R2　Seek security in [form] by [date] and an express stay pending provision.

**常见错误**
- 门槛后说明跨境追索成本、申请时机、是否压制真实申索及困境是否由被告造成。
- 主张 stifling 的原告要交本人及支持者财力证据。
- 地址如属无意误写且无意欺骗，不可仅凭该点命担保。

**需索资料**（「取决于哪些事实／还需什么资料」题逐项写，每项给两种结果）

- [原告最新经审核账目]：净资产为正且流动 → credible evidence 不足，担保难批；净负债或现金流断裂 → s.905 gateway 成立。
- [原告在港可执行资产]：足够覆盖被告讼费 → 法院一般不批担保（抄 E2-12）；没有或不足 → 支持批出。
- [原告筹资努力的证据]：已向银行、股东或第三方筹资而失败 → stifling 抗辩有力；无任何证据 → 抗辩难成立。
- [贫困是否被告行为造成]：是 → 法院可拒批担保；与被告无关 → 不影响 gateway。
- [原告是否已申请法律援助]：获批 → 一般不须付担保，被告回收风险低（*2024-07 Q4(a)* 评分首要点）；未申请 → 建议先申请。
- [诉讼资助或保险安排]：有第三方出资或 ATE 保险 → 支持拒批；无 → 中性。
- [被告的分阶段讼费估算]：担保金额以估算为限；无估算则金额无从主张；即使会扼杀，也可论证较低或分阶段金额能否解决问题。

**范文**

**【通常居外】**

D can invoke O.23 r.1(1)(a) because P ordinarily resides in [常居地]. Identify the difficulty and extra expense of enforcement there before seeking security.

**【香港有限公司】**

Under s.905 of Cap.622, liquid assets of HK$[可变现资产] against liabilities of HK$[到期负债] give credible reason to believe the company cannot meet an adverse costs order. Seek staged security of HK$[第一阶段讼费估算] by [请求提供日期] and an express stay.

**【真实申索将被扼杀】**

P should disclose its means and attempts to obtain assistance. If the proposed sum would prevent pursuit of a genuine claim, seek refusal or a lower staged amount.





**连带考点**：F3 · G8 · I2 · J2
<!-- END:compiled E2 -->

### E3 命令、和解及执行措辞

> **本块回答**：和解达成协议后用什么文书落实、措辞怎么写。简单付款用同意命令；含超出申索范围的商业条款用 Tomlin order 并把交易条款写进附表。

**判断次序**
- 和解条款都在申索范围之内吗？
 - 是，只是简单付款 → 可用同意命令，但须属 O.42 r.5A(2) 所列情形（抄 E3-3）；整段答案见下方范文「简单给付」
 - 有超出申索范围的商业条款 → 用 Tomlin order（抄 E3-1），把数量、检验、交付、付款、相互免责和违约后果写进附表（抄 E3-2）；整段答案见下方范文「超出争议的交易」
 - 命令写明：除执行附表条款外暂缓诉讼、保留申请许可、明确处理讼费（抄 E3-R1）
- 提交同意传票以后：法院可照准、提出要求或要求出席聆讯（抄 E3-4）；草稿需要大幅修改的，会被退回重拟（抄 E3-6）
- 一方违反和解条款怎么办？
 - 违反 Tomlin order 附表 → 申请执行该条款，不要把附表当作有罚则的命令（抄 E3-R2）；整段答案见下方范文「违反附表」
 - 同意命令驳回了申索 → 原告不能就同一诉因再起诉，但可按合同执行和解条款（抄 E3-5）

**情形区分**：简单给付；超出争议的交易；违反附表。下面范文按这些情形分段。

<!-- BEGIN:compiled E3 (来源：[CO07] Drafting Summonses, Interlocutory Applications, Orders & Security for Costs.md 答题块，勿在此处修改) -->
**制度卡**：E 卡 · 0E. Court Order 起草、审批与盖印（CO07；答题块原文，深查看该节）

**题面信号**：要交换货物、互免、保密及履行后撤诉。

**给分句**
- E3-1　Use a Tomlin order for [commercial terms outside the pleaded relief].
- E3-2　Put quantities, inspection, delivery, payment, releases and consequences of default in the schedule.
- E3-3　A consent order may be used only where the settlement falls within one of the situations specified in O.42 r.5A(2).
- E3-4　Upon receiving a consent summons, the court may make an order in its terms, make requisitions, or reject it and require the parties to attend a hearing.
- E3-5　If a consent order dismisses the claim, the plaintiff cannot sue again on the same cause of action even if the defendant defaults, although contractual enforcement of the consent terms may remain.
- E3-6　A draft requiring more than minor amendments will be returned for redrafting and prompt resubmission (PD 16.1 para.5).

**后果句**
- E3-R1　Stay all further proceedings except for carrying the scheduled terms into effect, reserve liberty to apply and deal expressly with costs in the order.
- E3-R2　If a term is breached, apply to enforce it rather than treating the contractual schedule itself as a penal order.

**期限句**
- E3-T1　Master 期限表「Draft order」行（期限表；算日按 Master「算日方法」八步）：PD 16.1：尽快、最迟宣告后 7 日呈批 从 pronouncement 核；核是否须 draw up、谁有 carriage 及何时 seal／serve

**常见错误**
- 附表不是自动可强制的禁令。
- 普通命令据宣告核期限，草拟方依 PD16.1 尽快且一般 7 日内呈批。

**范文**

**【简单给付】**

Seek a consent order that D pay P HK$[付款额] by [履行日] and that [须承担费用者] pay the agreed costs. Specify the parties and deadline so the obligation can be enforced.

**【超出争议的交易】**

Use a Tomlin order. Stay further proceedings except to carry the scheduled terms into effect, reserve liberty to apply and address costs in the order. Put [交付物及验收条件] and the payment of HK$[付款额] by [履行日] in the schedule.

**【违反附表】**

Apply to enforce the scheduled bargain. The contractual term is not itself a penal order.




> **事实改变时**　If the court can directly order the whole compromise, use precise operative terms. Name the party responsible, the act, the deadline and the costs disposition.

**连带考点**：B8 · C4 · I1 · M1 · Master「算日方法」
<!-- END:compiled E3 -->

## F　披露与证据

依据卡：CO08

### F·0 主题规则总览（取自 F 卡，即 CO08）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **O.24 自动披露**：诉答终结后 14 日交换 List of Documents（Form 26）；文件定义（Cap.1 s.3＋PDSL 1.2 电子文件）、Peruvian Guano 相关性口径与 CJR 限缩（O.24 r.15A）、possession/custody/power、持续义务与补充清单。
- **异议与特权**：without prejudice、legal advice privilege、litigation privilege、自陷罪特权；特权不免列单（Schedule I Part 2）与特权放弃六径。
- **查阅与真实性**：inspection（O.24 r.9）、付费副本（r.11A）、拒绝查阅救济（r.11）、文书中提及文件的查阅（r.10，4 日回复）、O.27 r.4 真实性视为承认。
- **补强路径**：Further and Better List（r.3(2)）与 specific discovery（r.7／r.8(2) 五要件＋负担转移＋否认誓章终局性）。
- **implied undertaking**：披露文件只限本诉讼使用、违反即 contempt、open court 例外与 release 固有管辖。
- **诉前／第三方披露**：HCO ss.41/42（DCO ss.47A/47B）、Norwich Pharmacal、subpoena duces tecum。
- **interrogatories（O.26）**：两次免许可、14 日反对窗、不少于 28 日答复期、r.6 制裁。
- **证人陈述（O.38 r.2A）**：交换方向、SoT、迟交／新增许可、stand as EIC 与传闻边界。
- **专家证据（O.38 rr.35–38、r.4、r.4A）**：许可门槛、overriding duty、Code of Conduct、专家会议／联合声明、SJE 与反驳 SJE。
- **起点（Peruvian Guano）**：可合理推测该文件所含信息**能推进己方或损害对方**，或**可公平引向其有任一后果的调查线索**。课堂口径：该判例"remains a very good law"、相关性不限于直接相关——间接相关（引向调查线索）也相关。
- **CJR 限缩（O.24 r.15A(a)）**：法院**有权**限缩至直接相关文件，排除仅引向调查线索者；无硬性规则，常见于（a）文件所涉争点仅属边缘、（b）某争点的争议范围窄；法院常援引 O.1A 基本原则支持限缩（*Sunny Tadjudin v Bank of America NA*）。
- **不得滥用**：广义相关性**不是**无限搜索权；拿"train of inquiry"当借口扩检，会被 r.15A 与比例原则截回；往届 Set 3 笔记同口径（往届学生稿，仅参考）。

### F0 先认文件类型（披露题入口）

> **本块回答**：披露题拿到一堆文件时先怎么分类。逐份问三个问题：与争议是否有关、有没有特权、在谁手上；分类后再分别翻 F1、F2、F5。

**判断次序**
- 题目列出几份文件，问应否披露、列在哪一栏、能否拒绝查阅？逐份文件分开判断，每份只问一个问题：
 - 这份文件与诉状中的争议有关吗？应否列入清单 → 看 F1
 - 这份文件有没有特权、特权有没有丢掉 → 看 F2
 - 对方要求查阅，或想把披露的文件用于别处 → 看 F3
 - 对方漏列某类文件 → 看 F4；整份清单不可靠 → 看 F9
 - 文件在第三方手上 → 看 F5
 - 案件属商业案件表、涉及大量电子文件 → 适用电子文件披露的实务指示（抄 F0-1）

<!-- BEGIN:compiled F0 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0C.1 什么是文件（CO08；答题块原文，深查看该节）

**答题框架**（「这些文件应否披露／列哪部分」多文件题：逐份一个编号段，每段三句）

> 对每份文件重复同一流程——第一步翻 F1 定「要不要列、列哪部分」，第二步翻 F2 定「有没有特权、特权有没有丢」，第三步翻 F3 定「对方能否查阅／用作别处」。逐份照下面格式写：

> (n) [文件名]. It is [relevant／not relevant] to the issues on the pleadings because [对照]. [It is listed in Schedule 1 Part 1／It is privileged as [理由] and listed in Schedule 1 Part 2 with inspection objected to／The original having been destroyed on [时间], it is listed in Schedule 2 and the copy at [所在] in Schedule 1 Part 1].

> 商业案件表或大量电子文件的，加一句电子文件披露实务指示的适用。

**题面信号**：题面列出几份文件，问应否披露、列在清单哪一栏或可否反对查阅。先按下表逐份定性，再进入对应模块取英文段。每份文件分开写：文件本身与其附件、事实与附件要分别判断。

**给分句**
- F0-1　The practice direction applies to discovery of electronic documents in Commercial List cases where the claim or counterclaim exceeds HK$8 million and at least 10,000 documents are to be searched, or where the parties agree or the court so directs; it may also apply to non-Commercial List actions on application or on the court's own motion (PDSL 1.2).

**连带考点**：B8 · F1 · F2 · F3 · F5 · F7 · F8 · F11 · I1 · Master「算日方法」
<!-- END:compiled F0 -->

### F1 自动披露与遗失

> **本块回答**：哪些文件必须列入披露清单、文件遗失或漏列怎么办。与争议有关或有助于己方的都要列；原件已失的说明去向，漏列的主动补充。

**判断次序**
- 这份文件要不要列入清单？
 - 与诉状中的争议有关，或可能帮助一方推进己方或打击对方 → 要列（抄 F1-1、F1-7、F1-12）
 - 法院可限制披露范围，只限直接相关的文件（抄 F1-8）；争议较窄或较次要时常会限制（抄 F1-13）
 - 文件在客户实际掌控之下（不论法律上是否有权）→ 也算（抄 F1-6）
- 什么时候交换清单？诉答关闭后 14 日内（抄 F1-2、F1-9）
- 列在哪一栏？
 - 现在持有、不反对出示 → 附表一第一部分；反对出示的（例如有特权）→ 附表一第二部分（抄 F1-10）；整段答案见下方范文「现仍持有」
 - 曾经持有、现已不在（例如原件已销毁）→ 附表二，写明何时、怎样失去和现在可能在哪里（抄 F1-3、F1-11）；找副本，查能否取得银行记录（抄 F1-4）；有副本的，副本另列在附表一第一部分（抄 F1-5）；整段答案见下方范文「原件已失」
- 第一次漏列了 → 整段答案见下方范文「首次漏列」

**情形区分**：现仍持有；原件已失；首次漏列。下面范文按这些情形分段。

<!-- BEGIN:compiled F1 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0C.4 List of Documents 结构逐栏（CO08；答题块原文，深查看该节）

**分类框架**（「文件应列入清单哪部分」题逐份写一段；每份文件选一段填空）

【现仍持有、不反对出示】

> [文件] is in the party's possession, custody or power and is relevant to the issues on the pleadings; it is listed in Schedule 1 Part 1 of the List of Documents.

【现仍持有、有特权反对出示】

> [文件] is in the party's possession but privileged because [特权理由——见 F2]; it is listed in Schedule 1 Part 2, with inspection objected to on the ground of [legal advice privilege／litigation privilege].

【曾经持有、现已失去】

> The original of [文件] was destroyed or lost on or about [时间] in [情况]; it is listed in Schedule 2, stating when and how it ceased to be held and its likely whereabouts. The copy at [副本所在] is separately listed in Schedule 1 Part 1. Enquiries should be made for copies or bank records ([副本来源]).

【首次漏列】

> The document should have been listed; file and serve a supplemental List of Documents verified by affidavit without delay.

**题面信号**：诉答已关闭，有已销毁凭证、私人手机或不利报告。

**给分句**
*答题主线*
- F1-1　List [document] because it bears on [pleaded issue] or opens a relevant train of inquiry.
- F1-2　Exchange lists within 14 days after close of pleadings under O.24 r.2.
- F1-3　If the original was destroyed, identify it in Schedule 2, state when and how possession was lost and explain its present whereabouts if known.
- F1-4　Search for copies and check the right to obtain bank records.
- F1-5　List any available non-privileged copy separately in Schedule 1, Part 1.
*规则与依据*
- F1-6　Control may be assessed by practical access rather than legal entitlement (Baroness Lawrence of Clarendon v Associated Newspapers Ltd).
- F1-7　Each party must discover documents relevant to the disputes as revealed from the pleadings (O.24).
- F1-8　Under the CJR, the Court has power to limit the scope of discovery to directly relevant documents only, excluding documents which merely lead to a train of inquiry (O.24 r.15A(a)).
- F1-9　Because the disputes can only be ascertained from the pleadings, discovery takes place after pleadings are closed.
- F1-10　The List of Documents is divided into Schedule I Part 1 for relevant documents now in possession whose disclosure is not objected to, Schedule I Part 2 for such documents whose disclosure is objected to, and Schedule II for documents once in but no longer in possession.
- F1-11　For documents in Schedule II, the party must state when he once had possession of them.
*条件与测试*
- F1-12　A document is relevant if it is reasonable to suppose that it contains information which may enable the party either to advance his own case or to damage that of his adversary, or which may fairly lead him to a train of inquiry having either consequence (Peruvian Guano).
- F1-13　There is no hard and fast rule restricting discovery, but restriction usually occurs where the issue is peripheral or the scope of dispute is narrow, often with reliance on the underlying objectives in O.1A (Sunny Tadjudin v Bank of America NA).

**期限句**
- F1-T1　(1) Subject to the provisions of this rule and of rule 4 , the parties to an action between whom pleadings are closed must make discovery by exchanging lists of documents and, accordingly, each party must, within 14 days after the pleadings in the action are deemed to be closed as between him and any other party, make and serve on that other party a list of the documents which are or have been in 　Master 期限表「自动披露」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 1/1 现有可看，1/2 现有反对查阅，Schedule 2 曾有现无并交代去向。
- 持续补充，绝不能因不利而销毁。

**范文**

**【现仍持有】**

List [文件名] because it bears on [已诉争点名称], even if it damages our case. Pleadings closed on [关闭日期]. Exchange Form 26 lists by [14日后应交换日] under O.24 r.2 and keep discovery under review.

**【原件已失】**

Identify [文件名] in Schedule 2, stating that it was last held on [最后持有时间] and that [遗失或销毁经过]. Check whether a copy can still be obtained as of right. List a non-privileged copy separately in Schedule 1, Part 1.

**【首次漏列】**

Serve a supplemental list now. Destruction of the original did not remove the duty to account for a previously controlled document.




> **事实改变时**　The list should explain the loss of the original even if a copy can still be obtained. The copy requires a separate decision on control and inspection.

**连带考点**：B8 · C1 · C6 · D4 · D9 · F0 · F2 · F3 · F4 · F7 · F8 · F11 · G1 · G3 · J1 · Master「算日方法」
<!-- END:compiled F1 -->

### F2 保密与法律特权

> **本块回答**：哪些文件可以特权为由拒绝查阅。为索取法律意见的沟通与以预期诉讼为主要目的的文件有特权；原本存在的商业文件转手给律师不产生特权；用分类框架逐份判断。

**判断次序**
- 第一步：每份文件分别问「它有没有特权」
 - 客户为了问法律意见而与律师的沟通 → 有特权（抄 F2-1）；整段答案见下方范文「客户为索取法律意见」
 - 本来就存在的商业文件，只是后来转给了律师 → 没有特权（抄 F2-2）；副本的规则抄 F2-7；整段答案见下方范文「原有商业附件」
 - 第三方为打官司写的报告 → 看写的时候官司是否已可预见、主要目的是否为了官司（抄 F2-3）；整段答案见下方范文「主要目的为已预期诉讼」
 - 只是机密，或者对己方不利 → 没有特权（抄 F2-4）；整段答案见下方范文「内部不利文件」
 - 商业上敏感但没有特权 → 可要求有限制的查阅安排（抄 F2-5）
- 第二步：有特权的文件，再问「特权有没有丢掉」
 - 在法庭上主动使用了 → 丢掉（抄 F2-10）
 - 起诉自己的律师 → 丢掉（抄 F2-11）
 - 已经不再保密，或者文件落到了对方手里 → 可能丢掉（抄 F2-12、F2-13）
 - 把内容告诉了法援署 → 丢掉（抄 F2-6）
 - 只同意用于某一用途 → 其他用途仍有特权（抄 F2-9）
- 例外：不能用特权掩盖伪证、勒索等明显不当的行为（抄 F2-8）

**情形区分**：客户为索取法律意见；原有商业附件；内部不利文件；主要目的为已预期诉讼。下面范文按这些情形分段。

<!-- BEGIN:compiled F2 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0D.3 LPP 的四个细分规则（CO08；答题块原文，深查看该节）

**分类框架**（「这份文件有没有特权」题逐份写一段；先定特权类别，再查丧失）

【法律意见特权】

> [文件] is a communication between client and solicitor made for the dominant purpose of obtaining or giving legal advice; legal advice privilege applies and inspection may be objected to.

【诉讼特权】

> [文件] came into existence when litigation was reasonably anticipated and its dominant purpose was use in that litigation ([预期诉讼的事实]); litigation privilege applies (test: dominant purpose at the time of creation).

【原有商业文件无特权】

> [文件] was a pre-existing business document merely passed to the solicitor afterwards; no privilege attaches to the original, because privilege cannot be created by sending a document to a lawyer (Ventouris v Mountain).

【机密或无利不等于特权】

> Confidentiality or adverse content alone does not confer privilege; the document must still be listed and produced, though commercially sensitive material may be protected by a restricted inspection arrangement.

【特权丧失核查】

> Privilege is lost if the document has been deployed in court, if the client sues the solicitor, if confidentiality has been destroyed or the document has reached the opponent, or if the content was disclosed to the Legal Aid Department; waiver for one purpose does not waive it for others.

**题面信号**：文件是否享有特权：律师意见、内部律师、诉讼准备文件、without prejudice；特权是否因使用、起诉律师或误发而丧失。

**给分句**
*答题主线*
- F2-1　List the request for legal advice in Schedule 1, Part 2 and claim legal advice privilege.
- F2-2　List the pre-existing commercial attachment in Part 1 because forwarding it did not make it privileged (Ventouris v Mountain).
- F2-3　For [third-party report], identify when litigation was reasonably contemplated and whether its dominant purpose was that litigation.
- F2-4　Confidentiality alone does not protect [a relevant document] from discovery.
- F2-5　Seek controlled inspection if commercial sensitivity warrants it.
*规则与依据*
- F2-6　Privilege over information is waived where the party authorises counsel to share that privileged information with the Director of Legal Aid (MK v Director of Legal Aid).
*条件与测试*
- F2-7　A copy of an unprivileged original can become privileged only if it was created for litigation or seeking advice and the party never had possession of the original (Sumitomo Corporation v Credit Lyonnais Rouse Ltd).
*例外*
- F2-8　Evidence is still admissible if its exclusion would act as a cloak for perjury, blackmail or other unambiguous impropriety (Unilever v Proctor & Gamble; Libertarian Investments v Hall).
- F2-9　Express consent to the use of privileged material may be limited to a specific purpose only, and privilege still attaches apart from that purpose (CITIC Pacific v SJ).
*后果*
- F2-10　Deliberately using privileged material in court causes loss of privilege over that material and other information relating to the same subject matter (Great Atlantic Insurance v Home Insurance).
- F2-11　A party who sues its legal representatives for professional negligence loses legal professional privilege (Paragon Finance v Freshfields).
- F2-12　Privilege is lost when the privileged material ceases to have a confidential character.
- F2-13　Where a party comes into possession of privileged material, privilege may be lost even without the knowledge or consent of the other party, subject to argument on inadvertent discovery.

**常见错误**
- 区分每个附件及原件。
- 仅盖 Confidential 不够。
- 表列时说明拒绝理由，不泄露法律意见。

**范文**

**【客户为索取法律意见】**

List [文件名称] in Schedule 1, Part 2. The confidential communication from [谁给谁] sought legal advice. Claim legal advice privilege and object to inspection.

**【原有商业附件】**

List [文件名称] in Schedule 1, Part 1. It was prepared on [制作日] for [商业目的如例行检验], before litigation was contemplated on [可合理预期诉讼日]. Forwarding it to solicitors did not confer privilege (Ventouris v Mountain).

**【内部不利文件】**

List [文件名称] in Part 1. Its adverse contents make it material. The confidentiality marking alone gives no privilege.

**【主要目的为已预期诉讼】**

Claim litigation privilege in Part 2. Proceedings were reasonably contemplated by [可合理预期诉讼日], and obtaining evidence for them was the dominant purpose of [文件名称].




> **事实改变时**　If the report was commissioned later, identify its dominant purpose at creation. Its date alone will not establish litigation privilege.

**连带考点**：F0 · F1 · F3 · F4 · I3 · M2
<!-- END:compiled F2 -->

### F3 检视、真实性及使用

> **本块回答**：对方要求查阅文件时怎么办、已披露文件能否用在别的案件。清单所列的送达查阅通知；诉状中特别提及的适用四日规则；他用受隐含承诺限制。

**判断次序**
- 对方要求查阅哪一类文件？
 - 清单所列 → 随清单送达查阅通知（抄 F3-1）；有特权反对的指明（抄 F3-3）；整段答案见下方范文「清单所列」
 - 诉状中特别提及的文件 → 依 r.10 要求查阅，对方须在 4 日内回复（抄 F3-2）；整段答案见下方范文「在诉状中提及」
 - 对方拒绝查阅 → 可向法院申请（抄 F3-7）
- 对文件真伪有争议吗？查阅后或查阅期届满后（取较迟者）21 日内，依 O.27 r.4 发出通知（抄 F3-4）；详细看 F11
- 想把对方披露的文件用在别处吗？
 - 只能用于本案，其他用途须法院解除承诺（抄 F3-10、F3-5）；整段答案见下方范文「想用在另一宗案」
 - 文件已在公开聆讯中宣读或引用 → 承诺不再适用（抄 F3-6）
 - 申请解除 → 只在特殊情况下，须有充分理由（抄 F3-8）；准许过的例子见 F3-9

**情形区分**：清单所列；在诉状中提及；想用在另一宗案。下面范文按这些情形分段。

<!-- BEGIN:compiled F3 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0E.1 披露 ≠ 查阅（CO08；答题块原文，深查看该节）

**题面信号**：收到清单、诉状提及信件，客户想外传披露文件。

**给分句**
- F3-1　Serve the inspection notice with the list under O.24 r.9.
- F3-2　For a document specifically referred to in [pleading], request inspection under r.10 and require a reply within four days.
- F3-3　Identify any privilege objection.
- F3-4　If authenticity is disputed, serve notice under O.27 r.4 within 21 days after inspection or expiry of the inspection period, whichever is later.
- F3-5　Do not use a compulsorily disclosed document in another action without first establishing release or obtaining leave.
- F3-6　Any undertaking, express or implied, not to use a disclosed document for purposes other than those of the proceedings ceases to apply once the document has been read to or by the Court, or referred to, in open court (O.24 r.14A).
- F3-7　If inspection is refused, the other party may apply to the Court for inspection (O.24 r.11).
- F3-8　The Court has inherent jurisdiction to release a party from the implied undertaking in exceptional circumstances, but release is rare and the applicant must show cogent and persuasive reasons and special circumstances by summons (SJ v FTCW; Miller v Scorrey; Techtronic v Fauteux).
- F3-9　Release has been allowed for use in foreign parallel proceedings involving the same claim, in other proceedings assisting tracing of the property in the original proceedings, and where the public interest in combating serious extra-territorial fraud prevails (Unicredit Bank Austria v Dragon Wise Trading).
- F3-10　Disclosed documents and information derived from them may be used only in these proceedings; any other use, such as publicity, requires release by the court or prior use in open court, and breach is a contempt of court.

**期限句**
- F3-T1　A party who has served a list of documents on any other party, whether in compliance with rule 2 or with an order under rule 3 , must allow the other party to inspect the documents referred to in the list (other than any which he objects to produce) and to take copies thereof and, accordingly, he must when he serves the list on the other party also serve on him a notice stating a time within 7 day 　Master 期限表「文件检视」行（期限表；算日按 Master「算日方法」八步）
- F3-T2　If before the expiration of 21 days after inspection of the documents specified in a list of documents or after the time limited for inspection of those documents expires, whichever is the later, the party on whom the list is served serves on the party whose list it is a notice stating, in relation to any document specified therein, that he does not admit the authenticity of that document and requ 　Master 期限表「真实性与 interrogatories」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- O.27 r.4 真实性异议一般在实际检视与期满较迟日起 21 日内提出。
- 真实性不等于内容属实。
- 另案使用须查 implied undertaking 及解除。

**范文**

**【清单所列】**

The list served on [清单送达日] should be accompanied by notice specifying inspection on [检视日期] within the seven-day period under O.24 r.9.

**【在诉状中提及】**

Request inspection of [正文提及文件名称] under O.24 r.10. Require a reply by [书面请求后4日期限] specifying arrangements by [回复后7日内的日期] or the precise objection.

**【想用在另一宗案】**

Do not use [正文提及文件名称] for that collateral purpose merely because inspection has occurred. Check whether the implied undertaking has been released and seek leave where necessary.




> **事实改变时**　Production for inspection does not release the recipient from the implied undertaking. Seek permission before using the document for collateral publicity.

**连带考点**：A6 · B8 · E2 · F1 · F2 · F6 · F10 · G8 · I2 · J2 · L4 · M1 · Master「算日方法」
<!-- END:compiled F3 -->

### F4 特定披露

> **本块回答**：怀疑对方漏了文件时如何强制其披露。先书面要求再以誓章支持申请特定披露；申请须说明文件存在或曾存在的根据，过宽的要求会被拒。

**判断次序**
- 要求对方披露漏列的文件吗？
 - 先书面提出具体要求，再依 O.24 r.7 申请特定披露（抄 F4-1）；要求对方以誓章说明持有或曾持有什么、缺失的文件去了哪里（抄 F4-4）
- 申请要满足什么？
 - 文件与诉状已有的争议有关，不能用来看看能否提出新指控（抄 F4-7、F4-13）；申请人要满足 Peruvian Guano 的相关性标准（抄 F4-8）
 - 有理由相信文件存在或曾存在于对方手中（抄 F4-2）；可从情况或商业惯例推断（抄 F4-9）
 - 命令是公正处理案件或节省讼费所必需的，并合乎比例（抄 F4-3、F4-10）
 - 至少按类别指明所要的文件（抄 F4-12）；整段答案见下方范文「有根据的缺漏」
- 对方的要求太宽（例如所有往来信件）→ 以不合比例、与争议无关为由反对（抄 F4-5）；法院可拒绝压迫性的大量文件申请，也会考虑保密性（抄 F4-11）；整段答案见下方范文「过宽」
- 已有披露命令太宽、难以遵从 → 可申请收窄（抄 F4-6）
- 对方同意要求 → 整段答案见下方范文「同意要求」

**情形区分**：有根据的缺漏；过宽；同意要求。下面范文按这些情形分段。

<!-- BEGIN:compiled F4 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0F.2 Specific discovery（CO08；答题块原文，深查看该节）

**题面信号**：对方漏列销售账簿，客户要求过去十年所有通信。

**给分句**
*答题主线*
- F4-1　Seek specific discovery of [defined class and dates] under O.24 r.7 after a focused written request.
- F4-2　The reference in [invoice] gives grounds to believe the records exist or existed in D’s possession, custody or power.
- F4-3　They go directly to [net profits] and would avoid [expense].
- F4-4　Ask for an affidavit stating what is or was held and what became of missing documents.
- F4-5　Resist the wider demand for all correspondence as disproportionate and unrelated to the issues.
*规则与依据*
- F4-6　An earlier discovery order may be narrowed where it is too wide and compliance has proved difficult, but variation may be refused where the Court declines to review its discovery decision in the same application (Chan May May v Raymond Yu; Bruce James Stinson v Gu Ming Gao).
*条件与测试*
- F4-7　Specific discovery must relate to an issue already identified in the pleadings and cannot be used to seek documents merely to see whether an allegation can be pleaded.
- F4-8　The burden is on the applicant to satisfy the Peruvian Guano test, and discovery solely for impeaching the credit of the opposite party and giving him a bad name will not be ordered.
- F4-9　Existence may be established by probability arising from the surrounding circumstances or specific facts, such as whether business practice suggests that a type of document would exist (Union Bank of India v General Nice Resources).
- F4-10　The order must be necessary either for fairly disposing of the matter or for saving costs, taking into account cost effectiveness, expeditious disposal, proportionality, procedural economy and fairness (O.24 r.8(2); Sunny Tadjudin v Bank of America NA).
- F4-11　The Court may refuse an oppressive application for a massive class of documents and may also take into account whether the documents are confidential in nature (Tullett Prebon v Chan Yeung Fong).
- F4-12　An application for specific discovery must identify the documents sought at least by a class or category.
*例外*
- F4-13　A party cannot construct relevance by pleading everything; no specific discovery is allowed on a pleaded averment which, on proper analysis, is irrelevant to the cause of action or defence (Allington Investments v First Pacific Bancshares).

**常见错误**
- 用已见附件、账项或法定义务证明。
- 若已宣誓否认，要指出客观矛盾。
- 不能笼统搜证。

**范文**

**【有根据的缺漏】**

Write first requesting [所需文件类别] for [限定起止日]. If refused, apply under O.24 r.7 with an affidavit. The reference in [出现该文件的原始账项或附件名] supports the belief that D holds or held them. They bear directly on [诉状争议项目] and would avoid reconstructing the figures at trial.

**【过宽】**

Resist the request for all correspondence. Restrict it to [所需文件类别] during [限定起止日]. Require proof of necessity for fair disposal or saving costs.

**【同意要求】**

Identify on affidavit what was held and what became of missing documents. Discovery and providing copies for inspection are separate steps. D complies by serving a supplemental list of documents, or an affidavit stating that no such document exists or has ever been in its possession, custody or power.




> **事实改变时**　If no responsive document was ever held, say so on oath and explain the search. Discovery of a class is distinct from immediate delivery of copies.

**连带考点**：F1 · F2 · F7 · F9 · F10 · F12 · H1 · J2 · L4 · M4
<!-- END:compiled F4 -->

### F5 第三方资料

> **本块回答**：资料在案外人手上时能否取得。参与不法交易的中介可用 Norwich Pharmacal 命令取得识别资料；纯粹证人的用证人传票；程序步骤框架按次序写。

**判断次序**
- 资料在谁手上？
 - 参与了不法交易的中介（例如银行）→ 申请 Norwich Pharmacal 命令，取得识别不法者的资料（抄 F5-1、F5-2、F5-3）；整段答案见下方范文「参与交易的中介」
 - 这个命令只取得资料，不冻结账户，也不确定实益拥有权（抄 F5-4、F5-5）；常见例子见 F5-6
 - 说明其他查询为何失败，只要求必要的资料，并提出支付合理的遵从费用（抄 F5-R1、F5-10）
 - 只是独立证人 → 不适用 Norwich Pharmacal；整段答案见下方范文「只是独立证人」
- 起诉前要取得将来对方或第三方的文件吗？
 - 依法例第 41 条以原诉传票申请，第 42 条以传票申请，都要附誓章（抄 F5-7）；只限与可能的申索直接相关、可能作为证据使用的文件（抄 F5-9）
 - 第三方依法定机制披露，不违反个人资料私隐条例（抄 F5-8）

**情形区分**：参与交易的中介；只是独立证人。下面范文按这些情形分段。

<!-- BEGIN:compiled F5 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0F.7 诉前与第三方披露（CO08；答题块原文，深查看该节）

**程序步骤框架**（「怎样取得第三方手中资料」题按步编号写）

【Norwich Pharmacal 命令】

> (1) Show that the respondent ([银行／中介]) was mixed up in the wrongdoing, even if innocently — a mere independent witness is not enough. (2) Explain why other means of inquiry have failed, and confine the request to the information necessary to identify the wrongdoer or trace the funds. (3) Offer to pay the respondent's reasonable compliance costs. (4) Note the limits: the order gives information only — it does not freeze accounts or determine beneficial ownership.

【起诉前披露】

> For pre-action documents, apply by originating summons under s.41 (against the prospective party) or by summons under s.42 (against a third party), supported by affidavit; only documents directly relevant to the likely claim and likely to be evidence will be ordered. Statutory disclosure by a third party does not breach the Personal Data (Privacy) Ordinance.

**题面信号**：银行知道收款户身份，未能识别被告，或诉前需文件。

**给分句**
- F5-1　Seek a Norwich Pharmacal order against [intermediary] for [specific identifiers].
- F5-2　The transfers disclose an arguable wrong.
- F5-3　By processing them the intermediary became involved and holds information needed to identify the wrongdoer.
- F5-4　The order obtains information.
- F5-5　It neither freezes the account nor establishes beneficial ownership.
- F5-6　Typical Norwich Pharmacal situations include disclosure by customs officers of importers, by an internet service provider of users distributing copyright material, or by banks or professionals of the whereabouts of money for tracing (Bankers Trust v Shapira).
- F5-7　A section 41 application is made by originating summons and a section 42 application by summons, each with a supporting affidavit; for section 41 the affidavit must state why the respondent is likely to become a party, and otherwise the basis is the same as specific discovery (O.24 r.7A).
- F5-8　Disclosure by a third party under the statutory mechanism does not contravene the Personal Data (Privacy) Ordinance (Tse Lai Yin Lily v IO of Albert House).
- F5-9　Pre-action discovery is limited to documents directly relevant to an issue arising or likely to arise out of the potential claim and likely to be relied on in evidence or to support or adversely affect a party's case; it is narrower than the Peruvian Guano test (HCO s.41(2)).
- F5-10　An applicant for a Norwich Pharmacal order usually has to pay the respondent's costs of complying with the order.

**后果句**
- F5-R1　Explain why [other enquiries] failed, limit disclosure to what is necessary and offer reasonable compliance costs.

**常见错误**
- 单纯证人不够。
- 诉前或非当事人另核 HCO ss.41–42 的适用要求。
- 仅需审讯出示考虑 subpoena。

**范文**

**【参与交易的中介】**

Seek a Norwich Pharmacal order against [交易中介姓名]. By processing [收款流水号] it became involved in the apparent wrong. After [已无果的查询] failed, the information in [索取的开户或转账资料] is needed to identify the defendant. Confine disclosure to those records and offer reasonable compliance costs.

**【只是独立证人】**

[交易中介姓名] merely witnessed the event. Consider non-party production or a subpoena instead. A disclosure order would not freeze funds or establish title.




> **事实改变时**　If the bank is merely a witness, identify a proper production route. Do not turn the request for information into a restraint on the bank’s own property.
<!-- END:compiled F5 -->

### F6 质问与不遵从

> **本块回答**：想要对方承认事实或回答问题时用质问还是披露。索要事实承认用质问，索要文件用披露程序；不遵从的按制裁路径处理。

**判断次序**
- 想要对方回答什么？
 - 要对方承认某项重要事实 → 发出针对性的质问（抄 F6-1）；对方承认后可省去证人或其他证明（抄 F6-2）；整段答案见下方范文「索事实」
 - 其实是要对方的文件 → 用披露程序（看 F4）；整段答案见下方范文「其实索文件」
- 质问的规则
 - 可就双方之间的任何争议发出（抄 F6-9）；须与诉状中的争议有关，符合与披露相同的相关性标准（抄 F6-5）
 - 不能用来问对方怎样证明其案、盘问对方，或范围不清的问题（抄 F6-6）
- 代表收到质问的一方 → 在 14 日内对压迫性或无关的问题提出反对（抄 F6-3）；须以誓章在质问所定的时间内回答（抄 F6-10）；整段答案见下方范文「答辩方」
- 对方不回答 → 未经法院命令的质问，可申请剔除或入判等制裁（抄 F6-7）；已有命令的，可控以藐视法庭（抄 F6-8）
 - 命令可只送达对方律师；律师收到命令须通知客户，否则本人也可被交付羁押（抄 F6-11）
- 对方另外违反披露指示 → 依 O.24 r.16 申请遵从，定明期限和适当制裁（抄 F6-4）

**情形区分**：索事实；答辩方；其实索文件。下面范文按这些情形分段。

<!-- BEGIN:compiled F6 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0F.8 Interrogatories（CO08；答题块原文，深查看该节）

**题面信号**：证明某项事实可以省去证人，对方却拒答或拒交文件。

**给分句**
- F6-1　Serve a focused interrogatory asking whether [material fact] occurred.
- F6-2　An admission would remove the need for [witness or proof].
- F6-3　The recipient should challenge oppressive or irrelevant questions within the applicable 14-day period.
- F6-4　For a separate breach of a discovery direction seek compliance under O.24 r.16, with a precise deadline and proportionate sanction if necessary.
- F6-5　Interrogatories are allowed where they seek information relating to an issue between the parties as revealed in the pleadings, satisfy the same relevance test as discovery, and are necessary for disposing of the matter fairly or for saving costs (O.26 r.1(1)).
- F6-6　Interrogatories cannot be used to obtain information on how the party is to prove its case, to cross-examine the other party on a particular point, or where the extent of the questions is oppressive.
- F6-7　If interrogatories served without a court order are not answered, the issuing party may apply for sanctions such as striking out the action or entering judgment, and the Court considers all the circumstances in deciding what is just (O.26 r.6(1); Hui Sui Hop v Ng Chiu Construction).
- F6-8　If ordered interrogatories are not answered, the receiving party may be cited for contempt (O.26 r.6(2)).
- F6-9　A party may serve on any other party interrogatories relating to any matter in question between them (O.26 r.1(1)); interrogatories may be served twice without leave, objection is taken within 14 days, and at least 28 days is allowed for the answer on affidavit.
- F6-10　Unless the Court orders variation or withdrawal, the receiving party must answer each interrogatory by affidavit within the time stated in the interrogatories, which must allow at least 28 days from service (O.26 rr.2(2), 3(2)).
- F6-11　Service of an order to answer interrogatories on the party’s solicitor is sufficient to found an application for committal, although the party may show that he had no notice or knowledge of the order; a solicitor who without reasonable excuse fails to notify the client of the order is himself liable to committal (O.26 r.6(3)–(4); the same applies to discovery orders under O.24 r.16(3)–(4)).

**常见错误**
- 不得借 interrogatories 打探证据、特权或盘问。
- 已触发 unless 后改走 relief，不重复申请普通延期。

**范文**

**【索事实】**

Ask by interrogatory whether [待确认的单一事实]. An admission would dispense with [可省下的证人或报告]. Following service on [质问送达日], allow at least 28 days for an answer on affidavit by [宣誓答复日期] under O.26.

**【答辩方】**

Apply by [反对期限] to challenge the oppressive questions. They demand the evidence by which the case will be proved rather than a necessary admission of fact.

**【其实索文件】**

Use discovery for the underlying records. For failure to comply with an existing discovery direction seek an order under O.24 r.16.




> **事实改变时**　If the answer sought is a transaction date, ask for the fact. If what matters is the supporting ledger, seek discovery of that record.

**连带考点**：A6 · B8 · F3 · F10 · L4 · M1 · Master「算日方法」
<!-- END:compiled F6 -->

### F7 新证人与传闻

> **本块回答**：新发现的证人证据怎么固定、传闻证据怎么处理。亲眼所见的尽快取得签署的证人陈述；转述他人话语的分清见闻并处理传闻通知。

**判断次序**
- 新证人知道的是什么？
 - 自己亲眼看见的 → 现在取得他签署的证人陈述（抄 F7-1），陈述须有证人签署的真实性陈述（抄 F7-6）；整段答案见下方范文「自己看见」
 - 转述别人说的话 → 分清他看见的和听见的，写明说话人、原话和情况（抄 F7-2）；要用来证明内容属实的，处理传闻通知和证据分量，尽量传召说话人本人（抄 F7-3）；整段答案见下方范文「转述他人」
- 证人陈述的交换期已过吗？
 - 是 → 依 O.38 r.2A 申请许可，附陈述并解释时间（抄 F7-4）；提出让对方回应和盘问，又不影响审讯日期（抄 F7-5）；整段答案见下方范文「已过交换期」
 - 法院在「所有相关证据都应摆在法庭前」与对方受到的损害之间衡量（抄 F7-9、F7-10）；临近审讯才提出的，须有很强的理由（抄 F7-11）
 - 不按指示提交证人陈述 → 可能不准传召证人、要付讼费，甚至申索或抗辩被剔除（抄 F7-12）
- 审讯时：事实须由证人出庭口头证明（抄 F7-7）；证人要出庭采纳陈述并接受盘问（抄 F7-8）；最终没有传召的证人，其陈述不予考虑（抄 F7-13）

**情形区分**：自己看见；转述他人；已过交换期。下面范文按这些情形分段。

<!-- BEGIN:compiled F7 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0G.4 事实证人陈述（CO08；答题块原文，深查看该节）

**程序步骤框架**（「应循什么步骤启用证人证据」题按步编号写，每步一两句）

【交换期已过／临近 CMC 或审讯才发现新证人】

> (1) Finalise the witness statement of [证人] confined to what he saw or heard himself, signed with a statement of truth. (2) Apply for leave under O.38 r.2A to adduce the statement out of time, exhibiting the statement and explaining when and how the witness was discovered ([时间解释]). (3) Offer the other side a fair opportunity to answer the evidence and to cross-examine, proposing arrangements that do not disturb the trial date. (4) The court weighs the principle that all relevant evidence should be before it against the prejudice to the other side; the closer to trial, the stronger the reason required. (5) Non-compliance with directions on witness statements may bar the evidence and attract costs sanctions.

【传闻内容】

> Separate what the witness saw himself from what others told him; for the latter, identify the speaker, the exact words and the circumstances ([说话人／原话]). If the hearsay is tendered for its truth, serve the required hearsay notice and address weight; wherever possible call the original speaker instead.

**题面信号**：证人陈述交换后出现新证人，转述他人说过的话（传闻）。

**给分句**
*答题主线*
- F7-1　Take the new witness’s signed statement now.
- F7-2　Distinguish what he saw from what he heard and identify the speaker, exact words and circumstances.
- F7-3　If relying on the truth of the statement, address civil hearsay notice and weight and try to call the speaker.
- F7-4　If exchange has passed, seek leave under O.38 r.2A with the proposed statement and explain the timing.
- F7-5　Offer responsive evidence and cross-examination without losing the trial date.
*规则与依据*
- F7-6　A witness statement must include a statement of truth signed by the witness (O.41A).
- F7-7　Subject to the rules, the Evidence Ordinance and other written law, any fact required to be proved at the trial of an action begun by writ by witness evidence shall be proved by oral examination of the witnesses in open court (O.38 r.1).
- F7-8　Witness evidence will not be admissible unless the witness attends trial to give evidence, usually by adopting his witness statement and then being cross-examined and re-examined.
*条件与测试*
- F7-9　In deciding whether to permit a late or additional witness statement, the Court balances the public interest in ensuring that all relevant evidence is before it against the prejudice likely to be caused by the additional statement, particularly if filed late.
- F7-10　Prejudice includes potential disruption of trial, prejudice to other parties and inconsistency with the CJR's underlying objectives; usually no prejudice arises if the other party can be sufficiently compensated by a suitable adjournment and additional costs.
- F7-11　Very strong grounds or exceptional reasons are required to persuade the Court to allow a new witness statement at a late stage, such as late discovery of relevant evidence or a strong fraud case defective because of the incompetence of previous legal representatives.
*后果*
- F7-12　Failure to file witness statements in accordance with the Court's directions may result in an order barring the party from calling witnesses, an order for costs, or striking out of the claim or defence (O.32 r.11B; Chow Kwok Fai v Waysuntone Communication Ltd).
- F7-13　If a witness is ultimately not called at trial, the Court will not consider that witness's statement.

**期限句**
- F7-T1　Master 期限表「Witness statements／exper」行（期限表；算日按 Master「算日方法」八步）：O.38 r.2A 及专家 directions：按命令日期，无固定 56 日 实际交换、专家会谈及 joint statement 分别登记；O.38 r.2A 法院指定交换期不得按 O.3 r.5(3) 私延

**常见错误**
- 若用原话证明内容，处理 hearsay 通知、来源、无法传召理由及权重。
- 提议让对方补证及盘问。

**范文**

**【自己看见】**

Take [新证人姓名]’s signed statement now. The direct observation that [亲眼所见事实] is evidence from personal knowledge.

**【转述他人】**

[新证人姓名] can prove that [说话者] said “[原话]”. If tendered for its truth, address civil hearsay notice, the ability to call [说话者] and the weight of the account.

**【已过交换期】**

The witness only came forward on [获悉证人的日期], after exchange on [原交换日]. Seek leave under O.38 r.2A with the statement. Explain the timing and offer responsive evidence and cross-examination without losing trial.




> **事实改变时**　The witness can prove what he personally heard. If the statement is used to establish the truth of the words, address the hearsay route separately.

**连带考点**：B8 · C4 · C6 · F0 · F1 · F4 · F8 · F10 · F12 · G7 · H1 · J3 · Master「算日方法」
<!-- END:compiled F7 -->

### F8 专家与第二意见

> **本块回答**：能否聘请专家、报告有问题怎么办、能否换专家。专家证据须经许可且限于必需范围；报告有缺陷先要求澄清；程序步骤框架按次序写。

**判断次序**
- 能不能用专家证据？
 - 须经法院许可或各方同意（抄 F8-14）；要证明专家证据对解决诉状中的争议是必需、相关并有证明价值的（抄 F8-6、F8-8）；范围要公平合乎比例（抄 F8-7）
 - 专家要有相关专长；没有正式资格不一定致命，但只是从事某行业不等于有专长（抄 F8-9）；法院可在审讯前裁定报告是否可接纳（抄 F8-17）
 - 专家对法院负首要责任，须声明受行为守则约束，报告要有真实性陈述（抄 F8-18）
- 单一共同专家
 - 法院在符合公正利益时可以委任，即使一方不同意（抄 F8-10）；适用于争议窄、金额低、属已确立的知识领域等情况（抄 F8-11）
 - 对单一共同专家的报告不满意吗？
 - 先要求他澄清，并提供所依据的假设（抄 F8-1）；整段答案见下方范文「先要求澄清」
 - 澄清后仍有实质的方法缺陷 → 依 O.38 申请许可另聘专家，说明利益、迟延和费用（抄 F8-2）；披露拟聘专家过往的关系，并证明其专长和独立性（抄 F8-3）；整段答案见下方范文「缺陷仍未消除」
 - 法院会考虑争议性质、专家问题的数目等（抄 F8-12、F8-13）；只是结果不理想，不足以另聘（抄 F8-4）
 - 只想私下咨询专家 → 整段答案见下方范文「只是私下咨询」
 - 安排交换报告、专家会议和同意或不同意事项的陈述（抄 F8-5）
- 后果：报告超出法院认为适当的范围，可被剔除（抄 F8-15）；专家严重失职的，可被判付对方讼费（抄 F8-16）

**情形区分**：先要求澄清；缺陷仍未消除；只是私下咨询。下面范文按这些情形分段。

<!-- BEGIN:compiled F8 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0G.5 专家证据（CO08；答题块原文，深查看该节）

**程序步骤框架**（「怎样确保专家报告获接纳／怎样质疑 SJE」题按步编号写）

【确保己方专家报告可获接纳】

> (1) Obtain the court's leave or the parties' agreement before adducing expert evidence, showing that it is necessary, relevant and probative of the issues on the pleadings, and proportionate in scope. (2) Instruct an expert with relevant expertise in [争议领域]: practising a trade alone is not expertise, though formal qualifications are not indispensable; disclose any past relationship with the expert. (3) Ensure the report acknowledges the expert's overriding duty to the court, compliance with the code of conduct, and contains a statement of truth. (4) Follow the directions for exchange of reports, the experts' meeting and the joint statement of matters agreed and disagreed.

【质疑单一共同专家并另聘专家】

> (1) Write to the single joint expert asking him to clarify [缺陷点] and to state the assumptions relied on. (2) If a material methodological defect remains, apply for leave under O.38 to instruct a further expert, explaining the interests at stake, the delay and the costs; show the proposed expert's expertise and independence. (3) A mere unwelcome conclusion is not enough; the court considers the nature of the dispute and the number of expert issues. (4) If only a private consultation is wanted, no leave is needed, but the consulted opinion cannot be adduced without leave.

**题面信号**：对方拟依赖专家报告，或客户想另聘专家；拟用的专家是否真有相关专长（如名人评论员只作目视检查）、是否独立，或对单一共同专家的意见不满。

**给分句**
*答题主线*
- F8-1　Ask the single joint expert to explain [stale comparables and omitted characteristics] and supply the underlying assumptions.
- F8-2　If the answers leave a material methodological gap, seek permission under O.38 to rely on a further expert, addressing the stakes, delay and cost.
- F8-3　Disclose [candidate’s prior dealings] and demonstrate specialised expertise and independence.
- F8-4　A disappointing figure alone does not justify duplication.
- F8-5　Provide for exchange, a joint meeting and a statement of agreement and disagreement.
*条件与测试*
- F8-6　The party seeking expert evidence must show that it is required to resolve a live issue between the parties as revealed from the pleadings (China Gold Finance Ltd v CIL Holdings Ltd).
- F8-7　The scope of expert evidence must be no more than fair and proportionate and must be consistent with the underlying objectives of the CJR (Pak Ko Batteries Factory Ltd v New Leader Battery Industry Ltd).
- F8-8　Leave to admit expert evidence will be granted only if the party shows that the evidence is necessary, relevant and of probative value (Chan Kwok Ming v Hitachi Service Co Ltd; Ip Sau Lin v Hospital Authority).
- F8-9　The expert must have the relevant expertise; lack of formal qualification may not be fatal in some trades, but working in a particular trade does not itself equate to sufficient expertise.
- F8-10　Even if a party disagrees, the Court may appoint a single joint expert where satisfied that it is in the interests of justice after considering matters including the identifiability, nature and controversy of the issues, the claim value compared with separate expert costs, expenses already incurred and difficulties in selection, instructions or facilities; the objecting party must first have a reasonable opportunity to show cause (O.38 r.4A(4)–(6)).
- F8-11　A single joint expert is useful where the outstanding issue is narrow, the claim value is low, the issue falls within a substantially established area of knowledge, a complex claim needs a lead expert to summarise the parties' experts, or the claim is a personal injuries claim.
- F8-12　After a single joint expert has been appointed and his report read, the Court may allow a party to call its own expert to refute the single joint expert if the party's dissatisfaction is not fanciful (Daimler AG v Leiduck).
- F8-13　In deciding whether parties may instruct their own experts to refute a single joint expert, the Court considers the nature of the dispute, the number of expert issues, the reasons for a second expert, the amount at stake, the effect on the trial, delay in applying, delay to the trial, other special features and overall justice to the parties.
*例外*
- F8-14　Except with the leave of the Court or where all parties agree, no expert evidence may be adduced at the trial or hearing (O.38 r.36(1)).
*后果*
- F8-15　If an expert report goes beyond the scope of expert evidence the Court thinks appropriate, the offending paragraphs or even the whole report can be struck out.
- F8-16　An expert may be ordered to pay the opposite party's costs where there has been gross dereliction of his duty as an expert (Philips v Symes (No.2)).
*期限与程序*
- F8-17　The court may rule on the admissibility of an expert report before trial: it asks whether the expert has genuine expertise in the relevant field (industry experience or public profile is not sufficient), whether the expert is truly independent, and whether the report stays within the permitted scope (Wong Hoi Fung).
- F8-18　The expert’s overriding duty is to help the court on matters within his expertise; he must be supplied with and declare that he is bound by the Code of Conduct, and his report must contain the required statement of truth (O.38 rr.35A, 37B–37C).

**常见错误**
- 不满数字不足。
- 核独立性、过往交易、专长、Code of Conduct、报告交换与会议。
- 私聘咨询不等于可呈堂。

**范文**

**【先要求澄清】**

Ask the joint expert why page [报告页码] uses comparables from [使用的旧数据日期] and makes no adjustment for [遗漏属性如材质或成色]. Request the underlying data and a supplementary calculation. Disappointment with the valuation alone is insufficient.

**【缺陷仍未消除】**

Seek permission under O.38 to rely on further evidence specifically about [遗漏属性如材质或成色]. Explain the value in dispute, cost and timetable. Disclose [拟聘专家姓名]’s [过往交易关系] and demonstrate specialist knowledge and independence.

**【只是私下咨询】**

Private advice from [拟聘专家姓名] may help frame questions. It does not by itself confer permission to adduce a second report.




> **事实改变时**　State which technical issue the second expert can resolve and how much delay the new report would cause. A different figure alone does not demonstrate a defect.

**连带考点**：C4 · C6 · C8 · F0 · F1 · F7 · F10 · G1 · G3 · I2 · I3 · I4 · J3 · J7
<!-- END:compiled F8 -->

### F9 清单不全与宣誓核实

> **本块回答**：对方披露清单整体不可靠时怎么办。可要求以誓章核实清单；时机须在案件管理传票发出前，已发出的按案件阶段分别处理。

**判断次序**
- 对方的清单整份不可靠，但说不出漏了哪一项吗？
 - 是 → 要求对方以誓章核实清单（抄 F9-1）；对方须在通知送达后 14 日内作出、存档并送达核实誓章（抄 F9-2），以 Form 27 核实 Form 26 的清单（抄 F9-3）
 - 要在发出案件管理传票之前提出；整段答案见下方范文「尚未发 CMS」；已发出的，见下方范文「已经发 CMS」；非一般案件见下方范文「非一般案件」
 - 能指出漏了某一类 → 说明相信对方持有的理由，依 r.7 申请较窄的命令（抄 F9-4），详见 F4
 - 清单、诉状或清单内文件显示对方必有未列的文件 → 可申请补充清单（抄 F9-5）

**情形区分**：尚未发 CMS；已经发 CMS；非一般案件。下面范文按这些情形分段。

<!-- BEGIN:compiled F9 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0F.1 对方清单不足时的两条补强路径对照（CO08；答题块原文，深查看该节）

**题面信号**：对方收到 list 后认为整份清单不可靠，没有指定单项遗漏。

**给分句**
- F9-1　Require verification of the list before the case management summons is taken out.
- F9-2　The recipient must make and file the verifying affidavit and serve a copy within 14 days of service of the notice under O.24 r.2.
- F9-3　Use Form 27 to verify the Form 26 list.
- F9-4　If a specific missing class is identifiable, state the grounds for believing it was held and seek the narrower order under r.7.
- F9-5　A party may apply for a Further and Better List of Documents if the list, the pleadings or the documents in the list show that the other party must have documents not yet disclosed (O.24 r.3(2)).

**期限句**
- F9-T1　(1) Subject to the provisions of this rule and of rule 4 , the parties to an action between whom pleadings are closed must make discovery by exchanging lists of documents and, accordingly, each party must, within 14 days after the pleadings in the action are deemed to be closed as between him and any other party, make and serve on that other party a list of the documents which are or have been in 　Master 期限表「自动披露」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 第三方程序、道路车辆碰撞诉讼中的被告及法定罚款案先核例外。
- 若已经宣誓及有反证，指明具体缺口再用 F4。

**范文**

**【尚未发 CMS】**

Require verification of the list of [清单交换日] before the CMS under O.24 r.2(7). Service of the notice on [核实通知送达日] requires the recipient to make and file the Form 27 affidavit and serve a copy by [通知后14日].

**【已经发 CMS】**

The CMS was taken out on [CMS 取出日或尚未发出]. The pre-summons notice route is no longer available. Seek directions and, if appropriate, targeted discovery of [遗漏的指定类别].

**【非一般案件】**

Check O.24 r.2 exceptions before asserting automatic discovery, particularly in third party proceedings and the specified collision and penalty claims.




> **事实改变时**　If the summons has already been taken out, explain why this notice procedure is no longer available and seek appropriate discovery directions.

**连带考点**：B8 · F4 · Master「算日方法」
<!-- END:compiled F9 -->

### F10 证人不愿作证

> **本块回答**：证人找不到或不配合时怎么办。下落不明的经披露程序追踪；找到但不肯的申请证人传票；需携文件的用 duces tecum；程序步骤框架按次序写。

**判断次序**
- 证人在哪里、配不配合？
 - 下落不明 → 透过针对性的披露或质问取得他最后为人所知的地址，并请他签署陈述（抄 F10-1）；整段答案见下方范文「下落未明」
 - 找到了但不肯作证 → 指出他能证明的重要事实，申请发出传召出庭的传票（subpoena ad testificandum）（抄 F10-R1、F10-6）
 - 取不到书面陈述的，法院可指示提供证人姓名和预计证言的摘要（抄 F10-8）
 - 要他带来文件 → 用要求出示文件的传票（subpoena duces tecum）（抄 F10-7）；要求比特定披露严格，须说明要取得的具体文件（抄 F10-9）；整段答案见下方范文「需携文件」
- 怎样发出传票？提交 praecipe 和授权文件，缴付费用和按金（抄 F10-2）；签发后 12 周内、出庭前至少 4 日亲自送达（抄 F10-3）；申请迟了的，法院会衡量迟延与证据的重要性（抄 F10-10）
- 交换过但没有使用的证人陈述 → 不自动成为证据（抄 F10-4）；不按指示交换证人陈述的，未经许可不能提出该证据（抄 F10-5）

**情形区分**：下落未明；找到但不配合；需携文件。下面范文按这些情形分段。

<!-- BEGIN:compiled F10 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0G.4 事实证人陈述（CO08；答题块原文，深查看该节）

**程序步骤框架**（「怎样确保证人出庭／带文件」题按步编号写）

【传召证人出庭】

> (1) Identify the material facts the witness can prove ([重要事实]). (2) File a praecipe with the authorising documents and pay the fee and deposit. (3) Serve the subpoena ad testificandum personally within 12 weeks of issue and at least 4 days before the hearing. (4) If the application is late, the court weighs the delay against the importance of the evidence. (5) If the witness's whereabouts are unknown, first obtain his last known address through targeted discovery or interrogatories.

【要求证人带文件】

> Use a subpoena duces tecum, specifying the particular documents required with precision; the test is stricter than specific discovery, so describe [具体文件] rather than categories.

**题面信号**：离职职员地址不明、对方交换 WS 后决定不叫该人。

**给分句**
- F10-1　Obtain the witness’s last known address through focused discovery or interrogatories and ask for a signed statement.
- F10-2　File the praecipe and authorising note and pay the required fee and deposit.
- F10-3　Serve personally within 12 weeks of issue and at least four days before attendance unless the court fixes a different period.
- F10-4　An unused exchanged statement is not automatically evidence.
- F10-5　A party who fails to comply with a direction for the exchange of witness statements is not entitled to adduce the evidence concerned without the leave of the Court (O.38 r.2A).
- F10-6　A witness who has given no witness statement, usually because he is unwilling, may be compelled to attend by a writ of subpoena ad testificandum; the Master or judge only filters the application preliminarily, and relevance may be shown by a solicitor’s written statement under O.38 r.2A(5).
- F10-7　A subpoena ad testificandum compels a witness to attend trial to give oral evidence, while a subpoena duces tecum requires the production of documents.
- F10-8　Where a party cannot obtain a written statement from an intended witness, the Court may direct that party to provide the witness's name and, unless otherwise ordered, a statement of the nature of the evidence intended to be adduced; such a solicitor's statement may demonstrate relevance for a subpoena (O.38 rr.2A(5), 14).
- F10-9　The requirements for issuing a subpoena duces tecum are more stringent than for specific discovery, and the party must explain the specified document to be obtained from the witness.
- F10-10　After the CJR, the Court should balance any delay in making the subpoena application against the significance of the intended evidence.

**后果句**
- F10-R1　If he refuses, identify the material facts he can prove and seek authority to issue a subpoena ad testificandum.

**期限句**
- F10-T1　Master 期限表「Witness statements／exper」行（期限表；算日按 Master「算日方法」八步）：O.38 r.2A 及专家 directions：按命令日期，无固定 56 日 实际交换、专家会谈及 joint statement 分别登记；O.38 r.2A 法院指定交换期不得按 O.3 r.5(3) 私延

**常见错误**
- 按高院 O.38 r.14(5) 交 praecipe、授权便条、500 元证人开支按金和费用。
- 对方不传唤不使其 WS 自动成为己方证据。

**范文**

**【下落未明】**

Seek [不合作证人姓名]’s last known address from [雇主或知址人] by targeted discovery or interrogatories. **【找到但不配合】**

Seek authority for a subpoena ad testificandum. File a praecipe with the authorising note, fee and HK$500 deposit under O.38 r.14(5). Serve personally on [拟亲送日], within twelve weeks of issue and at least four days before [出庭日] unless otherwise directed.

**【需携文件】**

Specify the required records in a subpoena duces tecum. Compelling attendance does not make a previously exchanged statement evidence by itself.




> **事实改变时**　A subpoena compels attendance. It does not compel a witness to adopt our account or remove the need to explain a late witness.

**连带考点**：A1 · A6 · B8 · F3 · F4 · F6 · F7 · F8 · F12 · H1 · I8 · L4 · M6 · Master「算日方法」
<!-- END:compiled F10 -->

### F11 争议文件真伪

> **本块回答**：文件真伪有争议时怎么确定举证位置。清单文件未在限期内否认的视为真实；要否认的依 O.27 发通知并要求审讯中证明。

**判断次序**
- 有争议的文件是哪一份？诉状中有没有否认其真伪？（抄 F11-1）
 - 清单所列的文件，未在诉状中或 21 日内以通知否认真伪 → 视为真实（抄 F11-6）
 - 诉状中没有否认 → 依 O.27 r.4 发出通知，指明文件、不承认其真伪、要求在审讯中证明（抄 F11-2）；期限从查阅或查阅期届满（取较迟者）起 21 日（抄 F11-3）；整段答案见下方范文「清单中已有，诉状未否认」
 - 诉状中已否认 → 整段答案见下方范文「诉状已否认真伪」
 - 收到对方依 r.5 发出的通知 → 送达后 21 日内回应，否则视为承认（抄 F11-4）；整段答案见下方范文「收到 r.5 通知」
- 承认文件是真的，只争内容是否属实 → 内容能否证明主张另行判断（抄 F11-5）；整段答案见下方范文「承认文件是真的，只争内容是否属实」

**情形区分**：清单中已有，诉状未否认；诉状已否认真伪；收到 r.5 通知。下面范文按这些情形分段。

<!-- BEGIN:compiled F11 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0E.2 真实性（CO08；答题块原文，深查看该节）

**题面信号**：对方持有的文件（招股书、签名、合约副本）被指伪造或被改动，客户想在审讯中争议真伪。

**给分句**
- F11-1　Identify the disputed version and check whether authenticity was denied in the pleading.
- F11-2　If not, serve notice under O.27 r.4 specifying the document, denying admission of authenticity and requiring proof at trial.
- F11-3　Calculate 21 days from the later of inspection and expiry of the inspection period.
- F11-4　For a separate notice under r.5 respond within 21 days of service to avoid deemed admission.
- F11-5　Determine separately whether the contents prove the allegation.
- F11-6　A document listed in a List of Documents is deemed authentic unless authenticity is disputed in the pleadings or by notice served within 21 days after inspection or after the time limited for inspection, whichever is later (O.27 r.4).

**期限句**
- F11-T1　If before the expiration of 21 days after inspection of the documents specified in a list of documents or after the time limited for inspection of those documents expires, whichever is the later, the party on whom the list is served serves on the party whose list it is a notice stating, in relation to any document specified therein, that he does not admit the authenticity of that document and requ 　Master 期限表「真实性与 interrogatories」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- r.4 未覆盖的文件，r.5 可于 setting down 后 21 日内要求承认真伪。
- 受通知者另有 21 日回应。
- 承认真伪不等于承认内容属实。

**范文**

**【清单中已有，诉状未否认】**

Serve a notice under O.27 r.4 identifying [争议版本名称及日期], denying admission of authenticity and requiring proof at trial. Compare [实际检视日] and [检视期限届满日]. The later date gives a deadline of [两日期较迟者加21日].

**【诉状已否认真伪】**

Authenticity of [争议版本名称及日期] has already been denied in the pleading. Preserve that issue and secure evidence of provenance.

**【收到 r.5 通知】**

For a document outside r.4, respond under r.5 by [另行 notice 送达后21日] or risk deemed admission. Authenticity and the truth of the contents remain different issues.


**【承认文件是真的，只争内容是否属实】**

[The opposing party] does not dispute that [争议版本名称及日期] is genuine. The deemed admission under O.27 r.4 concerns authenticity only; it does not admit that the contents of [争议版本名称及日期] are true. The accuracy of its contents will be challenged by witness [or expert] evidence at trial, so no notice under O.27 r.4 is required for that purpose.




> **事实改变时**　Even if authenticity is admitted, reserve the separate contention that the figures are inaccurate or the document does not bear the meaning alleged.

**连带考点**：A7 · B8 · D4 · D9 · F1 · G4 · I2 · Master「算日方法」
<!-- END:compiled F11 -->

### F12 证人在境外

> **本块回答**：证人在境外或将离港时证据怎么保全。离港前先取陈述；只需文件的与须亲自出庭的分别处理，可信性关键的争取口头作证。

**判断次序**
- 证人要离开香港吗？先在他离开前取得陈述，保全证据（抄 F12-1）
- 他的证据需要口头作证吗？
 - 只涉及文件 → 整段答案见下方范文「只须处理文书」
 - 需要到庭作证 → 找出需要口头证据的争议（抄 F12-2）；整段答案见下方范文「须到庭作证」
 - 用视像在香港的聆讯中作证 → 向法庭书记查询设施，征询各方意见，依 PD 29 尽快申请（抄 F12-3）；说明证人所在地、设施、节省的费用和盘问的保障（抄 F12-4）
 - 可信性是关键 → 处理远程作证对盘问的不利影响，提出他能亲自出庭的实际日期（抄 F12-5）；整段答案见下方范文「可信性关键」

**情形区分**：只须处理文书；须到庭作证；可信性关键。下面范文按这些情形分段。

<!-- BEGIN:compiled F12 (来源：[CO08] Evidence Preparation System - Discovery Witnesses and Experts.md 答题块，勿在此处修改) -->
**制度卡**：F 卡 · 0G.4 事实证人陈述（CO08；答题块原文，深查看该节）

**题面信号**：证人远行、只在假期回港，客户与证人是不同主体。

**给分句**
- F12-1　Preserve the evidence by taking a statement before departure.
- F12-2　Identify the issues requiring oral evidence.
- F12-3　For a video link at a Hong Kong hearing, check availability with the Clerk of Court, seek the parties’ views and apply promptly under PD 29.
- F12-4　Explain the witness’s location, proposed facilities, savings and safeguards for cross-examination.
- F12-5　If credibility is central, address the prejudice of remote testimony and offer realistic dates for attendance.

**常见错误**
- 说明重要性、信用争议、不能到庭原因、费用及对盘问的影响。
- 单名证人视频与整场 remote hearing 分开。
- 不要假设法院会为一名证人迁就审期。

**范文**

**【只须处理文书】**

[证人姓名] can give instructions from [所在地区]. Obtain a signed statement before [离港日]. Absence from Hong Kong does not itself prevent the solicitors from progressing the action.

**【须到庭作证】**

Apply early for a video link under PD 29. Check the Clerk’s availability, consult the other parties and explain how cross-examination on [其证言涉及的争点] can be conducted from [所在地区].

**【可信性关键】**

Personal attendance is preferable if the outcome turns on [证人姓名]’s credibility. Offer [可回港时间] but do not assume the court will move the trial to suit the witness.




> **事实改变时**　If cross-examination in person is important, explain which contested issue turns on credibility and how the proposed arrangements address it.

**连带考点**：F4 · F7 · F10 · H1
<!-- END:compiled F12 -->

## G　案管、违令与审讯

依据卡：CO11 · CO14

### G·0 主题规则总览（取自 G 卡，即 CO11）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- 从同一关闭日分算清单与 TQ。清单通常 14 日内交换，TQ 通常 28 日内存档并送达，同时提交适用的调解证书。
- 全部同意且均有律师代表，交 consent summons。分歧、被告缺卷或有人亲自诉讼，发 CMS。法院可书面给指示，并按需要另定 CMC。
- **按法院时表备审。** CMC、PTR 和 trial 是 milestone dates。各方须按指定日期出席；若要变更，须向法院证明 exceptional circumstances。
- **发现会迟延，先核延期路径。** §0D 说明法院如何延长或缩短期限（包括 retrospective leave）、何时可凭 written consent 延期，以及 *The Decurion* 和 *Zida* 如何处理迟延与 prejudice。
- **违令后先核实际制裁。** §0E 说明如何按 O.42 r.2(1) 和 PD 16.5 拟定 unless order。制裁依 O.2 r.4 自动生效后，违令方须从违令日起算 14 日内申请 relief from sanctions，并用证据回应 O.2 r.5 的十项因素。
- **排期、备册后开庭。** §0F 说明 PTR 的四项工作、Certificate of Counsel、setting down、Running List 与 Fixture List（含 Warned List）、A–E 文件册的 250 页及 72 小时要求、正审举证与缺席后果，以及 O.37 的 damages assessment。
- **双方同意后仍须法院批准。** 若各方提交 consent summons，法院会重视双方同意的 directions，但会拒绝不相称的安排。往届 *Li Shiu To v Li Shiu Tsang* HCA 416/2003 中，案件已可排两天审期，法院拒绝双方同意押后第二次 striking-out application，因为继续处理该申请会造成不相称的迟延。
- **当事人须先交自己的 TQ。** *Faith Bright* 中，法院拒绝听取没有提交 TQ 的当事人提出的 CMS；缺报者应补交并解释迟延。
- **原告不推动，被告可申请。** 若原告不交 TQ 或不发 CMS，被告可按 O.25 r.1(4) 自行发 CMS 或申请驳回。按往届例示，法院可依 r.1(5) 把驳回申请当作 CMS 处理，以便定下 directions。
- **原告在 CMS 摆明双方立场。** 原告可以写明双方均同意 28 日内交换 witness statements，但对中间申请时限分别主张 14 日和 28 日，并列明是否需要 CMC 的分歧。CMS 将争议交给法院；CMC 则是法院指定的管理会议。
- **实务命令的抬头仅写 "Order"**：不写命令内容描述。课件所载样本（"Order for case management conference"）与实务口径不符，不作范式；命令起草以 CO07 卡§3.3 为准。
- **和解意向在问卷上的申报义务**：问卷 Part A 就是要法院锁定各方调解立场与"何时材料足够调解"；无理拒绝于问卷中作应有的承认／同意，可受讼费制裁。

### G1 诉答关闭至 CMS

> **本块回答**　从关闭日并行算清单与 TQ。根据代表情况、是否收齐问卷及共识选择传票。

**判断次序**
- 先定诉答关闭日（看 C1），日期怎么数看 B8
- 诉答关闭后，各方有两项同时启动的工作：14 日内交换文件清单，28 日内提交并送达排期问卷，适用时连同调解证明书。TQ不得等文件披露完成才提交（抄 G1-1）；提交前各方先商议指示和时间表，但不得因此延迟提交（抄 G1-6）；整段答案见下方范文「问卷」
- 各方对指示都同意吗？
 - 全体有律师代表且全部同意，比较收齐后第 14 日与交卷期满日，取较早者（G1-2）。有人亲自诉讼则用 CMS（G1-3）。
 - 有分歧、被告缺卷或有人亲自诉讼 → 原告在收到所有问卷或期限届满（取较早者）后 14 日内发出案件管理传票（抄 G1-3），回讯日至少隔 14 日（抄 G1-4）；传票列明已同意的指示和各方对未同意事项的建议（抄 G1-7）；整段答案见下方范文「有分歧或缺答」
 - 没有交问卷的，法院可拒绝聆讯案件管理传票（抄 G1-10）
- 原告不推动案件 → 被告可发出案件管理传票或申请驳回诉讼（抄 G1-9）；法院可按公正条件驳回，或把申请当作案件管理传票处理（抄 G1-8）
- 不合适的暂准命令 → 在作出后 14 日内申请更改（抄 G1-5）

**情形区分**：问卷；全同意；有分歧或缺答。下面范文按这些情形分段。

<!-- BEGIN:compiled G1 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0B.2 每一步交什么文书、期限几天（CO11；答题块原文，深查看该节）

**题面信号**：对方未交问卷或双方只同意一部分指示。

**给分句**
- G1-1　File and serve the timetabling questionnaire by [close plus 28 days] with the mediation certificate where applicable. This period runs in parallel with the 14-day list-of-documents period; neither step waits for the other.
- G1-2　If all parties are represented and agree, P must file the consent summons by the earlier of [receipt of all defendants’ TQs + 14 days] and [expiry of their filing period] (PD 5.2 para.13).
- G1-3　If directions remain disputed, a defendant fails to file or a party acts in person, P must issue a CMS within 14 days after the earlier of receipt of all defendants’ TQs and expiry of their time to file and serve (PD 5.2 paras.16–17).
- G1-4　Allow at least 14 days to the return date.
- G1-5　Apply to vary any unsuitable order nisi within 14 days of its making.
- G1-6　Before filing the timetabling questionnaire, the parties must consult on the proposed case-management directions and timetable, without delaying filing (PD 5.2 para.8).
- G1-7　A case management summons must set out agreed directions and timetable as well as each party’s proposals for matters not agreed (PD 5.2 para.18).
- G1-8　On a defendant’s dismissal application, the court may dismiss on just terms or treat the application as a case management summons (O.25 r.1(5)).
- G1-9　If the plaintiff does not file a timetabling questionnaire or take out a case management summons, the defendant may take out a case management summons or apply to dismiss the action (O.25 r.1(4)).
- G1-10　The court may decline to hear a case management summons unless the timetabling questionnaire has been filed (Faith Bright Development Ltd v Ng Kwok Kuen).

**期限句**
- G1-T1　The CMS issued on [date] must be returnable no earlier than [date, at least 14 days later] (O.25 r.1(1B)). 　见期限册「Consent summons／CMS」。
- G1-T2　Each party must file and serve the TQ by [close + 28 days] under O.25 r.1(1). 　见期限册「TQ／调解」。
- G1-T3　Apply to vary the order nisi by [date of order + 14 days] or the directions become absolute (PD 5.2 para.22). 　见期限册「Order nisi」。

**常见错误**
- 别把两种算法混用。
- 文件清单的 14 日期限与 TQ 的 28 日期限都从诉答关闭日起算，互不等待。
- 未回复不属全体同意。
- CMS 留至少 14 日回院，order nisi 作出后 14 日内申请变更，否则转正。

**所需文件**（「CMS／排期前须交什么文件」题逐份列，每份写期限；漏交后果见末行）

1. **排期问卷（timetabling questionnaire）**：诉答关闭后 28 日内提交并送达；提交前须先与对方商议指示与时间表，但不得因此延迟提交（抄 G1-1、G1-6）。
2. **调解证明书（mediation certificate）**：适用时随排期问卷一并提交。
3. **同意传票（consent summons）**：各方对指示全部同意时，在 PD 5.2 第 13 段所定较早期限前提交（抄 G1-2）。
4. **案件管理传票（case management summons）**：有分歧或有人未交问卷时，原告在收到全部问卷或期限届满（取较早者）后 14 日内发出，回讯日至少相隔 14 日；传票须列明已同意的指示及各方对未同意事项的建议（抄 G1-3、G1-4、G1-7）。
5. 漏交后果：原告不交问卷或未按规定发 CMS的，被告可自行取传票或申请驳回（抄 G1-9）；法院可拒聆未附问卷的传票（抄 G1-10）。

**范文**

**【问卷】**

Pleadings closed on [date]. Each party must exchange its list by [close + 14 days] and file and serve its TQ by [close + 28 days]. File the mediation certificate with the TQ where applicable.

**【全同意】**

All questionnaires arrived on [收齐被告问卷日]. Lodge the consent summons by [收齐后14日与交卷期满较早日] under PD 5.2 para.13. Agreement still requires approval.

**【有分歧或缺答】**

P must issue the CMS by [earlier trigger + 14 days], setting out agreed directions and competing proposals. Allow at least 14 days to the return date. Apply to vary the order nisi within 14 days of its making or it becomes absolute. Check whether the order fixes a CMC.



> **事实改变时**　A missing questionnaire is not agreement. Issue the summons in time and identify both the agreed directions and those still requiring determination.

**连带考点**：A1 · B8 · B9 · C1 · C8 · D1 · F1 · F8 · G3 · M1 · Master「算日方法」
<!-- END:compiled G1 -->

### G2 调解与早期和解

> **本块回答**：收到调解通知后怎么回应、调解不成怎么办。十四日内回复；拒绝的须说明具体理由，无理拒绝可致讼费制裁。

**判断次序**
- 收到对方的调解通知了吗？14 日内回复（抄 G2-1）
 - 愿意调解 → 确定争议、调解员、费用和时间，记入调解纪要（抄 G2-2），签署后 3 日内存档（抄 G2-8）；整段答案见下方范文「愿意调解」
 - 暂时拒绝 → 说明与具体障碍有关的理由，并提出何时可再考虑（抄 G2-3）；整段答案见下方范文「暂时拒绝」
 - 不合理地拒绝调解，即使胜诉也可能影响讼费（抄 G2-R1）；保留公开的步骤记录，但不披露和解内容（抄 G2-4）
 - 调解或谈判没有结果 → 整段答案见下方范文「谈判未果」
- 案件和解会议
 - 认为不适合 → 出示调解报告，说明曾合理调解、情况没有重大改变、没有合理的和解机会（抄 G2-5）
 - 没有和解 → 主持会议的聆案官或法官不再参与本案（抄 G2-6）；不遵从准备指示或在会上行为不合理的，可受讼费制裁（抄 G2-7）
- 注意：调解证明书随排期问卷在诉答关闭后 28 日内存档，看 G1，不是这里的 14 日

**情形区分**：愿意调解；暂时拒绝；谈判未果。下面范文按这些情形分段。

<!-- BEGIN:compiled G2 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0B.8 调解与和解（CO11；答题块原文，深查看该节）

**题面信号**：当事人拒绝回复调解要求，或问调解通知、调解回应与调解纪要的期限（注意：调解证明书随排期问卷在诉答完结后 28 日内存档，见 G1，不是 G2 的 14 日）。

**给分句**
- G2-1　Advise the client to respond to the Mediation Notice within 14 days.
- G2-2　Identify the issues, proposed mediator, costs and a workable period, then record agreement in a Mediation Minute.
- G2-3　If declining, give reasons linked to [specific obstacle] and suggest when the position can be reviewed.
- G2-4　Preserve the open record of the steps taken without disclosing settlement communications.
- G2-5　A party may contend that a case settlement conference is unsuitable by producing a mediation report showing reasonable mediation, no material change and no reasonable prospect of settlement (PD 31.1 para.6).
- G2-6　If no settlement is reached, the Master or judge conducting the conference has no further involvement in the case (PD 31.1 para.30).
- G2-7　Default in preparation directions or unreasonable conduct at the conference may attract a costs sanction (PD 31.1 para.32).
- G2-8　The parties should record agreed mediation arrangements in a signed mediation minute and file it within three days after signature (PD 31 paras.12, 15).

**后果句**
- G2-R1　An unreasonable failure to engage may affect costs even if the client wins.

**常见错误**
- 说明拒绝是否有实质理由、争议是否可分、可否短时调解。
- 保留公开程序记录，不能泄露 WP 内容。
- 无理拒绝可影响费用。

**范文**

**【愿意调解】**

Respond to the Mediation Notice of [Mediation Notice 送达日] by [14日回应末日]. Propose a mediator and timetable directed to [可和解争点]. Record agreed terms in a Mediation Minute and preserve current court dates.

**【暂时拒绝】**

Explain why the missing [尚欠的核心文件] prevents a useful valuation of [可和解争点]. Propose reconsideration on [建议重议日]. A bare assertion that we will win may expose us to adverse costs.

**【谈判未果】**

Keep the open record of participation separate from protected negotiations. Continue to comply with directions.



> **事实改变时**　If terms are agreed, record the procedural agreement separately from protected discussions. If no settlement results, comply with the directions still in force.

**连带考点**：J1
<!-- END:compiled G2 -->

### G3 普通延期与里程碑

> **本块回答**　先核制裁，再区分普通期限的 sufficient grounds 与里程碑的 exceptional circumstances。证人陈述见 G3-16，双期限例见本题范文。

**判断次序**
- 先读原命令。制裁已生效转 G4。若只求改日期，先算每项新日期，再与 CMC、PTR 和审期比较。
 - 普通期限先区分书面协议、consent summons 与争议申请（G3-15、G3-1）。法院指定的证人陈述交换期另看 G3-16。
 - 说明是否及时申请、以往遵从情况、对方受到的损害和整体时间表（抄 G3-3）；提出分阶段遵从并承担讼费（抄 G3-4）
 - 争议延期若迫使法院改审期，按 G3-9。若只影响 CMC 准备，说明实际影响并提较短方案（G3-17）。争议延期获批时看 G3-12。
 - 是里程碑 → 须有特殊情况（抄 G3-5），并说明为何没有更短的延期或其他安排可保住该日期（抄 G3-6）；双方不能协议更改（抄 G3-R1）；整段答案见下方范文「会移动里程碑」
 - 客户迟给指示，不构成特殊情况（抄 G3-7）；因证人不能出庭而改审讯日期的考虑因素见 G3-8
- 代表反对的一方：只说很忙解释不了什么（抄 G3-2）；整段答案见下方范文「反对空泛理由」
- 讼费：申请延期的一方通常付对方的讼费，即使对方反对失败（抄 G3-13）；对方不合理地拒绝同意的，可被剥夺讼费或要付讼费（抄 G3-14）
- 其他：令状有效期的延长只在特殊情况下（抄 G3-10）；含 unless order 的命令要尽快拟定（抄 G3-11）

**情形区分**：普通短延；反对空泛理由；会移动里程碑。下面范文按这些情形分段。

<!-- BEGIN:compiled G3 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0D.1 延长或缩短普通时限的三种路径与法定限制（CO11；答题块原文，深查看该节）

**答题框架**（「延期申请会否获准」题整段写，先分里程碑与否）

【非里程碑延期】

> A shorter extension to [date] would allow [work] to be completed before [CMC or trial]. The applicant must show sufficient grounds by explaining [delay], [work already done] and [remaining steps]. If the court grants the contested extension, it should impose a proportionate unless order under PD 5.2 para.41.

【里程碑延期】

> The application faces a high threshold: moving a milestone date ([CMC／PTR／trial]) requires exceptional circumstances, and the applicant must show why no shorter extension or alternative arrangement can preserve the date. Late instructions from the client do not amount to exceptional circumstances. Here [对照事实]. The parties cannot agree a milestone change between themselves.

【反对一方】

> Mere busyness or vague assertions of difficulty carry no weight; the opponent should test the explanation, the past record and the prejudice, but unreasonable refusal to consent may itself be penalised in costs.

**题面信号**：对方请求延期，或己方来不及在期限内完成，审期已定。

**给分句**
*答题主线*
- G3-1　A short extension for [step] is supportable under O.3 r.5 if [specific work] can be completed by [date] without moving trial.
- G3-2　Being busy alone explains little.
- G3-3　Address promptness, past compliance, prejudice and the practical timetable as a whole (The Decurion).
- G3-4　Offer staged compliance and costs.
- G3-5　For [milestone], O.25 r.1B requires exceptional circumstances.
- G3-6　Show why no shorter extension or other arrangement would preserve it.
*规则与依据*
- G3-7　Late instructions from the client do not constitute exceptional circumstances for varying a milestone date (PD 5.2 para.42).
*条件与测试*
- G3-8　An application to vary trial dates for witness unavailability requires consideration of the proceedings, alternative evidence methods, responsibility for the difficulty, importance and uniqueness of the evidence, efforts to find alternatives, prejudice, timing and administration of justice (Arko Ship Leasing Ltd v Winsmart International Shipping Ltd).
*例外*
- G3-9　The court will not vary a non-milestone date if doing so changes the trial date or trial period (O.25 r.1B(7)).
- G3-10　The court will entertain an extension of a writ’s validity only in exceptional circumstances where the interests of justice require it (Singh (Joginder) v Duport Harper Foundries Ltd).
- G3-11　An order involving only an extension of time and costs need not be drawn up, but an order containing an unless order or other special direction must be drawn up promptly (O.42 rr.4(2)(a)(i), 5).
*后果*
- G3-12　Where the parties cannot agree an extension of a non-milestone deadline, PD 5.2 para.41 requires any extension granted to carry an immediate unless order with a suitable sanction for further default.
- G3-13　Because the applicant seeks an indulgence, the respondent ordinarily receives the costs of a time-extension application even if the opposition is unsuccessful.
- G3-14　A respondent who unreasonably refuses consent or opposes an extension may be deprived of costs or ordered to pay the applicant’s costs (Asgain Co Ltd v Cheng Ka Yan).
- G3-15　For an ordinary document deadline within O.3 r.5(3), written consent may suffice. For an agreed variation of the court’s non-milestone timetable, obtain an order by consent summons under O.25 r.1B(4) without disturbing a milestone.
- G3-16　The parties cannot extend the court-ordered period for exchanging witness statements by correspondence alone. O.38 r.2A(2) excludes O.3 r.5(3). A court order is required.
- G3-17　The proposed date of [date] falls after the CMC on [date]. The court would be unable to check [step] as planned. I would oppose the full period and propose [shorter date] to preserve the CMC.

**后果句**
- G3-R1　The parties cannot move it by agreement.

**期限句**
- G3-T1　O.3 r.2(2): Where the act is required to be done within a specified period after or from a specified date, the period begins immediately after that date.
- G3-T2　O.3 r.2(3): Where the act is required to be done within or not less than a specified period before a specified date, the period ends immediately before that date.
- G3-T3　O.3 r.2(5): Where, apart from this paragraph, the period in question, being a period of 7 days or less, would include a specified day , that day shall be excluded. A specified day means a Saturday, a general holiday, a gale warning day, a black rainstorm warning day, or (where the act is to be done at an office of the Court) another day on which the office is closed (O.3 r.2(6)).

**常见错误**
- CMC、PTR、trial 或固定审期只能由法院按 exceptional circumstances 改动。
- 便利或同意不足。
- 对方可要求短延、分阶段交件及费用。

**范文**

**【普通短延】**

The extension for [未完文件名称] from [原期限] to [请求的新日期] is supportable under O.3 r.5. Work on [尚欠的具体工作] can resume on [可开始补办日期] without disturbing [最近里程碑及日期]. Seek written agreement where permitted and otherwise apply promptly.

**【反对空泛理由】**

Being busy does not explain why [尚欠的具体工作] was left until now. Seek staged compliance and costs. Consider the history and actual prejudice as a whole (The Decurion).

**【会移动里程碑】**

The proposed extension would displace [最近里程碑及日期]. Under O.25 r.1B consent is insufficient. The applicant must prove exceptional circumstances and explain why no shorter arrangement can preserve it.



**【同一传票申请两项延期 · SG10】**

The court is unlikely to grant both periods in full. The first request moves the applications deadline to 29 June, one day before exchange of witness statements. The second moves exchange to 4 August, after the CMC on 28 July. The fact that this is Alfred’s first application and his clean record favour a short extension, but he has not explained when he can give instructions. Under O.38 r.2A(2) the exchange deadline requires a court order. I would seek shorter dates on unless terms, keeping the CMC and asking Alfred to pay the application costs.

> **事实改变时**　If only one of two requested extensions puts the CMC at risk, propose different deadlines. Opposition to the longer request need not defeat the shorter one.

**连带考点**：B8 · C1 · C8 · F1 · F8 · G1 · G8 · J1 · Master「算日方法」
<!-- END:compiled G3 -->

### G4 Unless order 与宽免

> **本块回答**：违反 unless order 后制裁何时生效、如何申请宽免。自动制裁在违反当日生效，事后补做不能自动恢复；宽免须在十四日内申请。

**判断次序**
- unless order 的期限已经过了吗？
 - 过了，命令有自动的制裁 → 制裁在违反当日依 O.2 r.4 自动生效（抄 G4-1）；事后补做不能恢复已被剔除的诉状（抄 G4-R1）；整段答案见下方范文「自动制裁」
 - 要申请宽免 → 违反后 14 日内依 r.5 以传票加誓章申请，逾期的另申请延期（抄 G4-R2）；整段答案见下方范文「求宽免」
 - 附上已完成的步骤，解释责任和每段迟延，说明以往的遵从情况和怎样保住审讯（抄 G4-2）；提出承担讼费和短时间表（抄 G4-3）
 - 法院考虑所有情况，包括 O.2 r.5 的十项因素（抄 G4-6）；把实际损害与终止一宗可行的申索或抗辩相比较（抄 G4-4）
 - 命令没有自动后果 → 整段答案见下方范文「无自动后果」
- 命令本身有没有问题？
 - 要求做某事的命令须写明送达后的期限（抄 G4-5）；不符合的，依该命令入的判决可被撤销（抄 G4-8）
 - 制裁须恰当并合乎比例（抄 G4-7）

**情形区分**：自动制裁；求宽免；无自动后果。下面范文按这些情形分段。

<!-- BEGIN:compiled G4 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0E.3 relief from sanctions（CO11；答题块原文，深查看该节）

**题面信号**：命令写明逾期即剔除，律师晚了一天才交。

**给分句**
- G4-1　The stated sanction took effect automatically on [breach date] under O.2 r.4.
- G4-2　Exhibit the completed step, explain responsibility and every delay, address previous compliance and show how the trial can be kept.
- G4-3　Offer costs and a short timetable.
- G4-4　Weigh the actual prejudice against terminating [identified viable claim or defence].
- G4-5　An order requiring a person to do an act must specify the time after service or another time within which the act is to be done (O.42 r.2(1)).
- G4-6　On an application for relief from sanctions the court considers all the circumstances, including the ten factors in O.2 r.5, and may order the defaulting party to pay the costs.
- G4-7　The sanction in an unless order must be appropriate and proportionate to the non-compliance (O.32 r.11B(3)).
- G4-8　Failure to comply with O.42 r.2 may cause a judgment entered under the unless order to be set aside (Van Houten v Foodsafe Ltd).

**后果句**
- G4-R1　Late compliance alone cannot revive the pleading.
- G4-R2　Apply within 14 days of the failure under r.5 by summons with sworn evidence and seek an extension if late.

**期限句**
- G4-T1　Master 期限表「Unless order」行（期限表；算日按 Master「算日方法」八步）：O.2 rr.4–5：制裁生效；违后 14 日申请 relief 记录违约日，不从知道日起；逾期核 EOT 并解释整段延误

**常见错误**
- 立即补办，交代迅速性、故意、原因、过往、责任人、自诉能力、审期、违令和恢复对双方及司法公正的影响。
- 对手证明无法补救的证据或排期损害。

**范文**

**【自动制裁】**

The order required D to [要做的动作] by [指定截止日] and provided that “[明示制裁原文]”. Under O.2 r.4 the sanction took effect on default without a further order. Later compliance alone did not revive the case.

**【求宽免】**

Apply by summons with sworn evidence under r.5 by [违令后14日]. Exhibit compliance on [实际补办日], explain responsibility and each interval of delay, address prior compliance and show how [审期] can be kept. Offer costs. If late seek an extension as well.

**【无自动后果】**

The direction fixes time but specifies no automatic consequence. Identify any separate statutory sanction before seeking relief. Otherwise apply for extension or enforcement.



> **事实改变时**　If the original direction fixed a date but no automatic sanction applies, explain why ordinary extension or enforcement is the appropriate route.

**连带考点**：A7 · B8 · D9 · F11 · I2 · M1 · Master「算日方法」
<!-- END:compiled G4 -->

### G5 CMC 与缺席

> **本块回答**　会前交 LQ 和文件册。缺席涉及原告申索或被告反申索，从会议日算三个月。

**判断次序**
- 案件管理会议之前要做什么？至少 7 日前各方存档并送达 Listing Questionnaire（LQ），至少 3 个完整日前由原告提交案件管理文件册（抄 G5-1）；出席者要有授权并给出实际的审讯估时（抄 G5-2）；整段答案见下方范文「会前」
- 若要求的指示与 CMS 不同，至少在 CMS 聆讯前 7 日送达通知（G5-7）。
- 有人缺席会议吗？
 - 原告缺席，原告申索被暂时剔除 → 在 会议日起 3 个月届满前尽快申请恢复，解释缺席并说明已准备好（抄 G5-3）；否则可能被驳回并付讼费（抄 G5-R1）；整段答案见下方范文「原告缺席被暂时剔除」
 - 被告缺席，先查有无反申索。有则暂时剔除反申索，须申请恢复。另查法院已作的指示（G5-4、G5-R1）。
- CMS 后、判决前的中间申请：在案件管理传票下提出，给两个完整日通知并写明理由（抄 G5-8）；越接近审讯越难获受理（抄 G5-5）
- 因法律代表准备不足而押后 → 可作浪费讼费命令（抄 G5-6）

**情形区分**：会前；原告缺席被暂时剔除；被告缺席。下面范文按这些情形分段。

<!-- BEGIN:compiled G5 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0B.4 CMC 聆讯实务（CO11；答题块原文，深查看该节）

**题面信号**：法院排 CMC，律师没出庭或没有和解和程序指示权限。

**给分句**
- G5-1　Each party must file and serve its Listing Questionnaire at least seven days before the CMC. P must lodge the CMC bundle at least three clear days beforehand (PD 5.2 paras.24 and 26).
- G5-2　A CMS is the application for directions; a CMC is a court hearing fixed when the case requires one. If a CMC is fixed, attend with authority and a realistic trial estimate.
- G5-3　If P misses the CMC or PTR, the court must provisionally strike out P’s claim. Apply for restoration before three months expire from the meeting date and show good reasons for the absence (O.25 r.1C).
- G5-4　If D misses the CMC or PTR, the court must provisionally strike out any counterclaim. D’s Defence remains on foot. Obtain the directions made in D’s absence and seek restoration of the counterclaim promptly.
- G5-5　The closer an interlocutory application is made to trial, the less likely the court is to entertain it (PD 5.2 paras.30–31).
- G5-6　If a hearing is adjourned because of inadequacy of the legal representative, a wasted costs order may be made (PD 5.2 para.48).
- G5-7　A party seeking directions different from those in a case management summons must serve notice specifying them at least seven days before the hearing (O.25 r.7(1)).
- G5-8　After a case management summons and before judgment, an interlocutory application must be made under the summons on two clear days’ notice stating the grounds (O.25 r.7(3)).

**后果句**
- G5-R1　If no restoration application is made in time or it is refused, the claim or counterclaim stands dismissed when the three months expire. The opposing party is entitled to its costs of that claim.

**期限句**
- G5-T1　The CMS issued on [date] must be returnable no earlier than [date, at least 14 days later] (O.25 r.1(1B)). 　见期限册「Consent summons／CMS」。
- G5-T2　Each party must file and serve the TQ by [close + 28 days] under O.25 r.1(1). 　见期限册「TQ／调解」。
- G5-T3　Apply to vary the order nisi by [date of order + 14 days] or the directions become absolute (PD 5.2 para.22). 　见期限册「Order nisi」。

**常见错误**
- 原告或反申索人不到时核 O.25 暂时剔除和 3 个月恢复机制。
- 被告缺席可在其缺席下作指示。
- 与 O.35 审讯缺席区分。

**范文**

**【会前】**

For the CMC on [date], each party must file and serve its Listing Questionnaire by [date]. P must lodge the bundle by [date, allowing three clear days]. Attend with authority to address outstanding directions, admissions, witnesses and the trial estimate.

**【原告缺席被暂时剔除】**

P must apply for restoration before [three months from the CMC or PTR] under O.25 r.1C. Exhibit [evidence of absence], explain why it amounts to good reasons and address readiness and prejudice.

**【被告缺席】**

The court must provisionally strike out D’s counterclaim under O.25 r.1C(2). Apply before [three months from the meeting] with evidence of [good reasons]. If D made no counterclaim, there is no counterclaim to restore. Check the directions and comply with them.



> **事实改变时**　Identify the hearing missed before choosing the remedy. A management conference is not a trial, and the two restoration clocks differ.

**连带考点**：B8 · M1 · Master「算日方法」
<!-- END:compiled G5 -->

### G6 PTR 与审讯文件

> **本块回答**：审前覆核要处理什么、审讯文件什么时候交。处理未完成证据与证人档期并交更新文件册；原告不排期的，被告可排期或申请驳回。

**判断次序**
- 审前覆核要处理什么？未完成的证据、同意的事实、传译和证人档期（抄 G6-1）；整段答案见下方范文「审前覆核」
 - 按时提交更新的文件册，遵从排期命令，确认是定期审讯还是轮候（抄 G6-2）
 - 原告没有在限期内排期 → 被告可排期或申请以不积极检控为由驳回（抄 G6-7）
- 审讯文件册：同意编页、标出有争议的文件，依 PD 5.6 通常在审讯前至少 72 小时提交（抄 G6-3）；整段答案见下方范文「交册」
 - 放入文件册不等于证明文件内容属实（抄 G6-4）；文件册不当的，法院可押后审讯（抄 G6-8）
- 有先决争点吗？尽早提出（抄 G6-6）；单独审理的争点已大致决定案件的，法院可驳回诉讼或作判决（抄 G6-5）

**情形区分**：审前覆核；交册。下面范文按这些情形分段。

<!-- BEGIN:compiled G6 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0F.4 Trial bundles（CO11；答题块原文，深查看该节）

**题面信号**：证人档期冲突、场次未定、文件堆积。

**给分句**
- G6-1　At the pre-trial review identify outstanding evidence, agreed facts, interpreters and witness availability.
- G6-2　Lodge the updated bundle in time, comply with the setting-down order and check whether a fixed date or a running list applies.
- G6-3　Agree a paginated trial bundle, identify disputed documents and lodge it under PD 5.6 ordinarily at least 72 hours before trial, excluding the prescribed non-working periods.
- G6-4　Inclusion does not by itself prove the truth of a document.
- G6-5　If a separately tried issue substantially disposes of the action or makes trial unnecessary, the court may dismiss the action or give just judgment or order (O.33 r.7).
- G6-6　An application to determine a preliminary issue should be flagged and made as soon as possible because delay may lead the court to refuse to hear it.
- G6-7　If the plaintiff does not set down within the fixed period, the defendant may set down or apply to dismiss the action for want of prosecution (O.34 r.2(2)).
- G6-8　If unnecessary bundles are lodged, material parts are not identified, or necessary agreed facts or expert materials are absent, the court may adjourn the trial on its own motion (Ma Man Chun v Fu Ka Engineering & Construction Ltd).

**常见错误**
- PD 5.6 通常开审前至少 72 小时交审讯册，核排除日及个别方向。
- 争议文件标清，入册不自动证明内容。

**范文**

**【审前覆核】**

At the PTR on [PTR 日期] address [仍欠报告], secure attendance of [须到庭证人] and identify trial arrangements that keep [试期]. Comply with the setting-down directions and check the list in which the action is placed.

**【交册】**

Agree a paginated bundle, mark disputed documents and lodge it by [倒排72小时后的交册日] under PD 5.6, subject to the actual directions. Inclusion alone does not prove the truth of a document.



> **事实改变时**　If authenticity remains disputed, place the document in the correct part of the bundle and preserve the notice and proof needed at trial.

**连带考点**：B8 · M1 · Master「算日方法」
<!-- END:compiled G6 -->

### G7 正审与缺席

> **本块回答**：审讯中盘问遗漏、一方缺席等突发情况怎么处理。漏问的申请再传召证人；缺席的按是否知悉审讯分别处理。

**判断次序**
- 对方证人的说法与己方不同吗？
 - 还可以盘问 → 在盘问中把己方的相反版本明确向证人提出，让他回应（抄 G7-1）；整段答案见下方范文「尚可盘问」
 - 已经漏问了 → 在结案陈词依赖严重指控之前，申请再传召该证人（抄 G7-2）；整段答案见下方范文「已漏问」
- 证人想补充证人陈述以外的内容 → 只有在有充分理由时才获准（抄 G7-5）
- 审讯时有人没出庭吗？
 - 双方都没出庭 → 案件可被剔出审讯表，日后经法官指示可恢复（抄 G7-7）
 - 原告缺席 → 法院可驳回申索，被告再证明其反申索（抄 G7-8）
 - 己方缺席而对方取得判决 → 审讯后 7 日内依 O.35 r.2 申请撤销（抄 G7-3）；解释缺席、提出能改变结果的证据、说明及时申请，以及怎样以讼费或指示弥补重审对对方的影响（抄 G7-4）；整段答案见下方范文「缺席判决」
- 被命令出庭接受盘问的宣誓人没有出庭 → 未经许可不能使用其誓章（抄 G7-6）

**情形区分**：尚可盘问；已漏问；缺席判决。下面范文按这些情形分段。

<!-- BEGIN:compiled G7 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0F.5 审讯当日（CO11；答题块原文，深查看该节）

**题面信号**：对方证人说谎、关键版本未在盘问提出，或一方没有出庭。

**给分句**
- G7-1　Put [contrary version] squarely to [witness] in cross-examination so that the witness can respond (Browne v Dunn).
- G7-2　If omitted, seek recall before relying on a serious allegation in closing.
- G7-3　If judgment was given after trial in the client’s absence, apply under O.35 r.2 within seven days after trial.
- G7-4　Explain the absence, evidence capable of changing the result, promptness and how costs or directions can cure the prejudice of a retrial.
- G7-5　Leave to amplify or add new matters may be granted only if there is good reason not to confine the witness to the witness statement (O.38 r.2A(7A)).
- G7-6　Where a deponent ordered to attend for cross-examination does not attend, the affidavit may not be used without leave (O.38 r.2(3)).
- G7-7　If neither party appears when the trial is called, the action may be struck out of the list, without prejudice to restoration on a judge’s direction (O.35 r.1(1)).
- G7-8　Where the plaintiff is absent at trial, the court may dismiss the claim, leaving the defendant to prove any counterclaim (Chan Yuet Ying v Wong Choi Hung).

**期限句**
- G7-T1　Master 期限表「Trial bundle／缺席」行（期限表；算日按 Master「算日方法」八步）：PD 5.6 ¶8 通常 ≥72 小时；O.35 r.2 申请一般审后 7 日 Bundle 排除周六日和公众假期；缺席从 trial 算，不等 seal

**常见错误**
- 缺席一方应按 O.35 r.2 一般审后 7 日内求撤销。
- 说明原因、发现后行动、可争案件及重审损害，不能套用 O.13。

**范文**

**【尚可盘问】**

Put to [证人姓名] expressly that [我方相反版本的完整一句]. Under Browne v Dunn the witness must have an opportunity to answer before we attack the account in closing.

**【已漏问】**

Seek recall of [证人姓名] and permission to put the point before relying on the omitted allegation.

**【缺席判决】**

The judgment followed trial on [审讯日期]. Apply under O.35 r.2 by [审后7日期限], explain the absence and prompt action, and exhibit [改变结果的文件] to show why reopening could affect the result. Address wasted costs and retrial prejudice.



> **事实改变时**　Identify the actual proposition not put and why it mattered. Ask for a chance to cure the omission before inviting an adverse finding.

**连带考点**：B8 · F7 · M1 · Master「算日方法」
<!-- END:compiled G7 -->

### G8 把审讯控制在估时内

> **本块回答**：审讯时间不够或超出估时怎么办。可提出有时间限制的审讯安排：分配证人、删重复、限时间；加日须同一法官续审。

**判断次序**
- 审讯会超出估时吗？
 - 是 → 依 O.35 r.3A 提出有时间限制的审讯安排（抄 G8-1）：每个争点分配给一名证人、删去重复、限制盘问和陈词时间，为真正的新事项预留时间（抄 G8-2）；整段答案见下方范文「审期不足」
 - 法院可自行限制盘问和口头陈词的时间（抄 G8-5）；要加审讯日的，须由同一名法官续审（抄 G8-6）
- 证人或当事人临时患病，一方申请押后审讯吗？
 - 是 → 提供不能出庭的证据，说明他的证言为何重要（抄 G8-3）；先考虑调换证人次序，保住审讯日期（抄 G8-4）；整段答案见下方范文「患病要求延期」
 - 真的不能出庭、证据重要、押后造成的不公可用讼费弥补的，法官应在适当条件下押后（抄 G8-8）；指出讼费不能弥补的损害（抄 G8-R1）
 - 因迟交实质申请而须押后的一方，通常要承担讼费后果，可能按弥偿基准（抄 G8-9）
- 审讯临近才申请修订 → 须解释并证明迟延合理，法院衡量损害与修订的重要性（抄 G8-7）

**情形区分**：审期不足；患病要求延期。下面范文按这些情形分段。

<!-- BEGIN:compiled G8 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0F.5 审讯当日（CO11；答题块原文，深查看该节）

**题面信号**：审讯将超时、多人重复作证，或证人、当事人临时患病，一方申请押后审讯。

**给分句**
- G8-1　Propose a timed trial plan under O.35 r.3A.
- G8-2　Allocate each contested issue to a witness, eliminate repetition, cap examination and submissions and reserve time for genuinely new matters.
- G8-3　If illness prevents attendance, produce evidence of the inability to attend and explain why the testimony matters.
- G8-4　Consider changing the order of witnesses before losing the fixture.
- G8-5　Under O.35 r.3A and O.1B r.2 the court may, of its own motion, limit the time for examination and cross-examination of witnesses and for oral submissions.
- G8-6　If additional dates are required to complete a trial, the continuation must be fixed before the same trial judge.
- G8-7　A late amendment requires explanation and justification for delay, with prejudice balanced against its importance (China Shanshui Cement Group Ltd v Zhang Caikui).
- G8-8　If illness genuinely prevents attendance, the evidence is material and important, and no injustice incapable of compensation by costs results, the judge should adjourn on appropriate terms (Dick v Piller).
- G8-9　A party whose late substantive application necessitates an adjournment will ordinarily bear costs consequences, potentially on an indemnity basis (Gotland Enterprises Ltd v Kwok Chi Yau).

**后果句**
- G8-R1　Identify any prejudice which costs cannot cure.

**常见错误**
- 延期须证不能出庭属实、证言重要和替代安排为何不行。
- 对方说明证人流失等不能以费用补偿的损害。

**范文**

**【审期不足】**

Under O.35 r.3A the court may act on its own initiative. The [就此作证人数] witnesses on [争点] would use [原来估时] although only [实际可用日数] days are available. Limit repetitive witnesses, examination, cross-examination, re-examination and submissions. Allocate time by issue.

**【患病要求延期】**

Produce the medical evidence dated [医疗记录日期] explaining why [不能出席者姓名] cannot attend. Identify the evidence on [争点] that no other witness can give. Consider reordering witnesses and whether costs could cure the prejudice of an adjournment.



> **事实改变时**　If the time estimate is unrealistic, propose which witnesses can be dispensed with or limited on each issue rather than simply requesting more days.

**连带考点**：D6 · E2 · F3 · G3 · I2 · I3 · I4 · I8 · J2
<!-- END:compiled G8 -->

### G9 认收之后到审讯的全部步骤

> **本块回答**　先确定诉答关闭日，再并行算披露与 TQ。按实际命令安排证人、会议、排期和审讯。

**判断次序**
- 题目要你列出认收之后到审讯的全部步骤吗？
 - 是 → 先写诉答并确定关闭日（抄 G9-1）；关闭日同时启动两条期限线：14 日内交换文件清单（抄 G9-2），28 日内提交并送达 TQ（抄 G9-3）。不要写成先完成披露、再开始 TQ。然后写法院如何定 directions、各方如何按表备审，以及按需进行的审前核验和正审；整段答案见下方范文「按时间顺序列出（10 分题全写）」
 - 只问其中某一段 → 只写那一段，并看对应的子题；整段答案见下方范文「题目只问某一段」

**情形区分**：要求列出全部步骤；只问其中一段。下面范文按这些情形分段。

<!-- BEGIN:compiled G9 (来源：[CO11] Case Management and Trial Organisation System.md 答题块，勿在此处修改) -->
**制度卡**：G 卡 · 0B.1 全流程一览（CO11；答题块原文，深查看该节）

**题面信号**：题目只说「被告已认收，请列出到审讯为止的所有步骤」，或问案件现处哪一阶段、下一步做什么。

**给分句**
- G9-1　Under O.18 r.2(1), D must ordinarily serve the Defence and any Counterclaim within 28 days after the later of [expiry of the AOS period] and [service of the SoC].
- G9-2　Each party must serve a list of documents within 14 days after close of pleadings (O.24 r.2); this period runs from the same date as the TQ period.
- G9-3　Each party must file and serve a timetabling questionnaire within 28 days after close of pleadings (O.25 r.1), with the mediation certificate where applicable; this period runs in parallel with discovery.
- G9-4　If a CMC is fixed, each party must file and serve its Listing Questionnaire at least seven days before it. P must lodge the bundle at least three clear days before it (PD 5.2 paras.24 and 26).

**期限句**
- G9-T1　The CMS issued on [date] must be returnable no earlier than [date, at least 14 days later] (O.25 r.1(1B)). 　见期限册「Consent summons／CMS」。
- G9-T2　Each party must file and serve the TQ by [close + 28 days] under O.25 r.1(1). 　见期限册「TQ／调解」。
- G9-T3　Apply to vary the order nisi by [date of order + 14 days] or the directions become absolute (PD 5.2 para.22). 　见期限册「Order nisi」。

**常见错误**
- 每一步都要写期限和依据，不能只列名称；被告还未提交抗辩时，第一步从抗辩期写起。

**范文**

**【按时间顺序列出（10 分题全写）】**

1. Pleadings. Under O.18 r.2(1), D must ordinarily serve the Defence and any Counterclaim within 28 days after the later of [expiry of the AOS period] and [service of the SoC]. P need not reply merely to dispute the Defence. To contest a counterclaim P must serve a Defence to Counterclaim within 28 days of service of the counterclaim. If P also serves a Reply, the two must be combined. Pleadings close 14 days after service of the Reply or, if only a Defence to Counterclaim is served, 14 days after its service. If neither is served, pleadings close 28 days after service of the Defence (O.18 rr.3 and 20).
2. Discovery. In parallel with case management, the parties exchange lists of documents within 14 days after close of pleadings (O.24 r.2), followed by inspection. Specific discovery is sought by letter first and then by summons.
3. Case management. Each party files and serves a timetabling questionnaire within 28 days after close of pleadings (O.25 r.1), with the mediation certificate where applicable. This deadline runs from the same close date as the list-of-documents deadline. P lodges a consent summons if all parties are represented and all directions are agreed, or issues a case management summons otherwise.
4. Directions and evidence. The court may give directions on paper or hear the CMS and, if needed, fix a CMC. The parties then complete disclosure, witness statements and any expert reports in accordance with the directions.
5. Pre-trial management. If a CMC is fixed, each party must file and serve its Listing Questionnaire at least seven days before it. P must lodge the bundle at least three clear days before it (PD 5.2 paras.24 and 26). Set the action down within the period directed, check the list and attend any PTR ordered.
6. Trial. Lodge the trial bundles by the applicable deadline and proceed to trial.
Mediation should be considered throughout, and unreasonable refusal may affect costs.

**【题目只问某一段】**

只抄该步及其期限，再用一句话交代下一步。例如只问诉答：抄第 1 步；只问审前：抄第 3 至 6 步。



**连带考点**：B8 · Master「算日方法」
<!-- END:compiled G9 -->

## H　禁令与财产保全

依据卡：CO13 · CO18

### H·0 主题规则总览（取自 H 卡，即 CO13）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **Serious issue to be tried。** 申请人须提出非轻率、非骚扰性的真实争议。法院不以申请人有超过五成胜算为前提，也不在此阶段解决誓章冲突或疑难法律争议。Re Billion Shipping 强调门槛不高；Alfred Dunhill 以 90% 与 20% 对照说明法院并非评定概率；Fortune Realty 容许形成暂定看法，由法官控制评估深度。Hengshi 所说明的根本考虑，是选择在判断出错时仍具有 lower risk of injustice 的做法。门槛虽低，申请人仍须以证据交代争议。
- **审查拒批禁令后，damages 能否充分补偿原告。** 假设法院拒令，被告在候审期间继续实施涉案行为，而原告最终胜诉：若原告在此期间的损失既能以金钱准确计算，被告又有足够财力实际支付，则 damages would be an adequate remedy。无论原告的实体案看起来多强，法院原则上均不批出临时禁制令。原告要突破该门槛，须证明损失客观上难以量化，例如商誉减损或客源流失，或证明被告将来无力偿付。被告则可用账目、保险或其他偿付资料证明金钱救济可行，并以原告的无解释迟延反驳其所谓损害“紧迫且不可弥补”。法官借此避免在损失可以事后补偿时，未经正审便限制被告的行动。
- **核心义务。** 申请人以 ex parte 方式请求临时救济时，须履行 full and frank disclosure，向法院披露一切重要事实，尤其是不利事实和可预见的答辩。法院可在不决定实体是非的情况下撤销命令。见 R v Kensington、Brink’s MAT、Bank Mellat。法院决定是否维持或重发命令时，须按 §0D.4 审查披露失守与补救。
- **申请前查询。** 义务包括实际知悉及适当查询后本应知悉的事实。申请人须记录实际发现、迟延、查询及未取得的关键材料；不能因未作合理查询而以不知情作为答辩。重要性由法院决定。
- **持续披露。** 只要程序仍处于 ex parte 阶段，申请人发现会改变法院裁量的重要事实，就须主动更新法院（Hanjin Shipping）。若申请人在庭上口头披露新增事实，须依 PD 11.1 ¶27 以补充誓章核证、存档并送达。课堂算例：法官要求申请人在 24 小时内补交 affirmation。
- **客观相关性。** 如某事实会影响法官权衡，即使申请人主观认为它不重要，也应披露（Tsai Lee Ting）。一项描述若会因概括或省略而使法院误解，即须补回重要限定。
- **申请人须向法院指出重要证据。** 申请人及其律师必须在书面或口头陈词中指明重要事实所在的段落或页码（Rever (AMA) Salon、Standard Chartered）。即使已把文件放进附件，若法院仍须自行寻找足以影响批令的事实，申请人也未履行 full and frank disclosure。Hatton 中，148 段誓证和两册活页附件无法代替律师明确指出重要内容。
- **Chow Wing Man（2025-01-16，DHCJ Kent Yee）。** 被告获正式通知后选择不到庭，不能其后以单方披露义务攻击双方聆讯后取得的禁令。即使假设该义务适用，所称遗漏的伪造抗辩、口头协议情状及早前程序诉答并非 material non-disclosure。禁令维持，讼费判予申请人，法院提醒各方推进实体诉讼。
- **Strong prima facie case。** 原告须针对每一项 cause of action，列出其法律要素及支持事实，使法院能够在不进行完整正审的情况下确认实体案明显有力；怀疑或一般 serious issue to be tried 不足。NHS Luton 要求 skeleton argument 覆盖每项诉因的全部要素并提供足够 particulars。被告可抓住任何未获证据支持的要素，证明原告只是以搜索希望找到尚不存在的案件。Centaline 使用 “very strong” 或 “extremely strong” 描述证据，不另设第三种门槛。
- **原告面临的实际或潜在损害必须严重。** 原告须以 strong prima facie evidence 说明，如果法院不保全证据，自己会遭受何种重大损害；损害须与拟搜索的 listed items 和实体诉因相连。被告仅否认责任，不能消除已有证据显示的严重危险（Hung Ka Ho）；但可证明损害可由 damages 补足，或拟搜物品与所称损害没有联系。
- **证据必须重要，并在 inter partes 聆讯前面临真实的毁失危险。** 原告须识别具体文件、设备或资料，说明其对实体争议具有重大甚至关键价值，并以 strong prima facie evidence 证明被告在收到通知后可能毁损、隐藏或移走。被告不诚实可以支持推论，但原告仍须把失信行为与目标证据连接起来；Yousif v Salama 正是把被告的不诚实和已识别文件结合后才准令。被告可反击原告早已知情却长期不申请，或已有 preservation order 足以保护资料。Lau Wui Kwai King 中，原告在新证据出现后才发现欺诈，故不存在先知情而无理迟延。
- **执行造成的损害须与保全目的相称。** 法院比较拒令对原告的损害与批令对被告的损害，尤其须考虑取走营业存货或关键文件会否妨碍正常经营。依 Lock Int’l 的 graduated response，即使被告曾窃取名单，法院也须先判断 delivery up 或 preservation order 能否消除危险；只有较窄措施不足，才应授权搜索。Tamco 所批评的 Ryan order 同时要求被告 forthwith 披露账户及应收款，又容许七日内以誓章披露，受令者无法从条款确定期限。命令还要求立即披露全球全部应收款，并以 contempt 强制执行，范围超出原告最终可求救济的需要。

### H1 禁止性临时禁令

> **本块回答**：能否取得禁止对方做某事的临时禁令。按 American Cyanamid 三问依次分析：严肃争议、损害赔偿是否足够、便利衡量；用答题框架组织答案。

**判断次序**
- 想在审讯前禁止对方做某件事吗？按 American Cyanamid 依次问三个问题（抄 H1-1）：
 - ① 有没有须审讯的严肃争议？门槛很低，只要申索不是无理取闹（抄 H1-2）
 - 要防止的侵害还没发生 → 要有违反的可能和需要即时济助的未来损害风险（抄 H1-8）
 - 以滥用机密资料为诉因 → 要有机密资料、在保密情况下传达、未经授权使用三项（抄 H1-12）
 - ② 损害赔偿足够吗？
 - 申请人的损失能准确计算、对方付得起 → 损害赔偿足够，一般拒绝禁令，不必再看便利平衡（抄 H1-3、H1-R1）；整段答案见下方范文「金钱足够」
 - 损害无法挽回 → 继续看第 ③ 步；整段答案见下方范文「无可挽回损害」
 - ③ 便利平衡：比较两种可能的错误后果，可维持现状（抄 H1-4）；整段答案见下方范文「双方损害均难估」
 - 对方明显没有可争辩的抗辩 → 不必考虑便利平衡（抄 H1-15）
 - 涉及言论自由等公众利益 → 要一并衡量（抄 H1-11）；禁令会造成无法挽回的损害的，要有较高的把握（抄 H1-10）
- 申请拖延了吗？无合理解释拖延约六星期或以上，可能对申请不利（抄 H1-9）
- 离职员工的不招揽、不竞争条款
 - 明示的消极承诺：确立严肃争议后，讲义的说法是不再看便利平衡（抄 H1-13）
 - 营业限制条款：等到审讯的时间长短会影响是否批出禁令（抄 H1-5）；仍适用 American Cyanamid（抄 H1-7）；雇主不能用来防止竞争本身（抄 H1-6）
- 诉讼在香港以外 → 法院可协助外地诉讼批出临时禁令（抄 H1-14）
- 要求对方做某事（强制性）或禁令会实际终结争议 → 看 H2

**情形区分**：无可挽回损害；金钱足够；双方损害均难估。下面范文按这些情形分段。

<!-- BEGIN:compiled H1 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0B.4 American Cyanamid（CO13；答题块原文，深查看该节）

**答题框架**（「能否立即制止对方」题按三步整段写，每步一段）

【American Cyanamid 三步】

> [Plaintiff] may apply for an interlocutory injunction. Under the American Cyanamid principles: (1) there is a serious question to be tried — the threshold is low and the claim in [诉因] is not frivolous; where the infringement has not yet occurred, there is a real risk of future damage requiring immediate relief. (2) Damages would not be an adequate remedy for the plaintiff because [损害无法准确计算／被告无支付能力]; [若损害赔偿足够：damages are adequate because the loss is quantifiable and the defendant can pay, so the injunction is generally refused without more]. (3) The balance of convenience favours preservation of the status quo: the harm to the plaintiff if the injunction is refused ([后果]) outweighs the harm to the defendant if it is granted ([后果]); where public interest such as freedom of expression is engaged it is weighed as well. Delay of about six weeks or more without explanation may count against the application. The plaintiff must give the usual undertaking as to damages.

【离职员工消极承诺】

> For an express negative covenant (non-solicitation/non-compete), once a serious question is made out the court may grant the injunction without extended inquiry into the balance of convenience; but a restraint cannot be used to prevent competition as such, and the length of time until trial affects whether the injunction is worthwhile.

**题面信号**：持续侵害，要求在审前停止销售或披露。

**给分句**
*答题主线*
- H1-1　Under American Cyanamid Co v Ethicon [1975] AC 396 the court asks in turn: (1) whether there is a serious issue to be tried; (2) whether damages would adequately compensate the applicant if the injunction were refused; (3) whether the undertaking as to damages would adequately compensate the respondent if it were granted; and (4) where doubt remains, where the balance of convenience lies.
- H1-2　The threshold is low: the claim must not be frivolous or vexatious. The applicant need not show a better than even chance, and the court does not resolve conflicts of affidavit evidence at this stage.
- H1-3　If the applicant’s loss can be accurately quantified and the respondent can pay, damages are an adequate remedy and an interlocutory injunction will normally be refused, however strong the applicant’s case.
- H1-4　Where both monetary remedies leave a risk of injustice, the court compares the consequences of the two possible errors, may preserve the status quo (N.W.L. v Woods) and adopts the course carrying the lower risk of injustice (Films Rover).
*规则与依据*
- H1-5　A restraint of trade clause is treated differently: the length of delay to trial may be a factor in whether an interlocutory injunction is granted (Lansing Linde Ltd v Kerr).
- H1-6　No employer may use a restrictive covenant to protect itself against competition per se, or to prevent an ex-employee from using the skill and knowledge learnt in the course of employment.
- H1-7　The American Cyanamid principles also apply to cases concerning restraint of trade (Lawrence David Ltd v Ashton).
*条件与测试*
- H1-8　A quia timet injunction requires some prospect of breach and a risk of future injury justifying immediate relief (Morris v Redland Bricks Ltd).
- H1-9　Delay in bringing the application is relevant to irreparable harm; unexplained delay of about six weeks or more may weigh against relief (King Fung Vacuum Ltd v Toto Toys Ltd).
- H1-10　Where an injunction may cause irremediable prejudice, the court may require a high degree of assurance that it will prove rightly granted (Shih-Hua Investment Co Ltd v Zhang Aidong).
- H1-11　The court must balance conflicting public interests, such as freedom of speech and duties of confidence, where they arise (University of Hong Kong v Hong Kong Commercial Broadcasting Co Ltd).
- H1-12　A misuse-of-confidential-information claim requires confidential information, communication in circumstances importing confidence, and unauthorised use (Lam Tai Hong v Linda Chih Ling Koo).
- H1-13　For an express negative or restrictive covenant, once a serious issue to be tried is established the lecture treats the balance of convenience test as not applied, because the defendant’s promise should be upheld (Lansing Linde Ltd v Kerr).
*例外*
- H1-14　The court may grant interim injunctions in aid of substantive proceedings outside Hong Kong where just and convenient (High Court Ordinance ss.21L, 21M).
- H1-15　Where there is no arguable defence and injunctive relief is justified, the court need not consider the balance of convenience (Yeko Trading Ltd v Chow Sai Cheong Tony).

**后果句**
- H1-R1　If damages would adequately compensate the applicant, the application fails without any balance of convenience exercise.

**常见错误**
- 若两边钱都不能补，比较不可逆损害、延误、最后无争 status quo 和 lower risk of injustice。
- 用具体市场、客户或秘密损失，不能只说重大。

**范文**

**【无可挽回损害】**

There is a serious issue over [受保护权利]. If [被告正在做的动作] continues, the information will cease to be confidential. A later award cannot restore secrecy. Under American Cyanamid preserve [申请前无争议状态], subject to an adequate undertaking.

**【金钱足够】**

Since [首次知悉日] the loss from [被告正在做的动作] has been recorded in [可准确量化的销售记录]. If D can pay, damages can compensate P and the restraint is unnecessary.

**【双方损害均难估】**

Compare the irreversible consequences either way. Preserving [申请前无争议状态] rather than imposing a new commercial arrangement carries the lower risk of injustice.



> **长题需要展开时**
> There is a serious issue to be tried because [right] conflicts with [act]. Under American Cyanamid, refusal would leave P with [irreversible loss] which damages could not adequately repair even if D could pay. If relief is granted wrongly, D’s [measurable loss] can be met under P’s undertaking. The balance of convenience therefore favours [narrow restraint] preserving [last uncontested position]. A wider order would expose D to [disproportionate harm].

> **事实改变时**　If reliable sales records permit a monetary assessment and D can pay, explain why damages would adequately protect P pending trial.

**连带考点**：F4 · F7 · F10 · F12 · H2 · H3 · H5 · J2
<!-- END:compiled H1 -->

### H2 强制令与实质终局

> **本块回答**：要求对方做某事的强制令门槛为何更高。强制令须有很高把握或强表面证据；会实际终结争议的按终局标准审视。

**判断次序**
- 申请的禁令是要求对方做某事，还是禁止他做某事？
 - 要求对方做某事（例如拆除、恢复原状）→ 须有很高的把握或强的表面证据，因为对方即使胜诉也可能无法复原（抄 H2-3）；强制性临时济助属例外（抄 H2-R1）；整段答案见下方范文「实质强制」
 - 只是禁止将来的行为 → 一般只问有没有须审讯的严肃争议，不在中间阶段裁决是非（抄 H2-1），看 H1；整段答案见下方范文「仅阻止未来行为」
- 临时命令会实际终结整个争议吗？
 - 会 → 法院可要求申请人证明在审讯中至少可能胜诉（抄 H2-2）；整段答案见下方范文「会实际终结争议」

**情形区分**：实质强制；仅阻止未来行为；会实际终结争议。下面范文按这些情形分段。

<!-- BEGIN:compiled H2 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0B.5 相对实力与强制性临时禁制令（CO13；答题块原文，深查看该节）

**题面信号**：已完成交付，原告要拆除或恢复。另有商品尚未推出。

**给分句**
- H2-1　Ordinarily the court decides only whether there is a serious issue to be tried and does not resolve the merits at the interlocutory stage.
- H2-2　Where the interim order would effectively dispose of the action, the court may require the applicant to show that it is at least likely to succeed at trial (Zheng Lie Lie (No.1); Brave Venture).
- H2-3　A mandatory interim injunction requires a high degree of assurance or a strong prima facie case, because the respondent may be unable to restore the former position even if it succeeds at trial (De Falco; Shepherd Homes).

**后果句**
- H2-R1　Mandatory interim relief is exceptional (Pfizer); without the higher showing the court leaves the matter to trial.

**常见错误**
- 避免仅靠否定措辞降低门槛。
- 被告提出申请人明知而拖延、默许、不可逆重建。
- 改求短期维持、加速审讯或较窄承诺。

**范文**

**【实质强制】**

The order concerning [产品或工程名称] is mandatory in substance. D has already completed [已完成的具体行为] and would have to [须撤销或重做的动作]. Reversal would be costly. The court ordinarily requires a high degree of assurance of success.

**【仅阻止未来行为】**

Relief concerning [另一款尚未推出的产品] is prohibitory. No launch has occurred. Apply the ordinary interim test separately rather than assuming the same balance as for [产品或工程名称].

**【会实际终结争议】**

The event on [一次性活动日期] will have passed before trial. An interim decision would effectively dispose of the action. Address whether P is at least likely to succeed at trial and whether an expedited trial is feasible.



> **长题需要展开时**
> The order is mandatory in substance because D must [undo completed act]. The court ordinarily needs a high degree of assurance that it will prove right at trial. For [unlaunched product] a prohibitory order would preserve the existing position. If interim relief would effectively dispose of the action before trial, explain why P is at least likely to succeed at trial. Compare the cost of reversal, P’s delay and whether an expedited trial would create less risk of injustice.

> **事实改变时**　If both products can be considered separately, refuse relief for the established line without necessarily refusing protection against the imminent launch.

**连带考点**：H1 · H3 · H5 · J2
<!-- END:compiled H2 -->

### H3 通知、法院与聆讯

> **本块回答**：申请禁令要不要通知对方、向哪个法院申请、聆讯怎么安排。紧急情况可单方申请但须回答 PD 11.1 两个问题；程序步骤框架按次序写。

**判断次序**
- 要不要通知对方？
 - 一般做法 → 以双方传票申请（抄 H3-1）
 - 紧急 → 可凭誓章单方申请；按 PD 11.1 回答两个问题：是否等不及一般聆讯，通知会不会让对方转移资产或销毁证据（抄 H3-1、H3-2）
 - 短时间通知仍能保护标的 → 给对方实际的通知，法院可以「有通知的单方」方式聆讯（抄 H3-3）；整段答案见下方范文「短通知可行」
 - 通知会使济助落空 → 不通知；整段答案见下方范文「通知会使救济落空」
- 还没有起诉吗？
 - 紧急时可在起诉前批出禁令，条件是承诺随即发出令状或原诉传票（抄 H3-5）
 - 原诉文件没有申索禁令的，任何一方在审讯前后仍可申请（抄 H3-4）
- 后续程序（送达、复讯）→ 整段答案见下方范文「接程序段」

**情形区分**：短通知可行；通知会使救济落空；接程序段。下面范文按这些情形分段。

<!-- BEGIN:compiled H3 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0D.1 紧急程度、保密需要与通知（CO13；答题块原文，深查看该节）

**程序步骤框架**（「怎样申请紧急禁令」题按步编号写）

【紧急单方申请】

> (1) Decide notice: the default is an inter partes summons. Ex parte application is justified only where the matter cannot wait for an inter partes hearing, or notice would prompt the removal of assets or destruction of evidence — answer both PD 11.1 questions in the affidavit. (2) Where short notice still protects the subject matter, give informal notice and the court may hear the application "ex parte on notice". (3) If proceedings are not yet commenced, the injunction may still be granted on an undertaking to issue the writ or originating summons forthwith. (4) Support with an affidavit giving full and frank disclosure and an undertaking as to damages. (5) After the ex parte order: serve the order and evidence on the respondent, and attend the return day fixed by the court, when the respondent may apply to discharge or vary and the court decides continuation and costs.

**题面信号**：情况紧急但对方可在短时间内出庭，或预告会使救济落空。

**给分句**
- H3-1　The usual route is an inter partes summons. In an urgent case the applicant may apply ex parte on affidavit; if proceedings cannot first be issued, the applicant must explain why and may produce a draft writ and statement of claim.
- H3-2　Under PD 11.1 ¶7 the applicant must address two questions: whether the order is needed before an ordinary hearing can be listed, and whether notice would enable the respondent to dissipate assets or destroy evidence.
- H3-3　If short notice can still protect the subject matter, the applicant should give the respondent practical notice; the court may then hear the application ex parte on notice.
- H3-4　Any party may apply for an injunction before or after trial even if the injunction was not claimed in the originating process (O.29 r.1(1)).
- H3-5　Before proceedings are issued, an urgent injunction may be granted on terms providing for issue of the writ or originating summons (O.29 r.1(3)).

**期限句**
- H3-T1　Master 期限表「禁令 Summons Day」行（期限表；算日按 Master「算日方法」八步）：通常 ≥2 clear days；PD 5.3 ¶¶7.1.3、7.3：bundle 至少 24 小时（尽量 48） 周五例：申请人 skeleton 周三 09:30，答辩人周四 14:30；遇假期或改期重算；区域法院核 PD 27
- H3-T2　O.3 r.2(4): Where the act is required to be done a specified number of clear days before or after a specified date, at least that number of days must intervene between the day on which the act is done and that date.
- H3-T3　O.3 r.2(5): Where, apart from this paragraph, the period in question, being a period of 7 days or less, would include a specified day , that day shall be excluded. A specified day means a Saturday, a general holiday, a gale warning day, a black rainstorm warning day, or (where the act is to be done at an office of the Court) another day on which the office is closed (O.3 r.2(6)).

**常见错误**
- 普通申请至少 2 clear days。
- PD 5.3 专项通常周五 10 时，bundle 至少 24 小时并争取 48。
- 获令后交文件、安排 return date。

**范文**

**【短通知可行】**

Seek an urgent hearing before a Judge ex parte on notice. [迫近事件及时刻] prevents ordinary notice, but D can be told at [可以通知对方的最快时间] without defeating the relief.

**【通知会使救济落空】**

Proceed without notice. [能证明该能力的记录] shows that D can move [预告后可转移的款项或材料] before the court intervenes. Explain the urgency and disclose the best contrary account.

**【接程序段】**

File the writ or give the urgent undertaking to issue, supporting affidavit, skeleton, draft order and return summons. Offer the undertaking as to damages. Serve the order and papers promptly and return inter partes on [拟复讯日].



> **长题需要展开时**
> Apply to a Judge inter partes if time permits. Here [immediate event] justifies an urgent hearing. Give short notice if D can be heard without defeating the purpose. Proceed without notice only because [specific risk on warning]. Lodge the originating process or an undertaking to issue urgently, sworn evidence, skeleton, draft order and return-date summons. Serve the order and supporting material promptly after grant. Seek an early inter partes return date and directions for responsive evidence.

> **事实改变时**　If warning poses no real risk, explain why short notice and a prompt return hearing protect both sides. Urgency alone does not explain complete secrecy.

**连带考点**：B8 · H1 · H2 · H5 · H6 · J2 · M1 · Master「算日方法」
<!-- END:compiled H3 -->

### H4 充分披露与撤令

> **本块回答**：单方申请要披露到什么程度、漏报的后果是什么。所有重要事实包括不利事实都要披露；重大漏报可致撤令，重新申请门槛更高。

**判断次序**
- 单方申请时，申请人要披露什么？
 - 所有重要事实，尤其是不利事实和可预见的抗辩（抄 H4-1）；包括经适当查询就会知道的事实，是否重要由法院判断（抄 H4-2）
 - 会影响法官判断的事实，即使申请人认为不重要也要披露（抄 H4-3）；要把法院引到相关段落，只附证物不够（抄 H4-5）
 - 单方阶段情况有重大改变 → 要通知法院（抄 H4-4）
- 代表哪一方？
 - 代表申请人：客户想略去不利或难为情的事实 → 必须披露；漏报可导致拒绝批出 Mareva（抄 H4-R3）；整段答案见下方范文「代表申请人」
 - 代表被申请人：要以有力证据指出被隐瞒的重要事实（抄 H4-R2）；重大漏报一般导致撤销单方命令，不考虑案情（抄 H4-R1）；整段答案见下方范文「代表被申请人」
- 命令撤销后申请人想重新申请 → 整段答案见下方范文「重新批令」

**情形区分**：代表被申请人；代表申请人；重新批令。下面范文按这些情形分段。

<!-- BEGIN:compiled H4 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0D.4 披露不足、错误陈述及撤令裁量（CO13；答题块原文，深查看该节）

**题面信号**：申请人漏写许可、抵销、失败申请、拖延或无辜解释；或申请人一方的客户想在誓章中略去不利或难为情的事实。

**给分句**
- H4-1　On an ex parte application the applicant must make full and frank disclosure of all material facts, especially adverse facts and foreseeable defences (R v Kensington Income Tax Commissioners; Brink’s-MAT; Bank Mellat v Nikpour).
- H4-2　The duty extends to facts the applicant would have known on proper inquiries. Materiality is for the court, not the applicant.
- H4-3　A fact that would affect the judge’s assessment must be disclosed even if the applicant regards it as unimportant (Tsai Lee Ting).
- H4-4　While the matter remains ex parte, the applicant must update the court on any material change (Hanjin Shipping Co Ltd v Grand King Shipping Ltd).
- H4-5　The applicant must direct the court to the material passages; exhibiting the documents is not enough (Rever (AMA) Salon; Standard Chartered).

**后果句**
- H4-R1　Material non-disclosure ordinarily leads to discharge of the ex parte order without regard to the merits, so that the applicant keeps no advantage gained by it (Candy Fong Fong; Citibank; Tiong King Sing).
- H4-R2　A respondent seeking discharge must identify, with cogent evidence, the material fact that was withheld (Carmon).
- H4-R3　Failure to include all material facts may lead to a refusal of the Mareva injunction.

**常见错误**
- material non-disclosure 可导致撤令及不利讼费，即使本来有实体案。
- 另问重新批令是否适当，考虑重要性、意图、补救及双方损害。

**范文**

**【代表被申请人】**

Seek discharge under O.32 r.6. The omitted [漏披露的文件] states “[对方最有利的原文]”. That bears directly on the justification for restraining [受影响的资产或救济]. A fair presentation under Brink’s-MAT required P to put it before the Judge.

**【代表申请人】**

Disclose [漏披露的文件] immediately. It came to light on [发现日] and was corrected on [主动纠正日]. Explain the inquiries made, the omission and whether [受影响的资产或救济] should be removed from the order.

**【重新批令】**

Even if the original order is discharged, assess afresh on the complete evidence whether narrower inter partes relief is justified. Deal separately with the costs of the omission.



> **长题需要展开时**
> D should apply under O.32 r.6 to discharge or vary the order. The omitted [document] mattered because it supported [defence] and could have altered [scope or decision]. Under Brink’s-MAT the applicant had to make reasonable inquiries and present material adverse facts fairly. Seek discharge and costs. On any request for a fresh order, address the seriousness and cause of the omission, its prompt correction and whether narrower protection is still justified.

> **事实改变时**　A discharge for non-disclosure does not conclude the underlying claim. Decide afresh whether the now-complete evidence justifies inter partes relief.

**连带考点**：B8 · D6 · H5 · H6 · H8 · H10
<!-- END:compiled H4 -->

### H5 赔偿承诺与强化

> **本块回答**：禁令申请人必须作出的损害赔偿承诺是什么、财力不足怎么办。承诺由法院执行；无证据显示有能力的可被要求强化担保或拒绝批令。

**判断次序**
- 申请人通常要给损害赔偿承诺，由法院执行，不是双方之间的合同（抄 H5-1）
- 申请人有能力兑现承诺吗？
 - 没有证据显示有能力 → 法院可要求更多证据或加强担保，或拒绝批令（抄 H5-2）
 - 财力薄弱又对批令有重要影响 → 单方聆讯时必须披露，隐瞒可导致撤销（抄 H5-R1）
- 要不要加强担保（fortification）？
 - 禁令可能造成重大损失，承诺有不能执行的实际风险 → 可命令加强（抄 H5-3）
 - 有资料支持 → 按净利润计算，例如每月 10 万、到审讯 12 个月，加强 120 万（抄 H5-4）；整段答案见下方范文「有资料支持补强」
 - 只有营业额 → 不能直接用营业额计算；整段答案见下方范文「只有营业额」

**情形区分**：有资料支持补强；只有营业额。下面范文按这些情形分段。

<!-- BEGIN:compiled H5 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0C.3 强化担保的条件与计算（CO13；答题块原文，深查看该节）

**题面信号**：原告在誓章承诺赔偿，未说明财力，被告面临长期停业。

**给分句**
- H5-1　The applicant normally gives the court an undertaking as to damages. It is enforced by the court and is not a contract between the parties (Chinacast).
- H5-2　If the applicant cannot show the means to honour the undertaking, the court may require further evidence or fortification, or refuse the order (Wah Nam; Lau Tak Wah Andy v Hang Seng Bank).
- H5-3　Fortification may be ordered where the injunction may cause substantial loss and there is a real risk that the undertaking cannot be enforced (Banco de Chile). The loss is estimated on evidenced net profit, not turnover.
- H5-4　For example, a net profit loss of HK$100,000 a month for the 12 months to trial supports fortification of HK$1,200,000, payable within 28 days failing which the injunction lapses.

**后果句**
- H5-R1　Financial weakness that is material to the grant must be disclosed at the ex parte hearing; concealment may lead to discharge (Manor Electronics; Wah Nam).

**常见错误**
- 课堂每月净损失 10 万乘 12 月为 120 万，28 日是拟令所定履行期。
- 核命令有无逾期解除条款。
- 不得用营业额替代净损失。

**范文**

**【有资料支持补强】**

Seek fortification of P’s undertaking. Deduct avoided monthly costs of HK$[每月节省开支] from the HK$[每月少收收入] reduction in receipts. The net HK$[相减后净额] over [距审讯月数] months supports security of HK$[净额乘月数]. Ask for a bond or payment into court by [建议缴存期限] with express provision for default.

**【只有营业额】**

Turnover does not measure the loss caused by the injunction. Obtain accounts and evidence of P’s ability to meet the undertaking before fixing an amount.



> **长题需要展开时**
> D should seek fortification of P’s undertaking as to damages. Produce accounts showing the probable loss caused by the restraint and evidence that P may not honour its undertaking. On net loss of HK$100,000 per month for twelve months, seek HK$1.2 million by payment into court or bond within 28 days, with express provision for discharge on default. Turnover overstates the exposure because avoided expenses must be deducted.

> **事实改变时**　If the alleged loss would have occurred without the restraint, remove it from the estimate and explain why the remaining figure is attributable to the order.

**连带考点**：H1 · H2 · H3 · H4 · H10 · J2
<!-- END:compiled H5 -->

### H6 Mareva 冻结

> **本块回答**：能否取得冻结被告资产的 Mareva 禁令。四项要件缺一不可：良好可争辩案情、在港资产、真实转移风险、便利衡量；用所需证据清单核对誓章内容。

**判断次序**
- Mareva 要证明四项：
 - ① 有良好的可争辩案情（抄 H6-1）
 - ② 被告在香港有资产；申请全球冻结的，要证明本地资产不足、境外有足够资产（抄 H6-2）
 - ③ 有资产被转移以致判决落空的实际风险（抄 H6-3）
 - 只是正常变卖资产 → 不足以证明风险；整段答案见下方范文「只有变现」
 - 有具体、不寻常的资产转移 → 可以证明风险；整段答案见下方范文「有具体异常转移」
 - ④ 便利平衡，并全面坦白披露、给出有财力支持的损害赔偿承诺（抄 H6-4）；披露看 H4，承诺看 H5
- 任何一项不成立 → 必须拒绝；即使都成立，漏报、冻结上限过高等也可导致拒绝或撤销（抄 H6-R1）
- 命令批出后：被告可申请更改，以支付有客观理由的一般业务开支（抄 H6-5）；送达和银行看 H8

**情形区分**：只有变现；有具体异常转移。下面范文按这些情形分段。

<!-- BEGIN:compiled H6 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0E.2 准入条件与证据（CO13；答题块原文，深查看该节）

**所需证据**（「Mareva 申请需要什么证据／为何证据不足」题逐项写，每项说明作用）

1. **良好的可争辩案情**：誓章须陈述申索事实基础，达到 good arguable case（高过 serious question）。
2. **被告在港资产**：誓章须识别资产种类与所在——[银行户口／物业／业务]；申请全球冻结的，另须证明本地资产不足而境外有足够资产。
3. **资产转移的实际风险**：必须指出具体、不寻常的转移或耗散行为——[异常转账／低价转让／结束业务]；正常营商的变卖不足证风险，这正是证据不足最常见的失败点。
4. **全面坦白披露**：誓章须同时披露对被告有利的情节与抗辩，漏报本身可导致撤销。
5. **损害赔偿承诺及财力**：承诺须由有财力支持的主体作出，说明财力证明。
6. 便利平衡与冻结上限：上限不应超过申索额加利息讼费的合理估算。

**答题框架**

> The evidence is insufficient. A Mareva injunction requires a good arguable case, assets within the jurisdiction, a real risk of dissipation and full and frank disclosure with a fortified undertaking as to damages. Here the affirmation [只证明被告正常变卖资产／未识别在港资产／未披露有利被告的事实]; in particular [第几项] is not made out because [对照]. To improve, the plaintiff should exhibit [具体异常转移的证据／银行记录／资产清单].

**题面信号**：债权人发现变卖股票或清空账户，主张金钱赔偿。

**给分句**
- H6-1　The applicant must show a good arguable case on the merits (Nicekind): more than a serious issue to be tried, less than a strong prima facie case, and not necessarily a better than even chance.
- H6-2　The applicant must show assets within the jurisdiction; for a worldwide order, insufficient local assets and sufficient assets abroad.
- H6-3　The applicant must show a real risk that, unless restrained, the respondent will dissipate assets so that a judgment cannot be enforced (Great Wall).
- H6-4　The court weighs the balance of convenience, and the applicant must make full and frank disclosure and give an undertaking as to damages supported by evidence of means.
- H6-5　A Mareva injunction may be varied to permit payment of ordinary business expenses where objectively justified.

**后果句**
- H6-R1　If a good arguable case or a real risk of dissipation is not shown, the Mareva injunction must be refused. Even where both are shown, non-disclosure, an excessive cap or oppression may lead to refusal or a narrower order.

**常见错误**
- 单纯套现、贫穷或外居不足。
- 限额包含有依据的本金利息费用，保留生活、法律及正常营业例外。
- 冻结不赋予物权优先。

**范文**

**【只有变现】**

Although [原始转账或授权文件] supports a good arguable case and [香港资产及银行] identifies local assets, a sale of shares merely converts one asset into cash. There is no evidence that execution will be frustrated. Seek destination records before applying.

**【有具体异常转移】**

The transfer on [可核的异常转款日期] to [出售后资金去向] follows the disputed payments and puts the proceeds beyond ordinary enforcement. That supports a real risk of dissipation. Seek a Mareva order capped at HK$[可证明的冻结上限], with ordinary living, business and legal allowances and an undertaking as to damages.



> **长题需要展开时**
> A freezing order is premature on the present evidence. [Records] support a good arguable case and identify assets in Hong Kong, but selling shares may simply convert one local asset into another. Obtain transfer instructions, destination accounts, concealment evidence and an explanation of past evasive conduct. If these show a real risk that enforcement will be frustrated, seek a capped Mareva order with ordinary living, legal and business allowances. Explain why the order is just and convenient.

> **事实改变时**　If the securities remain traceable as cash in Hong Kong, identify an additional fact linking the sale to frustration of enforcement before seeking a freeze.

**连带考点**：A5 · D6 · H3 · H4 · H7 · H8
<!-- END:compiled H6 -->

### H7 财产权、收款公司与银行

> **本块回答**：被骗款项进了别人账户时，能否用专有禁令追踪保全。能追踪到特定资产的申请专有禁令；电邮诈骗可同时配合 Mareva 与披露命令。

**判断次序**
- 款项进了谁的账户？申请人能不能追踪自己的财产？
 - 能追踪到特定资产或其收益 → 申请专有禁令，在权益决定前保全该资产（抄 H7-1）；要指明资产及其与申请人财产的联系，并满足 American Cyanamid（抄 H7-2）；整段答案见下方范文「有可追踪权利」
 - 电邮诈骗 → 可同时申请专有禁令和 Mareva（抄 H7-3）
 - 只能证明收款公司与被告个人有关联 → 不能单凭关联冻结该公司的资产；整段答案见下方范文「公司仅与个人关联」
 - 有证据显示第三方持有的资产实益属于被告 → 可纳入 Mareva（抄 H7-4）；整段答案见下方范文「另有代持证据」

**情形区分**：有可追踪权利；公司仅与个人关联；另有代持证据。下面范文按这些情形分段。

<!-- BEGIN:compiled H7 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0F. 所有权禁制令（CO13；答题块原文，深查看该节）

**题面信号**：被骗款进入另一公司账户，原告想冻结所有相关主体。

**给分句**
- H7-1　A proprietary injunction preserves a specific asset or its traceable proceeds claimed by the applicant until title is decided (Societe Generale). A Mareva injunction only prevents dissipation of assets available for execution (Polly Peck).
- H7-2　For a proprietary injunction the applicant must identify the asset or proceeds and their link to the applicant’s property, and satisfy American Cyanamid; it need not prove a real risk of dissipation.
- H7-3　In an email fraud the court may grant both a proprietary injunction over traceable funds and a Mareva injunction (Tiger Resort).
- H7-4　Where the evidence shows that assets held by a third party belong beneficially to the defendant, they may be included in the Mareva injunction (SCF Finance v Masri).

**常见错误**
- 亲属或控股关系本身不足。
- 普通银行收令须遵守已涵盖范围，通知不会自动扩大命令或令银行承担实体责任。
- 资料另走 F5。

**范文**

**【有可追踪权利】**

P claims a proprietary interest in [可追踪款项及去向]. Identify the traceable balance in [所属账户] and seek protection of that specific property rather than a general freeze.

**【公司仅与个人关联】**

[共同股东]’s control of [收款公司] does not establish that [收款公司]’s assets can satisfy a judgment against D. Notice to the bank cannot cure that defect.

**【另有代持证据】**

The statement “[代持或归属原文]” gives good reason to suppose that the balance held by [收款公司] is available to satisfy judgment against D. Seek Chabra relief against the joined company limited to that balance.



> **长题需要展开时**
> Trace [transfer] into [identified asset] and seek proprietary protection if P can show a serious issue as to title. For a personal claim against the recipient identify the independent cause and evidence. If none exists, seek Chabra relief only on evidence giving good reason to suppose the nominee holds assets available to satisfy judgment against the principal defendant. Common ownership alone is insufficient. Giving the bank notice cannot extend the order to assets outside its scope.

> **事实改变时**　If D2 received the funds for its own benefit, examine the substantive claim against D2 first. Separate incorporation still matters even where D1 directs D2.

**连带考点**：A5 · F5 · H6 · H8
<!-- END:compiled H7 -->

### H8 令后转账与藐视

> **本块回答**：冻结令批出后什么时候生效、要送达谁、违反后果是什么。宣告时即生效但无追溯力；须立即送达被告并通知银行；知情协助违反的可构成藐视。

**判断次序**
- 冻结令什么时候生效？法官宣告时即生效，约束其后的交易，没有追溯力（抄 H8-1）
 - 在命令作出前已做的交易 → 不受约束；整段答案见下方范文「行为先于命令」
- 命令批出后要做什么？立即送达被告，并通知持有资产的银行，写明账户、上限、例外和期限（抄 H8-2）；整段答案见下方范文「命令要送达谁」
 - 银行未收到通知前不会停止提款（抄 H8-3）
- 银行收到通知前，被告或其亲友想把钱取走吗？
 - 被告本人已知道命令 → 安排他人在银行接获通知前取款，仍属违反命令，可构成藐视（抄 H8-R1）；整段答案见下方范文「本人已知，银行未知」
 - 第三人知道命令而故意协助违反 → 可构成藐视，可被监禁、罚款或扣押财产（抄 H8-4）；整段答案见下方范文「第三人」

**情形区分**：本人已知，银行未知；行为先于命令；第三人。下面范文按这些情形分段。

<!-- BEGIN:compiled H8 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0E.6 标准命令、银行通知及费用例外（CO13；答题块原文，深查看该节）

**题面信号**：冻结令已宣告但银行尚未接获通知，被告或其亲友想在此之前取款或转移资产。

**给分句**
- H8-1　A Mareva injunction takes effect as soon as it is pronounced by the judge and binds later dealings with the listed assets. It has no retrospective effect.
- H8-2　After the order the applicant must forthwith serve the defendant and notify the banks holding the assets, giving enough detail to identify the accounts, the cap, the exceptions and the duration (Guinness Peat Aviation).
- H8-3　A bank does not stop withdrawals merely because the order has been made; until it is notified, the assets may be removed.
- H8-4　A third party who, with notice of the order, knowingly assists or permits a breach may be in contempt and liable to imprisonment, a fine or sequestration.

**后果句**
- H8-R1　A defendant who arranges for another person to withdraw frozen funds before the bank is notified still breaches the order and risks contempt.

**常见错误**
- 被告如需支付费用先求 variation。
- 第三人明知而协助违反有 contempt 风险。
- 分别核 penal notice、送达或获豁免及证明要求。

**范文**

**【本人已知，银行未知】**

The order took effect when pronounced at [宣告时刻]. D knew of it at [本人获悉时刻]. D cannot instruct [协助人姓名] to make the prohibited transfer at [拟转款时刻] merely because the bank was not notified until [银行接获通知时刻]. D risks contempt.

**【行为先于命令】**

A completed disposition at [拟转款时刻] predates pronouncement at [宣告时刻]. The order does not operate retrospectively. Trace the proceeds and examine any later dealing separately.

**【第三人】**

Establish what [协助人姓名] knew before assisting. Knowing assistance may amount to contempt. A transfer processed without knowledge does not by itself establish that state of mind.

**【命令要送达谁】**

Serve the order on D and on every bank holding D’s accounts. Any person with notice of the injunction must not knowingly assist a breach and must take reasonable steps to preserve the frozen assets (Z Ltd v A-Z and AA-LL). Notice to the banks therefore stops any transfer out of the accounts.




> **长题需要展开时**
> D must not instruct his sister to sell the restrained shares and transfer the proceeds. The order took effect when pronounced and D knows of it. The bank’s ignorance does not postpone D’s obligation. A knowing assistant may also face contempt proceedings. Check the precise cap and exceptions, seek variation before dealing and notify the relevant banks immediately. An earlier completed disposition is a different issue from a dealing after the order.

> **事实改变时**　If a bank is notified after D has dealt, establish separately what each actor knew and when. Do not infer knowing assistance from processing alone.

**连带考点**：B8 · D6 · H4 · H6 · H7
<!-- END:compiled H8 -->

### H9 Search order 与保全

> **本块回答**：能否取得搜查对方处所的 Anton Piller 命令。门槛极高：强表面证据、严重损害、证据灭失的真实可能；较窄保全足够的不用它。

**判断次序**
- 要申请搜查令（Anton Piller）吗？门槛很高，要同时证明：
 - 每项诉因都有很强的表面证据（抄 H9-1）
 - 对申请人实际或可能的损害非常严重（抄 H9-2）
 - 证据重要，且给予通知就有被销毁或转移的实际可能（抄 H9-3）
 - 执行造成的损害合乎比例；先考虑交出物件或保全令是否足够（抄 H9-4）
 - 四项都成立 → 整段答案见下方范文「高门槛成立」；较窄的命令已足够 → 依 O.29 r.2 申请扣留、保管、保全或查验争议财产（抄 H9-5）；整段答案见下方范文「较窄保全足够」
- 代表被告：执行时有什么权利？
 - 标准命令所定时间以外可拒绝进入（抄 H9-7）；可寻求法律意见并立即申请更改或撤销，期间要让对方律师进入但不得开始搜查（抄 H9-8）；整段答案见下方范文「执行限制」
 - 可紧急申请撤销或更改，通常要有通知并附誓章（抄 H9-6）
- 申请人只显示一般的保全需要又隐瞒重要事实 → 复讯时命令可被撤销，取得的材料限制使用（抄 H9-R1）

**情形区分**：高门槛成立；较窄保全足够；执行限制。下面范文按这些情形分段。

<!-- BEGIN:compiled H9 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0G.3 搜索令的证据门槛（CO13；答题块原文，深查看该节）

**题面信号**：担心电脑记录被毁，客户要求直接进入取走全部设备。

**给分句**
- H9-1　The applicant must show by affidavit a strong prima facie case on each cause of action (Ng Chun Fai Stephen v Tamco; NHS Luton).
- H9-2　The actual or potential damage to the applicant must be very serious.
- H9-3　The evidence must be important, and there must be a real possibility that it will be destroyed or removed if notice is given (Yousif v Salama).
- H9-4　The harm caused by execution must be proportionate; the court first considers whether delivery up or a preservation order would suffice (Lock International).
- H9-5　The court may order detention, custody, preservation or inspection of property that is the subject matter of the cause or matter (O.29 r.2(1)).
- H9-6　A defendant may seek urgent discharge or variation of an Anton Piller order, ordinarily on notice supported by sworn evidence (Hallmark Cards Inc v Image Arts Ltd).
- H9-7　The respondent may refuse entry outside the hours and days specified in the standard order.
- H9-8　The defendant may seek legal advice and apply at once to vary or discharge the order while permitting entry but not the start of the search.

**后果句**
- H9-R1　If the applicant shows only a general need to preserve evidence and withholds material facts, the order may be discharged at the return date and use of the material restricted.

**常见错误**
- PD 11.2 由独立 supervising solicitor 解释，限已列物品、团队、时间，保护特权及取法律意见机会。
- 不得强行进入，拒绝则回庭。

**范文**

**【高门槛成立】**

Seek a search order for [具体物件] at [存放地点]. [证明占有的记录] identifies possession and “[毁证言行原文]” shows a real danger of destruction before notice can be given. Show a strong prima facie case, serious potential harm and why evidence loss cannot be repaired.

**【较窄保全足够】**

Removing everything would disrupt [正常业务受阻范围]. Under the graduated approach in Lock International seek delivery up or preservation under O.29 r.2 if that removes the risk.

**【执行限制】**

Use the PD 11.2 safeguards and an independent supervising solicitor. Confine access to listed items, protect privileged material and allow advice. Never force entry. Report refusal to the court.



> **长题需要展开时**
> Seek a search order only if [evidence] establishes a strong prima facie case, serious actual or potential damage, clear possession of incriminating material and a real possibility of destruction. Show that execution would be proportionate and why delivery up or preservation under O.29 r.2 would fail (Lock International). Make full and frank disclosure. Use the PD 11.2 safeguards, an independent supervising solicitor, a defined team and listed items. Allow advice and isolate privileged material. No forcible entry is authorised. Record refusal and return to court.

> **事实改变时**　A search order preserves identified evidence. It is not permission to enter by force or to search generally for a cause of action.
<!-- END:compiled H9 -->

### H10 冻结解除及判后追收

> **本块回答**：冻结令如何延续到判后、想解除或更改怎么办。判后延续至执行；情况重大改变或提供足够承诺的可申请变更。

**判断次序**
- 冻结令在什么阶段？可在审讯前申请、判决后延续，或判决后执行前申请；标准命令通常维持到复讯日（抄 H10-1）
- 想更改或解除冻结令吗？
 - 理由：情况有重大改变、原命令有错误，或被告提供足够的承诺（抄 H10-2）；整段答案见下方范文「申请变更」
 - 被告要动用款项 → 以预算、账单或薪金记录支持，不要笼统要求「正常开支」（抄 H10-4）；法院客观判断释放资金是否公正，或被告是否证明属一般业务开支（抄 H10-3）
- 判决后原告想取得被冻结的款项吗？
 - 冻结令本身不会把钱交给原告，要另行执行（查找资产看 L1，扣押动产看 L2，银行扣债看 L3，押记与出售看 L4）；整段答案见下方范文「个人判债」或「声称直接取得被冻结款项」
- 指控对方藐视 → 要指出命令中清楚的条款，按适用程序证明违反（抄 H10-R1）

**情形区分**：个人判债；声称直接取得被冻结款项；申请变更。下面范文按这些情形分段。

<!-- BEGIN:compiled H10 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0E.7 存续、变更与解除（CO13；答题块原文，深查看该节）

**题面信号**：被告提出可替代担保，或原告已经取得缺席判决想直接领钱；复讯时法院押后聆讯，并定下存档誓章、书面陈词的期限，问各项最后日期。

**给分句**
- H10-1　A freezing order may be sought before trial, continued after judgment, or sought after judgment before execution. The standard order usually runs to the return date and may lapse on payment into court or the provision of security.
- H10-2　A party may apply to vary or discharge the order on a material change, an error in the original order, or an adequate undertaking from the defendant.
- H10-3　Under SFC v Qunxing Paper the court asks objectively whether releasing funds is just; under an ordinary Mareva the defendant may show that a payment is an ordinary business expense that is due or recurring.
- H10-4　The defendant should support a variation with budgets, bills or payroll records rather than seeking “normal expenses” in general terms.

**后果句**
- H10-R1　A party alleging contempt must identify a clear term of the order and prove the breach by the applicable procedure.

**期限句**
- H10-T1　O.3 r.2(2): Where the act is required to be done within a specified period after or from a specified date, the period begins immediately after that date.
- H10-T2　O.3 r.2(4): Where the act is required to be done a specified number of clear days before or after a specified date, at least that number of days must intervene between the day on which the act is done and that date.
- H10-T3　O.3 r.2(5): Where, apart from this paragraph, the period in question, being a period of 7 days or less, would include a specified day , that day shall be excluded. A specified day means a Saturday, a general holiday, a gale warning day, a black rainstorm warning day, or (where the act is to be done at an office of the Court) another day on which the office is closed (O.3 r.2(6)).

**常见错误**
- 冻结并无转移所有权。
- 要求 vesting 另证法律基础与可识别权益。
- 只有个人金钱债权时检查银行对判定债务人的债务。

**范文**

**【个人判债】**

The judgment orders “[判决救济原文]”. A freeze over HK$[已冻余额] transfers no title. For the outstanding HK$[判债余额] seek attachment of the debt owed by the bank under O.49, subject to competing rights.

**【声称直接取得被冻结款项】**

Identify a separate proprietary entitlement and a statutory basis for any vesting order. Neither follows merely from default or the earlier injunction.

**【申请变更】**

Compare [被告所提替代担保] with the outstanding HK$[判债余额]. Offer equivalent protection and seek variation before dealing with the restrained asset.



> **长题需要展开时**
> A freezing order does not transfer the balance to P. Maintain protection only so far as needed pending enforcement and consider equivalent security on variation. After judgment identify whether the order declares a proprietary entitlement or merely directs payment. For a money judgment investigate attachment of the bank’s debt under O.49. For a vesting order identify an independent statutory basis and the property to which it applies. Do not infer either from default alone.

> **事实改变时**　If the judgment awards only damages, identify the debtor’s own property and seek an execution order suited to that asset.

**连带考点**：B8 · H4 · H5 · Master「算日方法」
<!-- END:compiled H10 -->

### H11 境外冻结与资产披露

> **本块回答**：资产已转境外时怎么办。本地资产不足且境外有可执行资产的申请全球冻结；资料不足的先申请资产披露誓章。

**判断次序**
- 被告把资产转到境外了吗？
 - 申请全球冻结令：要证明本地资产不足、境外有可供执行的资产、转移会危及执行（抄 H11-1）；整段答案见下方范文「本地明显不足」
 - 只知道被告有海外亲属，不清楚账户和余额 → 可申请命令被告以誓章列出超过某一价值的资产（抄 H11-3）；整段答案见下方范文「只知海外亲属」
- 通知外国银行就够了吗？不够，香港的命令在外地不能直接执行，须在当地申请承认或保全（抄 H11-2）

**情形区分**：本地明显不足；只知海外亲属。下面范文按这些情形分段。

<!-- BEGIN:compiled H11 (来源：[CO13] Interim Relief and Risk Protection System.md 答题块，勿在此处修改) -->
**制度卡**：H 卡 · 0E.5 披露、盘问与辅助救济（CO13；答题块原文，深查看该节）

**题面信号**：被告把财产转往海外亲友，原告还不清楚账号及余额。

**给分句**
- H11-1　For a worldwide freezing order the applicant must show that local assets are insufficient, that assets abroad are available for execution, and that dissipation would endanger enforcement (International Connex); delay must be explained.
- H11-2　Notifying a foreign bank of a Hong Kong order does not make it enforceable there; local recognition or protective proceedings are required (Agritrade Resources).
- H11-3　Where the applicant needs to identify the assets covered, the court may order the defendant to list by affidavit assets above a specified value (China Metal Recycling).

**常见错误**
- 命令约束被告不等于香港令已在外国执行。
- 说明当地保全途径及避免冲突的限制。
- 誓章遗漏要指出为何具体妨碍执行，不当然盘问。

**范文**

**【本地明显不足】**

Local assets of HK$[本地可执行净值] fall short of the expected HK$[预计判额]. Identify [境外资产及所在地] and exhibit [显示移资的付款指示] to justify worldwide protection under International Connex. Explain the separate local steps needed to bind an overseas bank.

**【只知海外亲属】**

A family connection abroad identifies neither an asset nor an imminent transfer. Seek targeted sworn disclosure about [需查明的具体账户] rather than asserting that foreign property exists.



> **长题需要展开时**
> Seek worldwide relief only on evidence of insufficient local assets, identifiable assets overseas and a real threat to enforcement (International Connex). Request sworn disclosure of the locations and values needed to police the order. Distinguish the personal restraint on D from steps required to bind a foreign bank locally. Coordinate any parallel orders and explain why narrower disclosure would not suffice.

> **事实改变时**　If the only material is a family relationship overseas, identify the missing transfer or asset evidence before asking for worldwide relief.
<!-- END:compiled H11 -->

## I　和解、付款与撤诉

依据卡：CO08 · CO14

### I·0 主题规则总览（取自 I 卡，即 CO14）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **接受付款后要取款。** 往届讲评：接受 sanctioned payment 后许多考生漏答取款：须按 O.22 r.17 以 Form 25 申请取出；讼费依 O.22 r.20 计至接受日。
- **不愿和解时用 sanctioned payment。** 往届讲评：被告决意抗辩到底，节省费用的方法是 sanctioned payment，不是调解。
- **付款包括利息。** 往届讲评：sanctioned payment 除另有限定外包括利息；判决额为「250 万加利息」时，须先确定利息如何计算，才能比较判决是否胜过付款。
- **逾期接受。** 往届讲评：逾期接受须双方就讼费达成协议或经法庭许可（O.22 r.15）；无特别理由时，接受方须承担 28 天期限后因迟延接受而产生的讼费。题目问命令时须写出命令。
- **drop hands 只能用 Calderbank 信。** 往届讲评：客户要撤回申索、各自承担讼费时，O.22 没有「no order as to costs」的自动后果，不能用 sanctioned offer。

### I1 和解通信

> **本块回答**：某封函件或谈话是否受 without prejudice 保护。真正就争议谈和解的无论标明与否都受保护；单纯催款不受保护。

**判断次序**
- 这封函件或这次谈话是不是真正的和解谈判？
 - 是，双方就现有争议真正在谈和解 → 不论有没有标明 without prejudice，都受保护（抄 I1-2）；未经双方同意不能作为证据（抄 I1-5）；不要用其中的让步来证明责任（抄 I1-1）；整段答案见下方范文「真实议和」
 - 只是单纯催款、没有任何妥协 → 不受保护（抄 I1-R1）；整段答案见下方范文「普通催款」
- 有没有可以使用的例外？
 - 要证明双方是否已达成有约束力的和解 → 只引用证明这一点所必需的通信（抄 I1-3）；整段答案见下方范文「只为证明和解或费用」
 - 标明 without prejudice save as to costs 的函件 → 不能在实质问题上使用，但判决后可在讼费问题上出示（抄 I1-6）；实质问题决定前不要让审讯法官看到（抄 I1-4）

**情形区分**：真实议和；普通催款；只为证明和解或费用。下面范文按这些情形分段。

<!-- BEGIN:compiled I1 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 1. 谈判（CO14；答题块原文，深查看该节）

**题面信号**：私人函件写 without prejudice，当中承认欠款，或有明显威胁。

**给分句**
- I1-1　Do not deploy [concession] on liability.
- I1-2　The parties were genuinely negotiating settlement of an existing dispute, so without prejudice protection applies irrespective of the label.
- I1-3　If the issue is whether a binding settlement resulted, identify only the communications needed for that exception.
- I1-4　Keep a letter marked without prejudice save as to costs from the trial judge until the merits have been determined.
- I1-5　Written or oral communications genuinely made without prejudice in settlement negotiations may not be adduced as evidence in the proceedings without the consent of both parties.
- I1-6　A letter marked “without prejudice save as to costs” may not be adduced on the merits, but the party reserves the right to produce it on the question of costs.

**后果句**
- I1-R1　A bare demand without compromise is different.

**常见错误**
- 标签本身不决定特权。
- 若为证明已达成协议或涉及明确不当行为，只在例外目的内使用，不能整封公开。

**范文**

**【真实议和】**

The dispute over [争议对象] had arisen and “[让步原话]” was a genuine compromise. Without prejudice protection applies irrespective of the label “[文件标题]”. Do not deploy it to prove liability.

**【普通催款】**

The demand for full payment contains no compromise. The words “[文件标题]” alone do not confer privilege.

**【只为证明和解或费用】**

Confine use to establishing the agreed term [要证明的协议条款]. A separate letter marked without prejudice save as to costs should be withheld from the trial judge until the merits are determined.




> **事实改变时**　If the communication simply asserts the full claim and makes no genuine attempt at compromise, the label alone will not protect it.

**连带考点**：E3 · I6
<!-- END:compiled I1 -->

### I2 正式要约与付款

> **本块回答**：想作出有讼费保障的和解提议，该用付款还是正式要约、程序怎么走。纯金钱必须付入法院；含非金钱条款用 sanctioned offer；程序步骤框架按次序写。

**判断次序**
- 谁提出和解、提出什么？
 - 被告只提出付钱 → 必须把钱付入法院并送达 Form 23，才有 O.22 的保障（抄 I2-1）；只写信不行（抄 I2-2）；整段答案见下方范文「被告纯金钱」
 - 被告提出非金钱的方案，或金钱加其他条件 → 以正式要约（sanctioned offer）列出全部条款，金钱部分付入法院（抄 I2-9、I2-3）；整段答案见下方范文「被告混合方案」
 - 原告提出 → 以正式要约提出；整段答案见下方范文「原告作出提议」
- 要约或付款要写清楚什么？
 - 正式要约须书面列出条款（抄 I2-10），并说明涉及全部还是部分申索（抄 I2-11）
 - 付款通知要写明付入的金额、涉及全部还是部分申索、是否包括已付款项等（抄 I2-12）；写明所涉申索、利息和先前付款的处理（抄 I2-4）
 - 什么时候生效：以送达通知之日为准，不是付入法院之日（抄 I2-5）；需要时送达法援署署长（抄 I2-6）
- 保密：判决前不得向法院披露，上诉时上诉庭裁决前也不得披露（抄 I2-8）；会影响中间申请判断的，也不让审理该申请的法官知道（抄 I2-13）
- 金额很小的付款 → 不因为金额小本身就属不合理（抄 I2-7）
- 对方接受或拒绝以后看 I3、I4、I5

**情形区分**：被告纯金钱；被告混合方案；原告作出提议。下面范文按这些情形分段。

<!-- BEGIN:compiled I2 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 4.2 谁用什么（CO14；答题块原文，深查看该节）

**程序步骤框架**（「怎样提出报价才有讼费保障」题按步编号写）

【被告纯金钱方案】

> (1) Pay the sum of HK$[金额] into court — a mere letter, even marked without prejudice save as to costs, does not attract O.22 protection. (2) Serve a Notice of Sanctioned Payment (Form 23) stating the amount, whether it covers the whole or part of the claim, the treatment of interest and of any earlier payments. (3) The payment takes effect on service of the notice, not the date of payment in. (4) Do not disclose the payment to the court before judgment.

【被告非金钱或混合方案／原告提议】

> Make a sanctioned offer in writing setting out all terms, stating whether it relates to the whole or part of the claim; any monetary element must be paid into court. The same secrecy rule applies until judgment (and, on appeal, until the appeal is decided).

**题面信号**：一方想以正式要约或付款入法院和解：被告拟付款，或提出非金钱方案（如提供服务、交付货物）；或原告愿意打折作出要约。

**给分句**
*答题主线*
- I2-1　D must pay the money into court and serve Form 23 to obtain O.22 protection for a monetary settlement.
- I2-2　A letter alone will not do.
- I2-3　For mixed relief state all terms in a sanctioned offer and pay the monetary element into court.
- I2-4　Specify the claims covered, interest and treatment of earlier payments.
- I2-5　The effective date is service of the notice, not payment into court.
- I2-6　Serve the Director of Legal Aid where required.
*规则与依据*
- I2-7　A nominal sanctioned payment is not in itself unreasonable merely because it is small (CEP v Wuxi).
- I2-8　A sanctioned offer must not be disclosed to the court until after judgment, and must also be kept from the Court of Appeal until it has decided the appeal (O.22 r.25).
- I2-9　A defendant’s non-monetary settlement proposal must be made by sanctioned offer (O.22 r.3(1)).
- I2-10　A sanctioned offer must be in writing and must set out the terms of the offer (O.22 r.5).
- I2-11　A sanctioned offer must state whether it relates to the whole claim or only part of the claim (O.22 r.5).
- I2-12　The notice of sanctioned payment must state the amount paid in, whether it covers the whole or part of the claim, whether it includes money already paid for another reason, and any interest calculation (O.22 r.8; Form 23).
*例外*
- I2-13　Where disclosure would embarrass the court in deciding an interlocutory application, a sanctioned offer should also be kept confidential from the judge hearing that application (Tse Tsz Chong v Law Sze Man).

**常见错误**
- 明确全部或部分、利息、已付款及反申索。
- 由送达而非入款日算。
- 受法援另送署长。
- 若条款复杂，另核合同履行和 Tomlin。

**范文**

**【被告纯金钱】**

D must pay HK$[提议金额] into court and serve Form 23 on [受要约方]. State how HK$[已计入款额] already paid is treated and whether interest is included. Under O.22 r.12 the effective date is [通知实际送达日], not the deposit date.

**【被告混合方案】**

Use a sanctioned offer setting out [非金钱履行内容] and the monetary terms. Pay the monetary component of HK$[提议金额] into court as well.

**【原告作出提议】**

Serve a written sanctioned offer on [受要约方] defining the claims settled, the treatment of interest and [非金钱履行内容]. P does not make a sanctioned payment merely because money is sought.




> **事实改变时**　Treat the counterclaimant as claimant for that claim. An offer settling only the main action leaves the counterclaim to be resolved.

**连带考点**：A1 · A2 · A7 · D9 · E2 · F3 · F8 · F11 · G4 · G8 · I3 · I4 · I5 · I6 · I8 · J2 · J4 · J5 · J7
<!-- END:compiled I2 -->

### I3 接受、撤回及提款

> **本块回答**：要约或付款能不能接受、撤回、提款，要不要法院许可。二十八日内接受无须许可；逾期接受、撤回与提款各有许可规则与费用后果。

**判断次序**
- 要约或付款是哪天送达的？28 日的接受期哪天届满？（抄 I3-2；日期怎么数看 B8）
- 对方是在 28 日内接受的吗？
 - 是 → 不需要法院许可；原告拿到接受之前的讼费（抄 I3-5）；原告的要约被被告接受的，被告按条款和解并付原告至接受日的讼费（抄 I3-19）
 - 命令整段用上方命令段框架「28 日内接受」
 - 否，已经过了 28 日
 - 要约或付款还在吗，没有被撤回？（抄 I3-1；对方申请撤回时看 I3-8）
 - 双方能谈妥讼费由谁付 → 仍然不需要许可（抄 I3-15）
 - 谈不妥 → 要向法院申请许可（抄 I3-3）
 - 法院准不准：主要看情况有没有改变，也看拖延和双方表现（抄 I3-9、I3-10）
 - 准了以后讼费怎么判：通常由接受的一方承担 28 日届满后的讼费（抄 I3-14、I3-17、I3-16、I3-7）；只因付款后取得的专家证据对原告不利，不算不公（抄 I3-6）
 - 被告想改变这个通常结果，要由被告说服法院（抄 I3-11）；例如和解金额远低于 300 万又不必在高院诉讼（抄 I3-12），或原告本可接受诉前要约（抄 I3-13）；高院案件默认按高院标准评定（抄 I3-18）
 - 命令整段用上方命令段框架「逾期接受：通常规则」及「被告主张背离通常规则」
- 要约是在审讯前不足 28 日才作出的吗？
 - 是 → 抄 I3-20、I3-21；整段答案见下方范文「距审讯不足28日」
- 接受以后：已和解的部分暂缓诉讼（抄 I3-R1）；提交 Form 24，再用 Form 25 领取款项（抄 I3-4）

**情形区分**：期内接受；逾期，仍有效；距审讯不足28日。下面范文按这些情形分段。

<!-- BEGIN:compiled I3 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 5.5 逾期接受的讼费（CO14；答题块原文，深查看该节）

**命令段框架**（「接受后讼费怎么判」题整段写；先按判断次序定情形，再选段抄）

【28 日内接受】

> The offer/payment was served on [送达日] and accepted on [接受日], within the 28-day period, so no leave was required. The Plaintiff recovers his costs up to service of the notice of acceptance, to be taxed if not agreed.

【逾期接受：通常规则】

> The 28-day period expired on [届满日]. Acceptance now requires agreement on costs or leave of the court. On late acceptance the usual order, unless unjust, is that the accepting party bears the costs incurred after the expiry of the period (O.22 r.15(3); Or Siu Lung v Fu Hong Home for the Elderly Co Ltd). The test is whether the usual order would be unjust, not whether special circumstances exist. Interest on those costs may reach 10% above judgment rate (O.22 r.23(4)(b)).

【被告主张背离通常规则】

> The Defendant bears the burden of persuading the court to depart from the usual rule (Etratech Asia-Pacific Ltd v Leader Printed Circuit Boards Ltd). Available grounds: the settlement sum is far below HK$3 million and there was no need to litigate in the High Court (Wong Chim Hing v Discovery Bay Transit Services Ltd); or the plaintiff could have accepted a pre-action offer producing the same position (Wong Ka Chi v Cheung Li Glass Engineering Co Ltd). It is not unjust merely because expert evidence obtained after the payment turned out unfavourable, since the plaintiff knew that risk.

【撤回要约或付款】

> On an application for leave to withdraw, the question is whether there has been a change of circumstances making it unfair to allow the offeree to benefit from the offer (Flynn v Scougall); delay, conduct and third-party interests are also relevant.

**题面信号**：对方决定接受，但已过 28 日、临近开审或有撤回申请；法官准许原告逾期接受付款，问应作什么讼费与利息命令。

**给分句**
*答题主线*
- I3-1　The payment remains capable of acceptance unless effectively withdrawn.
- I3-2　It was served on [date], so the ordinary acceptance period ended on [date].
- I3-3　As costs remain disputed after expiry, seek leave and directions for costs.
- I3-4　Once authorised, file and serve Form 24 and obtain payment out by Form 25.
- I3-5　For timely acceptance without leave P normally recovers costs to service of the acceptance notice.
*规则与依据*
- I3-6　It is not unjust to make the usual r.23 order merely because expert evidence obtained after the payment turned out unfavourable to the plaintiff, since the plaintiff knew of that risk when the payment was made.
- I3-7　The court may also award interest on those costs at a rate not exceeding 10% above judgment rate (O.22 r.23(4)(b)).
*条件与测试*
- I3-8　On an application for leave to withdraw, the court considers whether there has been a change of circumstances making it unfair to allow the offeree to benefit from the offer (Flynn v Scougall).
- I3-9　The main criterion for leave to accept out of time is whether there has been a change of circumstances making it unjust for the offeree to benefit from the offer or payment.
- I3-10　In deciding whether to permit acceptance out of time, the court may consider delay, the parties’ conduct, third-party interests and what justice requires.
- I3-11　The burden is on the defendant to persuade the court why the usual costs rule should be departed from (Etratech Asia-Pacific Ltd v Leader Printed Circuit Boards Ltd).
- I3-12　A settlement sum far below HK$3 million may support a different costs order where there was no need to litigate in the High Court (Wong Chim Hing v Discovery Bay Transit Services Ltd).
- I3-13　A pre-action offer which the plaintiff could have accepted and which would have produced the same position may justify departing from the usual costs rule (Wong Ka Chi v Cheung Li Glass Engineering Co Ltd).
*例外*
- I3-14　On late acceptance with leave under O.22 r.15(3), the court’s costs discretion follows r.23: unless it is unjust, the court makes the r.23 order; the test is whether that order would be unjust, not whether there are special circumstances (Or Siu Lung v Fu Hong Home for the Elderly Co Ltd [2018] 1 HKLRD 872).
- I3-15　After the 28-day period, acceptance without leave remains available if the parties can agree on liability for costs (O.22 rr.15, 16).
*后果*
- I3-16　The plaintiff ordinarily recovers its costs up to the last day on which the payment could have been accepted without leave; the defendant’s costs after that day are paid by the plaintiff on the indemnity basis (O.22 r.23(4)(a)).
- I3-17　Where leave is required for late acceptance, the starting point is that the accepting party pays all costs incurred after the acceptance deadline.
- I3-18　Where the proceedings are in the High Court, costs on acceptance are taxed on the High Court scale by default even if the settlement is below HK$3 million (Oriental Daily Publisher Ltd v Ming Pao Holdings Ltd).
- I3-19　Where the defendant accepts the plaintiff’s sanctioned offer, the defendant must settle the claim on those terms and pay the plaintiff’s costs up to the date of acceptance (O.22 r.21).
- I3-20　In theory, an offer made less than 28 days before trial may remain capable of acceptance until the last day before judgment is handed down.
- I3-21　If an offer made less than 28 days before trial is not accepted, the O.22 costs consequences run only from the date when acceptance without leave ceases to be possible, ordinarily the date of judgment.

**后果句**
- I3-R1　The proceedings are stayed to the extent settled.

**常见错误**
- 付款用 Form 24 存档送达接受、Form 25 提款。
- 对应部分 stay。
- 晚接受按 O.22 rr.15–16 请求费用分段。
- 不得把 28 日当失效日。

**范文**

**【期内接受】**

Notice was served on [通知送达日]. Acceptance on [实际接受日] was within the period ending [免许可末日]. File and serve Form 24 and use Form 25 to obtain HK$[付款金额]. The settled proceedings are stayed and P ordinarily recovers costs through [实际接受日].

**【逾期，仍有效】**

Expiry on [免许可末日] did not withdraw the payment. As costs remain disputed, seek leave to accept on [实际接受日]. Ask for P’s costs through [免许可末日] and D’s subsequent costs down to acceptance unless unjust.

**【距审讯不足28日】**

Service on [通知送达日] was less than 28 days before trial on [审讯首日]. Obtain agreement on costs or seek leave rather than assuming a full unconditional acceptance period.




> **事实改变时**　If a withdrawal application is pending, check whether leave is required before acceptance. Do not treat every proposal as open on identical terms.

**连带考点**：C1 · C3 · C4 · C6 · F2 · F8 · G8 · I2 · I4 · I6 · I8 · J3 · M2
<!-- END:compiled I3 -->

### I4 被告付款与判决

> **本块回答**：判决与被告付款比较后，讼费与利息命令怎么写。比较以各自最后接受日为基准；用命令段框架按触发结果直接填空成文。有两份以上要约或付款的，先翻 I8 填计算表，定出触发的提议和起算日。

**判断次序**
- 有两份以上要约或付款，或者要逐份计算利息吗？是 → 先翻 I8 填计算表，找出第一份触发后果的提议及起算日，再回到本块
- 判决结果胜过被告的付款吗？比较时用同一基准：都算到不经许可可接受的最后一天（抄 I4-1）；利息的计算方法见 I8
 - 原告的判决额不高于被告第一次有效付款（抄 I4-2）→ 除非不公，按 O.22 r.23：原告取得截止日前的讼费，被告取得其后按弥偿基准计算的讼费（抄 I4-3）；可不准其后期间的损害赔偿利息，并就被告讼费判最高高于判定利率 10% 的利息（抄 I4-4）；整段答案见下方范文「低于或等于」
 - 比较时不适用「微不足道」规则，差一点也算（抄 I4-7）
 - 后来的付款不会改变第一次付款触发的后果；说明原告拒绝时已掌握的资料（抄 I4-5）
 - 涉及利息的比较 → 整段答案见下方范文「接利息」
 - 原告胜过付款 → 不触发 r.23；整段答案见下方范文「原告胜过」
- 是否不公：法院考虑要约或付款的条款、作出的阶段、双方提供资料的情况等（抄 I4-8）
- 判决时法官不知道有付款 → 未被胜过的被告要尽快去信法院和对方（抄 I4-6）

**情形区分**：低于或等于；接利息；原告胜过。下面范文按这些情形分段。

<!-- BEGIN:compiled I4 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 6.2 原告未胜过被告的要约或付款（CO14；答题块原文，深查看该节）

**命令段框架**（「应作什么讼费命令／怎样更改 nisi」题整段写；先用 I8 计算表定触发日，再选段抄）

【被告付款未被打败：r.23 命令全段】

> The Plaintiff failed to better the Defendant's sanctioned payment of HK$[金额]: the judgment sum calculated at [接受末日], the last date for acceptance without leave, was HK$[名义额]. The de minimis rule does not apply; a small shortfall still engages the consequences (Charm Marine Incorporated v Elborne Mitchell). Unless unjust, the order under O.22 r.23 is: (1) the Plaintiff's costs up to and including [接受末日], to be taxed if not agreed; (2) the Defendant's costs thereafter on the indemnity basis, with interest on those costs at up to 10% above judgment rate (O.22 r.23(4)(b)); and (3) interest on the Plaintiff's damages disallowed for the period after [接受末日]. Later payments do not move the first trigger; what matters is what the Plaintiff knew when it declined ([当时已掌握的资料]).

【法官不知有付款：更改 nisi 的程序】

> The trial judge made the costs order nisi without knowing of the sanctioned payment, which could not be disclosed before judgment. The Defendant should promptly write to the court and to the Plaintiff, enclosing a draft order reflecting the r.23 consequences, and apply to vary the costs order nisi accordingly.

【原告主张不公】

> The court may depart only if the usual consequences are unjust, considering the terms of the payment, the stage when it was made, and the parties' conduct in giving or refusing information needed to evaluate it (O.22 r.23; [论据]). The burden is on the party resisting the usual order.

**题面信号**：被告入款，判额含利息，后来又有更优付款。

**给分句**
- I4-1　Compare like with like at [last date for acceptance without leave].
- I4-2　P recovered HK$[adjusted sum], no more than D’s first effective payment of HK$[sum].
- I4-3　Under O.22 r.23, unless unjust, seek P’s costs to [cut-off] and D’s costs thereafter on the indemnity basis.
- I4-4　Seek disallowance of interest on damages for the relevant later period and interest on D’s costs up to ten percentage points above judgment rate.
- I4-5　Address the information available when P declined and explain why later offers do not move the first trigger.
- I4-6　Because the trial judge will not know of the payment when giving judgment, the defendant whose payment was not beaten should promptly write to the court and to the other side, enclosing a draft order reflecting the r.23 consequences.
- I4-7　The de minimis rule does not apply when comparing the judgment with a sanctioned offer or payment (Charm Marine Incorporated v Elborne Mitchell; Antwerp Diamond Bank NV v Brink’s Inc (No.2)).
- I4-8　In deciding whether the usual O.22 consequences are unjust, the court may consider the terms of the sanctioned offer or payment, the stage of the proceedings when it was made, and the parties’ conduct in giving or refusing information needed to evaluate it.

**常见错误**
- 列前后两段费用、损害利息及费用利息。
- 除非不公，逾期部分 indemnity。
- 利率上限非自动值。
- 未胜前不向实体法官披露。

**范文**

**【低于或等于】**

D’s HK$[正式付款] payment was not beaten. The adjusted judgment at [比较日] was HK$[该日判额连适用利息]. Under O.22 r.23, unless unjust, seek P’s costs through [比较日] and D’s indemnity costs from [比较日次日].

**【接利息】**

Seek disallowance of interest on P’s damages after [比较日] and interest on D’s costs at up to ten percentage points above judgment rate. Justify the rate actually requested.

**【原告胜过】**

P’s adjusted recovery of HK$[该日判额连适用利息] exceeds HK$[正式付款]. This payment does not shift costs. Check each later proposal separately.




> **事实改变时**　Where recovery exactly equals D’s payment, P has not done better. State why that equality engages r.23 before addressing injustice.

**连带考点**：C6 · F8 · G8 · I2 · I3 · I8 · J2 · J3 · J4 · J5 · J7
<!-- END:compiled I4 -->

### I5 原告要约与平局

> **本块回答**：原告的要约被判决胜过或打平时的后果。胜过自己要约才触发提高利息与弥偿讼费；打平或更低则没有这些后果。有两份以上要约或付款的，先翻 I8 填计算表。

**判断次序**
- 有两份以上要约或付款，或者要逐份计算利息吗？是 → 先翻 I8 填计算表，确定触发后果的是哪一份提议、从哪天起算，再回到本块
- 原告作出了正式要约，判决结果比要约好吗？
 - 原告必须胜过自己的要约，才触发 O.22 r.24（抄 I5-1、I5-2）
 - 胜过 → 除非不公，原告取得截止日前的一般讼费、其后的弥偿讼费，加上提高的损害赔偿利息和该讼费的利息（抄 I5-3、I5-6）；整段答案见下方范文「判决优于原告提议」
 - 上限是高于判定利率 10 个百分点，不是自动给到上限（抄 I5-4）；要说明资料、评估时间和对方行为为何支持所求的利率（抄 I5-5）
 - 打平或更低 → 不触发 r.24；整段答案见下方范文「打平或更低」

**情形区分**：判决优于原告提议；打平或更低。下面范文按这些情形分段。

<!-- BEGIN:compiled I5 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 6.3 被告未胜过原告的要约（CO14；答题块原文，深查看该节）

**命令段框架**（原告要约触发 r.24 时整段写）

【判决优于原告要约】

> The Plaintiff's sanctioned offer of HK$[金额] served on [日期] was not bettered by the Defendant: the judgment sum is HK$[判额]. Unless unjust, under O.22 r.24 the Plaintiff is entitled to: (1) his costs on the indemnity basis from [接受末日次日]; (2) interest on those costs at up to 10% above judgment rate; and (3) enhanced interest on the judgment sum. The enhanced rate is a maximum, not an entitlement: justify the rate sought by reference to the information available, the stage of the offer and the parties' conduct ([论据]).

【打平或更低】

> The judgment of HK$[判额] does not exceed the Plaintiff's own offer of HK$[金额]: r.24 is not engaged and the usual costs order follows; treat the offer as neutral and examine the next proposal in sequence.

**题面信号**：原告作出要约，最终判决与要约同额或更高，双方争议加计利息与 indemnity 讼费。

**给分句**
- I5-1　P must improve on its own offer to engage O.22 r.24.
- I5-2　Here [adjusted recovery] exceeds [offer].
- I5-3　Unless unjust, seek ordinary costs up to [cut-off], indemnity costs thereafter, enhanced interest on damages and interest on those indemnity costs for the appropriate period.
- I5-4　The ceiling is ten percentage points above judgment rate, not an automatic award.
- I5-5　Explain why [information, time to assess and conduct] justify the requested rate.
- I5-6　Where the defendant fails to beat the plaintiff’s sanctioned offer, the court may award interest on damages from the relevant cut-off date, and interest on the plaintiff’s indemnity costs, each at up to 10% above judgment rate (O.22 r.24(2), (3)(b)).

**常见错误**
- 说明何以不公或不应给上限。
- 若是被告付款，平局结论相反。
- 距审讯不足 28 日另核触发时点。

**范文**

**【判决优于原告提议】**

P recovered HK$[同口径判额], more than its own offer of HK$[原告要约]. Under O.22 r.24 seek ordinary costs to [比较日], indemnity costs from [下一日] and enhanced interest on damages and those costs, unless unjust. The ceiling is ten percentage points above judgment rate.

**【打平或更低】**

P did not improve on its HK$[原告要约] offer. Equality does not trigger r.24. Apply the ordinary costs rule subject to any effective proposal by D.




> **事实改变时**　If the adjusted recovery merely equals P’s offer, r.24 does not apply. Return to the ordinary costs position and any separate effective payment.

**连带考点**：I2 · I8
<!-- END:compiled I5 -->

### I6 Calderbank 与正式制度

> **本块回答**：用 Calderbank 信件而不是正式机制，讼费上有没有用。能以正式机制实现的提议，信件不产生 O.22 后果；正式机制做不到的条款才可在裁量中考虑。

**判断次序**
- 被告用 Calderbank 信件（保留讼费权利的和解信）而不是正式付款，信件有用吗？
 - 这个提议本来可以用正式付款或要约做到 → 信件没有 O.22 的后果（抄 I6-3）；法院在讼费上不考虑这封信（抄 I6-R1、I6-1）；整段答案见下方范文「普通付款可实现」
 - 提议含有正式机制做不到的条款（例如涉及第三方）→ 请法院在一般讼费裁量中考虑这封信，并说明对方拒绝为何不合理（抄 I6-R2）；整段答案见下方范文「不能由正式机制完整实现」
- 被告不想在对方接受时付原告的讼费 → O.22 的讼费后果是固定的，不能以要约条款更改（抄 I6-4）；只能另发 Calderbank 信件提出各自承担讼费（抄 I6-2）

**情形区分**：普通付款可实现；不能由正式机制完整实现。下面范文按这些情形分段。

<!-- BEGIN:compiled I6 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 7. Calderbank 与排除规则（CO14；答题块原文，深查看该节）

**答题框架**

【Calderbank 信不获考虑】

> The letter of [日期] marked "without prejudice save as to costs" is not taken into account on costs: the same protection was available under the sanctioned payment or sanctioned offer procedure, and a party who chooses not to use it cannot rely on the letter instead (O.62 r.5(1)(d)).

【正式机制做不到时】

> The offer in the letter of [日期] could not have been made by sanctioned payment or sanctioned offer because [涉及第三方／非金钱条款正式机制不能涵盖]. The court may therefore take it into account in its general discretion on costs; the question is whether the rejection was unreasonable in the light of [判决结果与信内条款的比较].

【以服务或货物抵销的提议】

> A proposal to settle by [服务／货物／其他非金钱对价] cannot be a sanctioned payment; it must be made as a sanctioned offer in writing setting out all terms, any monetary element being paid into court. If the proposal includes terms the formal mechanism cannot accommodate, a Calderbank letter is the fallback, with the weaker costs protection noted above.

**题面信号**：被告函件高于判决，但未正式付款，或提出无法标准化的多方方案。

**给分句**
- I6-1　Here D could have paid [sum] into court.
- I6-2　A defendant who does not wish to pay the plaintiff’s costs on acceptance should send a Calderbank letter offering that each party bear its own costs, or alternatively pay a token sum into court; a full answer covers both options.
- I6-3　A settlement offer not made in accordance with O.22, such as this letter, does not have the consequences specified in that Order unless the court so orders (O.22 r.2(4)).
- I6-4　The costs consequences of O.22 are fixed by the rules and cannot be varied by the terms of an offer, so a “drop hands” offer (each party to bear its own costs) can only be made by a Calderbank letter (Choi Tak Man).

**后果句**
- I6-R1　Under O.62 r.5(1)(d) the court excludes a Calderbank proposal where the maker could have obtained equivalent protection by a sanctioned offer or payment (Wealthy Plus).
- I6-R2　If [inseparable third-party term] genuinely fell outside O.22, invite the court to consider the letter in exercising its ordinary costs discretion, identifying why refusal was unreasonable.

**常见错误**
- 切勿把任何非金钱建议都当成例外。
- 判断为何不能以 mixed offer 达到相同结果。

**范文**

**【普通付款可实现】**

The letter of [信件日期] offered HK$[函件金额]. D could have obtained equivalent protection by a sanctioned payment. Under O.62 r.5(1)(d) and Wealthy Plus the letter should be excluded despite the less favourable judgment.

**【不能由正式机制完整实现】**

The inseparable requirement for [必须由非当事人履行的事项] could not be secured by the usual sanctioned procedure. Invite the court to consider refusal on [对方拒绝日] under its ordinary costs discretion, without claiming automatic O.22 penalties.




> **事实改变时**　A short acceptance period selected by the sender does not by itself establish that a sanctioned payment was unavailable.

**连带考点**：I1 · I2 · I3 · I7
<!-- END:compiled I6 -->

### I7 撤诉与重诉

> **本块回答**：原告能否撤诉、撤诉后能否再诉。抗辩书送达后十四日内可自由撤诉；逾期须同意或许可，重诉可能受滥用程序挑战。

**判断次序**
- 还在抗辩书送达后 14 日内吗？
 - 是 → 原告可不经许可送达撤诉通知（抄 I7-8、I7-1）；整段答案见下方范文「期限内」
 - 否 → 审讯前取得所有当事人签署的同意，或依 r.3 申请许可并附条件（抄 I7-2）；整段答案见下方范文「期限后」
- 写明撤回的是哪一项申索，以及仍然存在的反申索（抄 I7-3）
- 撤诉的讼费：一般由撤诉方付对方的讼费（抄 I7-6）；特殊情况下法院可偏离，但不会只为讼费举行审讯（抄 I7-5）
- 撤诉后还能就同一事项再起诉吗？
 - 法院批准撤诉时没有附加条件 → 撤诉不构成对后来诉讼的抗辩（抄 I7-7）
 - 但未付清先前诉讼的讼费前，新诉讼可被暂缓（抄 I7-R1）；再起诉前预算对方的讼费并检查时效（抄 I7-4）

**情形区分**：期限内；期限后。下面范文按这些情形分段。

<!-- BEGIN:compiled I7 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 3. O.21（CO14；答题块原文，深查看该节）

**题面信号**：原告想撤掉一名被告或部分请求，双方尚未签协议。

**给分句**
- I7-1　Serve a notice of discontinuance under O.21 r.2 if still within 14 days after service of the Defence.
- I7-2　Otherwise obtain signed consent of all parties before trial or apply under r.3 for leave on terms.
- I7-3　Identify the precise claim withdrawn and any surviving counterclaim.
- I7-4　Budget for the other side’s costs and check limitation before any fresh action.
- I7-5　The court may depart from the usual costs rule in exceptional circumstances and may receive evidence on costs, but there should not be a trial solely to determine costs (Townmens Investment Co Ltd v Wider River Ltd).
- I7-6　The general rule is that costs follow discontinuance, so the party who discontinues pays the other party’s costs (Ta Tung China & Arts Ltd v Fontana Restaurant Ltd).
- I7-7　Unless the court imposes terms when granting leave, discontinuance or withdrawal is not a defence to a later action for the same or substantially the same cause of action (O.21 r.4).
- I7-8　The plaintiff may discontinue the action without leave within 14 days after service of the Defence, and the defendant may discontinue a counterclaim without leave within 14 days after service of the Defence to Counterclaim (O.21 r.2(1)–(2)).

**后果句**
- I7-R1　Proceedings on the same matter may be stayed pending payment of the earlier costs.

**期限句**
- I7-T1　Subject to paragraph (2A) the plaintiff in an action begun by writ may, without the leave of the Court , discontinue the action, or withdraw any particular claim made by him therein, as against any or all of the defendants at any time not later than 14 days after service of the defence on him or, if there are two or more defendants, of the defence last served, by serving a notice to that effect on 　Master 期限表「O.21 撤诉」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 核尚存反申索、终止方费用、旧费未付的 stay 和时效。
- 撤诉不等同对方放弃反诉。

**范文**

**【期限内】**

Serve a notice discontinuing [要撤的申索] under O.21 r.2 by [加14日], calculated from service on [Defence 送达日]. Allow for D’s costs and address the separate counterclaim for [仍未解决的反申索].

**【期限后】**

Obtain all parties’ signed consent before trial or apply under r.3 for leave on terms. Check limitation before fresh proceedings and the risk of a stay for unpaid earlier costs.




> **事实改变时**　If D maintains the counterclaim, seek an agreement or directions about that claim before telling the client the litigation is over.

**连带考点**：B8 · I6 · Master「算日方法」
<!-- END:compiled I7 -->

### I8 连续报价计算

> **本块回答**：多份正式要约或付款并存时，哪一份触发 O.22 的讼费与利息制裁、从哪一天起算。用下方计算表逐行填数即可得出答案；序列中通常只有第一份本应被接受的提议产生制裁，后续追加付款不改变起点。

**判断次序**
- 有多次付款、要约或和解信吗？逐一比较
 - 每个仍然有效的提议，都与按其各自最后接受日计算的判决额比较（抄 I8-1）
 - 算法：把未付本金和到该日的利息加起来，先前已付的款项只扣一次（抄 I8-2）；除非明确排除，要约和付款都包括利息（抄 I8-R1）
 - 第一个提议没有被触发（抄 I8-R2）→ 看下一个提议是否触发 r.23 或 r.24（抄 I8-3）；整段答案见下方范文「被告追加付款」或「首次未胜过即止」
 - 有非正式的数字（例如后来的 Calderbank 信件）→ 不能取代可用的正式程序（抄 I8-R3）；整段答案见下方范文「另有非正式数字」
- 定出触发的提议以后：被告的付款或要约未被胜过的，命令看 I4；原告的要约被胜过的，命令看 I5

**情形区分**：被告追加付款；首次未胜过即止；另有非正式数字。下面范文按这些情形分段。

<!-- BEGIN:compiled I8 (来源：[CO14] Settlement, Sanctioned Offers and Discontinuance.md 答题块，勿在此处修改) -->
**制度卡**：I 卡 · 6.1 怎样比较（CO14；答题块原文，深查看该节）

**计算表**（金额与讼费题先在草稿画表填数，填完才写命令段；不要边想边写）

| # | 提议及身份 | 送达／付款日 | 免许可接受末日 | 该日判决名义额 | 提议额 | 是否触发 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [sanctioned payment HK$金额] | [日期] | [付款日后 28 日] | [本金＋至该日利息] | [金额] | [触发 r.23／未胜过判决不触发] |
| 2 | [plaintiff's sanctioned offer HK$金额] | [日期] | [要约送达后 28 日] | [同上，按此末日另算] | [金额] | [被告未胜过→触发 r.24] |
| 3 | [WPSATC 信 HK$金额] | [日期] | [信中所定期限] | [仅对照用] | [金额] | [不能取代正式程序] |

填表规则：

1. 正式付款或要约的免许可接受期为 28 日，逾期未接受再接受须法院许可；期限按 Master「算日方法」逐步算（期限表「O.22 接受期限」行）。
2. 「该日判决名义额」按**该份提议自己的**免许可接受末日计算：未付本金加至该日为止的利息；先前已付入法院的款项只扣减一次；正式要约和付款除非明确写明不包括，均视为包含利息（O.22 r.26）。
3. 利息写明月额的：整月部分按月数乘月额；不足一个月的部分按日折算（以该月实际天数为分母），不能把整个月额直接加乘。
4. 后来的付款通知只是在既有付款上追加的：比较对象是**法院内累计实缴总额**，不是追加额本身；谈判中提过但未成交的数字不加入任何一行。
5. 比较方向按提议人身份：被告的付款或要约**不低于**判决额（打平也算）→ 原告没有取得更有利的判决，本应接受，触发 r.23；判决额**高过**原告的要约 → 被告被判承担更多，本应接受，触发 r.24（打平不触发）。反向则该份不触发，再算下一份；序列中只有**第一份本应被接受的提议**产生 O.22 费用制裁，其后的提议不再改变已定的费用与利息起点（*Rai Rana* 连续报价原则；*2025-08 Q4(c)* 评分表明确此点）。
6. WPSATC／Calderbank 信只作对照：可以用正式程序达到同样保护而不用的，费用上不获考虑（O.62 r.5(1)(d)）。

**通例算例**（框架用法示范，数字为自拟）

判决：本金 HK$900,000，利息自 1 月 1 日起每月 HK$6,000，9 月 15 日判。

- 被告 3 月 10 日付款入法院 HK$950,000 → 接受末日 4 月 7 日。至 4 月 7 日名义额：本金 900,000＋利息 3 个月×6,000＋4 月首 6 日折算（6,000×6/30≈1,200）＝919,200。950,000 胜过 919,200 → 触发 r.23：原告获得至 4 月 7 日的讼费，被告获得其后的讼费。
- 若不是被告付款而是原告 3 月 10 日要约 HK$950,000：同一末日名义额 919,200 高过要约 950,000？否，919,200 少于 950,000，即被告胜过了原告的要约 → 不触发 r.24，原告不能获得弥偿基准费用；继续看下一份提议。

**命令段框架**（填完表后，按触发结果选用）

【被告付款触发 r.23】

> The Defendant's sanctioned payment of HK$[金额] was not less than the judgment sum of HK$[名义额] calculated at [接受末日], the last date for acceptance without leave, so the Plaintiff failed to obtain a judgment more favourable than the payment. Under O.22 r.23, the Plaintiff is entitled to his costs up to [接受末日], and the Defendant is entitled to his costs thereafter, with interest on such costs.

【原告要约触发 r.24】

> The Defendant failed to better the Plaintiff's sanctioned offer of HK$[金额], as the judgment sum at [接受末日] was HK$[名义额]. Under O.22 r.24, the Plaintiff is entitled to costs on an indemnity basis from [接受末日], with interest on such costs at an enhanced rate of up to 10% above judgment rate, and enhanced interest on the judgment sum.

【 Calderbank 信不获考虑】

> The letter of [日期] marked "without prejudice save as to costs" is not taken into account: the Defendant could have used the sanctioned payment procedure to obtain the same protection (O.62 r.5(1)(d)).

**题面信号**：付款、反要约及 WPSATC 函件先后出现，题面只给终局本息。

**给分句**
- I8-1　I compare each subsisting proposal with the judgment calculated at its own last acceptance date.
- I8-2　Add the unpaid principal and interest to that date and credit earlier payments only once.
- I8-3　The next triggers r.[23 or 24] because [figures].

**后果句**
- I8-R1　Unless expressly excluded, interest is included under O.22 r.26.
- I8-R2　The first proposal fails to trigger because [figures].
- I8-R3　A later Calderbank letter cannot replace the available sanctioned procedure.

**常见错误**
- 先剔除不能作同口径比较的数字。
- 判额减利息后才是比较基础之一，不能从已含息金额再加同一期间利息。
- 明确哪份首次触发及其后为何不再改起点。

**范文**

**【被告追加付款】**

The later notice adds HK$[后加款] to HK$[初次入款], making HK$[合计仍有效额] in court. Under O.22 r.26 compare on an interest-inclusive basis unless expressly excluded. HK$[原判本金] plus HK$[比较日前应计息] gives HK$[比较额] at the comparison date.

**【首次未胜过即止】**

Under Novo Steel compare each proposal at its own acceptance cut-off. The first unbettered payment bites at [首次触发日]. Later improvements do not restart that clock (Rai Rana).

**【另有非正式数字】**

A negotiation figure was never paid into court. Exclude it from the cumulative payment and consider the separate Calderbank rule.





**连带考点**：A1 · F10 · G8 · I2 · I3 · I4 · I5 · J4 · M6
<!-- END:compiled I8 -->

## J　讼费与评税

依据卡：CO17

### J·0 主题规则总览（取自 J 卡，即 CO17）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **取代旧总额评估**（O.62 r.9A）：中间申请决定后，命败方付一个金额代替评税；r.9C 除外（有实质理由不能简易处理、受援人或无行为能力人等）。须于命令后 14 日内支付（r.9B）。法院现在更愿意在中间申请结束时作讼费命令，以阻吓无理的中间申请。
- **讼费陈述书**（PD 14.3 Appendix A）：列工时、费率、大律师费及必要开支，由当事人或律师签署，律师证明不超过客户对本所的实际责任；通常随纲要陈词（skeleton argument）交存及送达。法院用粗略方式核相称性，不作小型评税；冗长或无理迟交会影响讼费命令，但不会自动失权。
- **败方可要求评税，但有风险**：评税属不必要或评得金额不成比例地低，可受讼费惩罚——该简易评估却走评税的长路。
- **只涉讼费程序**（PD 14.3）：当事人有责任讨论被反对的项目以求和解，可用同意令或同意传票；不出席或失责，评税官可命当事人或执业者个人承担讼费——要出席争辩。
- **往届讲评：简易评估只覆盖该次中间申请。** 往届 2024-07 讲评：撤销缺席判决后，summary assessment 只覆盖该次中间聆讯；字幕把付款说成 payment within 14 days。准备抗辩书的讼费要等整案结束才评税，不能和这次申请的讼费一起立刻追讨。字幕里的 some reassessment 按上下文指 summary assessment，不另立程序。
- **往届讲评：不当庭申请就要等到整案结束。** 往届 2023-01 讲评把这一点列为失分：中间申请处置后若不立刻申请 summary assessment，就要等到整案结束并且胜诉，才能取回该次讼费；讲评称简易评估的金额 payable within 14 days。

### J1 谁是真正胜方

> **本块回答**：讼费归谁时先问谁真正胜诉、胜方会不会被削减。看实质目的而非逐点计数；在独立争点上失败且占用时间的可被削减。

**判断次序**
- 谁是真正的胜方？看谁达到了诉讼的实际目的；胜方要求讼费跟随结果，未能协议的评定（抄 J1-1）；整段答案见下方范文「通常规则」
- 胜方要不要被削减讼费？
 - 胜方在某个独立争点上失败，并因其行为占用了聆讯时间（抄 J1-R1）→ 把这部分可识别的讼费剔除或分摊，不要逐一数谁赢了几个论点（抄 J1-R2）；整段答案见下方范文「反向削减」
 - 一方不合理地拒绝调解 → 可受讼费后果（抄 J1-4）；但已按协议或指示的最低程度参与，或有合理解释的，不作不利命令（抄 J1-3）
 - 有正式要约或付款的截止日 → 先处理调解和 O.22 的截止日，再提出最终的讼费命令（抄 J1-R3）；有两份以上要约或付款时，先用 I8 找出触发的提议，再看 I4（被告的付款或要约）或 I5（原告的要约）
- 某些步骤的讼费由特定一方承担
 - 收到承认事实通知后 7 日内不承认，或通知不承认文件 → 付证明该事实或文件的讼费（抄 J1-2）
 - 无须许可的修订 → 修订方承担（抄 J1-5）；申请延长期限 → 申请人承担（抄 J1-6）
 - 被告不经许可撤回反申索 → 对方取得至收到通知时的讼费（抄 J1-7）

**情形区分**：通常规则；反向削减。下面范文按这些情形分段。

<!-- BEGIN:compiled J1 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 1.3 Real winner 与争点进路（CO17；答题块原文，深查看该节）

**题面信号**：双方各赢若干争点，胜方拒绝调解或浪费大笔费用。

**给分句**
- J1-1　[Party] achieved the practical object of the action, so seek costs following the event under O.62 r.3, to be taxed if not agreed (Tin Lik).
- J1-2　A party who fails to admit facts within 7 days after a notice to admit facts, or who gives notice of non-admission of a document, must pay the costs of proving those facts or that document unless the court otherwise orders (O.62 r.3(5)–(6)).
- J1-3　The court will not make an adverse costs order for failure to mediate where the party engaged to the minimum level agreed or directed, or has a reasonable explanation, such as active without prejudice negotiations (PD 31 paras 4–5).
- J1-4　The parties should normally attempt alternative dispute resolution, and failure to do so may lead to costs consequences (PD 31; O.1A r.1).
- J1-5　The costs of and occasioned by an amendment made without leave in a writ or pleading are borne by the party making the amendment unless the court otherwise orders (O.62 r.3(3)).
- J1-6　The costs of and occasioned by an application to extend time for serving or filing a document or doing any other act are borne by the applicant unless the court otherwise orders (O.62 r.3(4)).
- J1-7　Where a defendant discontinues a counterclaim or withdraws a claim by written notice without leave, the other party is entitled to the costs incurred up to receipt of the notice unless the court otherwise directs (O.62 r.3(7)).

**后果句**
- J1-R1　The failed [issue] was distinct and occupied [hearing time] because of [conduct].
- J1-R2　Exclude or apportion those identifiable costs rather than counting successful arguments.
- J1-R3　Address unreasonable refusal of mediation and any operative O.22 cut-off before proposing the final order.

**常见错误**
- 必须取得明示费用令。
- 先核 O.22 对前后期的覆盖，不能仅以胜诉或胜诉比例下结论。

**范文**

**【通常规则】**

[实质胜方] obtained [实际取得的主要救济] and is the real winner. Seek costs of the action under O.62 r.3, to be taxed if not agreed. The entitlement must appear in the order.

**【反向削减】**

Although [实质胜方] won overall, the separate issue of [独立败诉争点] occupied [该争点耗时] and generated identifiable expense. Seek exclusion of those costs rather than treating every unsuccessful argument as a separate defeat.




> **事实改变时**　Identify the costs actually generated by the failed issue. An adverse finding which added no substantial work may not justify a separate order.

**连带考点**：G2
<!-- END:compiled J1 -->

### J2 中间费用词义

> **本块回答**：中间命令里各种讼费措辞各是什么意思。in any event 立即可取，costs in the cause 跟随最终结果；用术语对照表逐词查。

**判断次序**
- 中间申请的讼费命令写的是什么？
 - in any event 或 forthwith → 不论最终结果都可取得讼费，而且不必等到审讯后才支付（抄 J2-1）；赢了中间申请想立即拿到讼费的，要求 in any event、payable forthwith（抄 J2-R1）；整段答案见下方范文「in any event 或 forthwith」
 - costs in the cause → 跟随最终的讼费命令（抄 J2-2）；整段答案见下方范文「costs in the cause」
 - plaintiff’s costs in the cause → 原告取得最终讼费命令时，才可取回该申请的讼费（抄 J2-R2）
 - reserved（保留）→ 请之后的法官明确处理（抄 J2-3）；整段答案见下方范文「原告专属或保留」
- 中间申请的讼费怎样判？讼费跟随结果只是选项之一，法院可考虑不合理的行为（抄 J2-5、J2-6）；请求法院宽容的一方一般付讼费，但对方反对不合理的可另作命令（抄 J2-7）
- 上诉时：把原审聆讯的讼费一并处理（抄 J2-4）

**情形区分**：costs in the cause；in any event 或 forthwith；原告专属或保留。下面范文按这些情形分段。

<!-- BEGIN:compiled J2 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 2. 讼费命令怎么写（CO17；答题块原文，深查看该节）

**术语对照表**（「解释这个讼费命令的意思/效果」题直接照行写）

| 命令用语 | 含义与效果 |
| --- | --- |
| costs in any event／payable forthwith | 不论诉讼最终结果如何，该方都可取得此项讼费，且不必等审讯结束即可要求支付；赢中间申请想立即取款的，应请求这个用语 |
| costs in the cause | 该项讼费跟随诉讼最终的讼费命令——最后谁得讼费，谁就得这笔 |
| plaintiff's costs in the cause | 只有原告最终取得讼费命令时，才连同取回此项讼费；被告最终胜诉则原告取不到 |
| defendant's costs in the cause | 同上，方向相反 |
| costs reserved | 留待以后的法官处理；受影响一方应请之后的法官明确作出命令 |
| no order as to costs | 各方自负该项讼费 |

一般原则：讼费跟随结果是默认但并非必然，法院可考虑双方行为；请求法院宽待的一方（如申请延期）通常付该项讼费。

**题面信号**：客户问今天赢了是否立刻拿钱，后续正审结果相反。

**给分句**
- J2-1　Entitlement then survives the eventual result and payment is not postponed to trial.
- J2-2　Costs in the cause instead follow the final costs award.
- J2-3　If costs are reserved, ask the later judge to deal with them expressly.
- J2-4　On appeal include the hearing below under O.62 r.4(2).
- J2-5　For interlocutory proceedings, the court may order costs to follow the event or make such other order as it sees fit (O.62 r.3(2A)).
- J2-6　For interlocutory proceedings, costs following the event is an available option rather than the prescribed usual order, and the court may consider unreasonable conduct or misconduct (O.62 rr.3(2A), 5).
- J2-7　A party seeking the court’s indulgence is generally liable for the costs, but the court may vary or divide the costs order where opposition to the application was unreasonable.

**后果句**
- J2-R1　Seek the costs of this application in any event, payable forthwith.
- J2-R2　Plaintiff’s costs in the cause allow P to recover the application costs only if P obtains the relevant final costs order.

**常见错误**
- in any event 决定归属不受终局影响。
- forthwith 管支付时间。
- no order 通常各负。
- 上诉另请求覆盖下级聆讯。

**范文**

**【costs in the cause】**

The order “[命令原文]” leaves the costs of [本次申请名称] to follow the ultimate costs award. They therefore go to [最终获费者].

**【in any event 或 forthwith】**

[中途胜方] keeps the costs of [本次申请名称] regardless of the final result. “Forthwith” addresses payment now. “In any event” determines entitlement regardless of who wins later.

**【原告专属或保留】**

P’s costs in the cause give P these costs only if P ultimately obtains the relevant award. Costs reserved leave the question for a later decision. Ask the judge to dispose of them expressly.




> **事实改变时**　Distinguish entitlement from amount. A party winning an interim issue may still need assessment before it can recover a quantified sum.

**连带考点**：E2 · F3 · F4 · G8 · H1 · H2 · H3 · H5 · I2 · I4 · J7 · L4 · M4
<!-- END:compiled J2 -->

### J3 讼费基础及即时评定

> **本块回答**：讼费按什么基准评、能否当场拿到评定。一般 party and party；中间申请结束时通常即席评定；用答题框架组织请求或反对。

**判断次序**
- 讼费按什么基准评定？
 - 一般是 party and party 基准 → 质疑不必要或不当的工作（抄 J3-3）
 - 法院可改判 common fund 或 indemnity 基准（抄 J3-6）
 - 对方要求 indemnity 讼费 → 要指出案件有特别或不寻常之处，不限于不良动机或欺骗（抄 J3-8、J3-4）；例如完全没有理据、不应提出的上诉（抄 J3-7）；即使按 indemnity 基准，不合理或过高的开支仍可反对（抄 J3-5）；整段答案见下方范文「已有 indemnity 令」
- 中间申请结束时要即时评定讼费吗？
 - 要 → 依 PD 14.3 在聆讯结束时申请即时评定（抄 J3-1）；送达列明出席、时间、收费率和开支的讼费清单（抄 J3-2）；整段答案见下方范文「要求即席评定」
 - 不合理地不遵从即时评定的指示，会影响讼费（抄 J3-11）
 - 争议无法即时公正解决 → 要求正式评定（抄 J3-R1）；整段答案见下方范文「反对高额费用」
- 大律师证明书：主要看案件的复杂程度是否需要聘请大律师（抄 J3-9）；在内庭法官席前只聘一名大律师的，不需要证明书（抄 J3-10）

**情形区分**：要求即席评定；反对高额费用；已有 indemnity 令。下面范文按这些情形分段。

<!-- BEGIN:compiled J3 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 3. 评税基础（CO17；答题块原文，深查看该节）

**答题框架**（「中间申请讼费怎样处理」题整段写）

【要求或反对即席评定】

> At the end of the interlocutory hearing the parties should apply for summary assessment under PD 14.3, having served a statement of costs setting out attendance, time spent, hourly rates and disbursements. The receiving party must justify any indemnity basis by pointing to something exceptional or unusual in the conduct or nature of the case — want of bona fides is not required, e.g. an appeal devoid of merit. Even on the indemnity basis, costs unreasonably incurred or unreasonable in amount may be disallowed. If the figures cannot be justly resolved summarily, the court should order taxation instead. Unreasonable non-compliance with the summary assessment directions will itself be reflected in costs.

**题面信号**：对方要求 indemnity，客户以为能全数讨回律师费。

**给分句**
- J3-1　Seek summary assessment at the end of the interlocutory hearing under PD 14.3.
- J3-2　Serve an itemised schedule with the required papers and identify attendance, time, rates and disbursements.
- J3-3　On the ordinary party-and-party basis challenge unnecessary or improper work.
- J3-4　For indemnity costs identify the rule or exceptional conduct relied on.
- J3-5　Even on that basis unreasonable expenditure or excessive amounts remain open to objection.
- J3-6　The court may order costs to be taxed on the common fund basis or the indemnity basis instead of the party-and-party basis (O.62 r.28(3)).
- J3-7　The court may order indemnity costs where an appeal is entirely devoid of merit and should not have been brought (Huge Dragon Corp Ltd v Lung Mun Oasis (IO)).
- J3-8　For indemnity costs, the receiving party must show some special or unusual feature connected with the case, and the discretion is not confined to improper motive or deception (Commissioner of Inland Revenue v Poon Cho Ming).
- J3-9　The principal consideration for a certificate for counsel is whether the complexity of the case justified instructing counsel or more than one counsel.
- J3-10　Where only one counsel is retained for a hearing before a Judge in chambers, a certificate for counsel is not required (O.62 r.32(1), First Schedule Part II).
- J3-11　Unreasonable failure to comply with the summary assessment directions is taken into account in the costs of the application and any further hearing caused by the failure (PD 14.3 para.15).

**后果句**
- J3-R1　Request taxation if the dispute cannot fairly be resolved now.

**期限句**
- J3-T1　within 14 days of the date of the direction or order; or 　Master 期限表「Summary assessment」行（期限表；算日按 Master「算日方法」八步）
- J3-T2　The party shall serve a copy of the notice of commencement of taxation and of the bill of costs on every other party entitled to be heard on taxation within 7 days after the notice and the bill of costs were filed in the Court . 　Master 期限表「Taxation」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 按 PD 14.3 带逐项费用表，反对重复人手、时间和费率。
- 分清 summary assessment 与保留 taxation。

**范文**

**【要求即席评定】**

Seek summary assessment of HK$[所求金额] under PD 14.3. Supply the itemised schedule, attendance, rates and disbursements in time for the hearing.

**【反对高额费用】**

The claim for [原收费时数] hours on [重复工作项目] duplicates work. Allow [合理时数] hours on the party-and-party basis. If the dispute cannot fairly be resolved today, direct taxation.

**【已有 indemnity 令】**

Even on the indemnity basis unreasonable expenditure or an excessive amount remains open to objection. The order does not require reimbursement of every invoice.




> **事实改变时**　If the schedule cannot be assessed fairly at the hearing, ask for taxation and preserve the basis of assessment in the order.

**连带考点**：B8 · I3 · I4 · J4 · J7 · M1 · M7 · Master「算日方法」
<!-- END:compiled J3 -->

### J4 正式评税与复核

> **本块回答**：进入正式评税程序后双方各要做什么。付款方二十八日内交逐项反对清单；收款方按程序推进；结果不服的走复核。

**判断次序**
- 代表哪一方？
 - 代表付款方 → 收到开始评定通知书后 28 日内存档并送达逐项的反对清单（抄 J4-1）；每项写明重复、适当的处理人员、合理时间和建议的金额（抄 J4-2）；整段答案见下方范文「支付方」
 - 逾期不交反对清单 → 收款方可申请按账单评定（抄 J4-9）
 - 代表收款方 → 之后 28 日内谈判（抄 J4-3）；仍未解决，收款方存档并送达排期申请（抄 J4-11），取得评定日期（抄 J4-4）；整段答案见下方范文「收取方」
 - 账单金额决定由谁暂定评定：HK$200,000 以下由总文书主任，以上由评定聆案官（抄 J4-7）
- 对评定结果有争议吗？
 - 暂定评定 → 有理由的，14 日内提出异议（抄 J4-5）
 - 评定后 → 在最终证明书发出前，于规定期间内向评定聆案官申请复核并要求理由（抄 J4-6）；整段答案见下方范文「评税结果争议」
- 违规后果：不遵从 PD 14.3 的指示，评定聆案官可判当事人或律师个人付讼费（抄 J4-8）；不合理地要求评定或评定费用不合比例的，可受讼费惩罚（抄 J4-10）

**情形区分**：收取方；支付方；评税结果争议。下面范文按这些情形分段。

<!-- BEGIN:compiled J4 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 4.2 正式评税的时钟（CO17；答题块原文，深查看该节）

**题面信号**：已判 taxed if not agreed，收到 NOCT 及高额账单。

**给分句**
- J4-1　File and serve itemised objections within 28 days of service of the notice of commencement of taxation.
- J4-2　For item [x] identify duplication, the appropriate fee earner, a reasonable duration and the proposed allowance.
- J4-3　Negotiate during the next 28 days.
- J4-4　If unresolved, obtain a taxation appointment.
- J4-5　Challenge a provisional assessment within 14 days if justified.
- J4-6　After taxation preserve objections before the final certificate by seeking review by the taxing master within the prescribed period and requesting reasons.
- J4-7　A bill not exceeding HK$200,000 may be set down for provisional taxation without a hearing by a Chief Judicial Clerk; a bill exceeding HK$200,000 may be set down for provisional taxation by a taxing master (PD 14.3 para.26(2)–(3)).
- J4-8　For failure to observe the directions in PD 14.3, the taxing master may make the party or the practitioner responsible personally liable for costs (PD 14.3 para.5).
- J4-9　If the paying party fails to file and serve a list of objections within the applicable period, the receiving party may apply for the bill to be taxed as drawn (PD 14.3 para.21(1)).
- J4-10　A plaintiff who unreasonably seeks taxation or incurs disproportionate taxation costs may be penalized in costs (PD 14.3 para.39(4)).
- J4-11　If the whole bill is not settled within 28 days after service of the objections, the receiving party must file and serve an Application to Set Down a Bill for Taxation (PD 14.3 para.21(2)).

**期限句**
- J4-T1　The party shall serve a copy of the notice of commencement of taxation and of the bill of costs on every other party entitled to be heard on taxation within 7 days after the notice and the bill of costs were filed in the Court . 　Master 期限表「Taxation」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 书面暂评通常 14 日内申请聆讯。
- 正式评税后按 r.33 在终证前通常 14 日内向原 Master 复核。
- 向法官复核一般于 final certificate 签署后 14 日内发传票。

**需索资料**（「评税中减少支出／还需什么资料」题逐项写，每项给两种结果）

- [开始评定通知书与账单的送达日]：28 日逐项反对期限由此起算（抄 J4-1）；逾期不交反对清单 → 收款方可申请按账单评定（抄 J4-9）。
- [逐项异议的具体内容]：逐项写明重复工作、适当人员级别、合理时长与建议金额（抄 J4-2）；空泛反对无效。
- [账单总额]：不超过 HK$200,000 → 可书面 provisional taxation（抄 J4-7）；超过 → 正式聆讯。
- [谈判进展]：反对清单送达后 28 日内能和解 → 省评税程序（抄 J4-3、J4-11）；不能 → 取评定排期（抄 J4-4）。
- [是否 provisional assessment]：是且不服 → 14 日内质疑（抄 J4-5）。

**范文**

**【收取方】**

File the notice and bill. Having filed on [NOCT 存档日], serve by [存档后7日]. After objections allow the further 28-day negotiation period and seek an appointment if the dispute remains.

**【支付方】**

Service on [实际送达日] requires filing and service of itemised objections by [送后28日]. Challenge duplication in [待反对项目], identify the proper fee earner and propose HK$[建议准许额].

**【评税结果争议】**

For a provisional assessment request a hearing within 14 days. After taxation seek review by the taxing master under r.33 within the prescribed period and before the final certificate. Preserve itemised objections and request reasons.




> **事实改变时**　Separate the deadline for disputing individual items from the window for challenging a provisional assessment. Record the triggering document for each.

**连带考点**：B8 · I2 · I4 · J3 · J5 · M7 · Master「算日方法」
<!-- END:compiled J4 -->

### J5 评税要约与净额

> **本块回答**：评税中能否用付款要约控制讼费风险。依 O.62A 以 Form 93 要约；接受期限与提款程序按是否涉及法援分别处理。

**判断次序**
- 想限制评定的讼费吗？依 O.62A 以 Form 93 就有争议的项目作出讼费付款要约（抄 J5-R1、J5-6）
- 先查对方有没有法援，以及相关日期（抄 J5-1）；整段答案见下方范文「支付方非受助」或「受法援」
- 接受：一般须在 14 日内、在相关日期前存档并送达（抄 J5-2）；以 Form 93A 和 93B 接受和领取款项（抄 J5-3）
- 评定后：把评定的金额与 r.19 的付款或 r.20 收款方的要约比较（抄 J5-4）；只抵销实际判给的金额，已收到的款项不要重复计算（抄 J5-5）；整段答案见下方范文「收取方」

**情形区分**：支付方非受助；收取方；受法援。下面范文按这些情形分段。

<!-- BEGIN:compiled J5 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 4.3 O.62A 评税要约（CO17；答题块原文，深查看该节）

**题面信号**：同时存在判决费用、后段 indemnity 费用及评税成本。

**给分句**
- J5-1　Check legal aid status and the relevant date.
- J5-2　Acceptance ordinarily requires filing and service within 14 days and before that date.
- J5-3　Use Forms 93A and 93B for acceptance and payment out.
- J5-4　Compare the taxed recovery with the payment under r.19 or the receiving party’s offer under r.20.
- J5-5　Offset only the amounts actually awarded and avoid counting money already received twice.
- J5-6　A party to taxation may make a costs offer by sanctioned payment, meaning a written costs offer accompanied by payment into court; the usual acceptance period is 14 days (O.62A).

**后果句**
- J5-R1　To limit the costs of taxation, make a sanctioned payment under O.62A by Form 93 on the items in dispute.

**常见错误**
- 有关当事人现时或曾受法援时先查 r.1(2) 的排除。
- 只接受部分时其余继续。
- 把本金、损害利息、双方获准费用、费用利息及已付款分列再抵。
- 不能用 O.22 的 28 日。

**范文**

**【支付方非受助】**

[谁付款] should make a sanctioned payment of HK$[拟付评税金额] by Form 93 under O.62A. Acceptance ordinarily requires filing and service within the period ending [作出后14日] and before [相关评税日]. Use Forms 93A and 93B for acceptance and payment out.

**【收取方】**

Use a written sanctioned offer identifying the bill or items. Compare the taxed amount of HK$[最终准许额] with that offer under r.20. Apply r.19 to an unbettered payment instead.

**【受法援】**

Check past as well as current legal aid in these proceedings. O.62A r.1(2) excludes the relevant aided party. Do not import the main action’s 28-day timetable.




> **事实改变时**　Check whether either party has been legally aided in these proceedings. O.62A r.1(2) excludes the relevant aided party.

**连带考点**：I2 · I4 · J4
<!-- END:compiled J5 -->

### J6 非当事人与律师责任

> **本块回答**：能否要案外人或对方律师付讼费。幕后控制资助者可被命令付讼费；律师不当行为浪费讼费的可负个人责任。

**判断次序**
- 要谁付讼费？
 - 本案以外的人（例如幕后资助者）→ 找出实际控制诉讼并从中得益的人（抄 J6-1）；法院考虑他是否拥有或控制一方、控制或资助诉讼、会得益等（抄 J6-8）；在给予通知和陈述机会后，依 HCO s.52A 和 O.62 r.6A 申请非当事人讼费命令（抄 J6-2）；整段答案见下方范文「非当事人」
 - 对方的律师（浪费讼费）→ 指出律师不当、不合理或疏忽的行为、由此浪费的工作和应由其承担的金额（抄 J6-3）；整段答案见下方范文「代表律师」
 - 什么时候申请：通常在程序结束后，向审理该案的法官或聆案官申请（抄 J6-5）；以双方传票送达有关律师（抄 J6-7）
 - 两个阶段：先显示清楚的表面个案并让律师陈述，再作实质评估（抄 J6-6）；投诉越不清楚、越复杂，越不可能进入第二阶段（抄 J6-10）
 - 命令内容：律师与客户之间的讼费不准收取，或律师偿还客户已付对方的讼费，或弥偿对方的讼费（抄 J6-9）；申请的讼费通常由律师按 party and party 基准支付（抄 J6-11）
 - 浪费是客户自己的决定造成的 → 不能只因败诉就推断律师失当，也不要引诱披露受特权保护的意见（抄 J6-4）；整段答案见下方范文「客户自行决定」

**情形区分**：非当事人；代表律师；客户自行决定。下面范文按这些情形分段。

<!-- BEGIN:compiled J6 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 5. 非当事人讼费（CO17；答题块原文，深查看该节）

**题面信号**：幕后资助者控制诉讼、律师失责导致白费聆讯。

**给分句**
- J6-1　Identify who actually controlled and stood to benefit from the litigation.
- J6-2　If just, seek a non-party costs order under s.52A HCO and O.62 r.6A after notice and an opportunity to be heard.
- J6-3　For [lawyer’s act], instead identify improper, unreasonable or negligent conduct under O.62 r.8, the wasted work it caused and the amount justly attributable to it.
- J6-4　Do not infer misconduct merely from defeat or invite disclosure of privileged advice.
- J6-5　A wasted costs application should usually be made only at the conclusion of the proceedings, before the judge or master who tried the matter (PD 14.5 para.9).
- J6-6　Wasted costs follow a two-stage approach: first a clear prima facie case must be shown, with the legal representative allowed to be heard; at the second stage the court assesses the application substantively (O.62 r.8B(1); Ma So So Josephine).
- J6-7　The application is normally made by inter partes summons served on the legal representative concerned.
- J6-8　In deciding whether a non-party was the real party, the court may consider whether it owned or controlled a party, controlled or funded the proceedings, stood to benefit, or caused a false claim or defence to be pursued (Big Island Construction (HK) Ltd v Wu Yi Development Co Ltd).
- J6-9　A wasted costs order may disallow costs as between the legal representative and the client, or direct the legal representative to repay to the client costs which the client was ordered to pay to other parties, or to indemnify other parties against costs incurred by them (O.62 r.8(2)).
- J6-10　The less clear or more complicated and wide-ranging the complaint is, the less likely the court will allow it to proceed to the second stage (PD 14.5 para.18).
- J6-11　Where a wasted costs order is made, the costs of the application are normally payable by the legal representative on the party-and-party basis, subject to conduct in the wasted costs proceedings (PD 14.5 para.33).

**常见错误**
- 给被指者通知和答辩机会，保护客户特权。
- 董事身份、单纯出资或败诉均不足。

**范文**

**【非当事人】**

[实际控制者] controlled the proceedings and stood to receive [其取得的经济利益]. Give notice and an opportunity to be heard before seeking a just non-party order under s.52A HCO and O.62 r.6A. Funding alone is insufficient.

**【代表律师】**

For wasted costs under O.62 r.8 identify why [律师导致重复的步骤] had to be repeated and the improper, unreasonable or negligent conduct that caused it. Confine the request to HK$[白费额] and respect privilege.

**【客户自行决定】**

The expense followed the client’s instruction despite proper advice. An adverse outcome alone does not justify an order against the solicitor.




> **事实改变时**　If the additional expense came from the client’s decision despite proper advice, identify why a wasted costs order against the solicitor would be inappropriate.
<!-- END:compiled J6 -->

### J7 费用获判、评定与支付

> **本块回答**：讼费什么时候可以拿、怎么拿。须有明确命令；中间申请结束时即席评定并于十四日内支付。

**判断次序**
- 讼费要有法院的明确命令才可取回（抄 J7-6）；法院可在任何阶段处理讼费，可命令非受助人即时支付（抄 J7-7）
- 中间申请结束时
 - 一般 → 现在就要求讼费，请法院按清单即时评定（抄 J7-1）；只评定该申请的讼费（抄 J7-5）；即时评定的讼费在命令后 14 日内支付（抄 J7-9）；整段答案见下方范文「通常即席付款」
 - 另定了付款日 → 属 O.62 r.9B 的，在 14 日内或所定日期前支付（受助人例外）（抄 J7-2）；整段答案见下方范文「另定付款日」
 - 被即时评定的一方仍可要求正式评定，但评定不必要或结果明显偏低的，可受进一步制裁（抄 J7-8）
- 判决中只有暂准讼费命令 → 在所定期间内向作出判决的法院申请，附上相关要约和比较（抄 J7-3）；这不是对已评定账单某项目的复核（抄 J7-4）；整段答案见下方范文「判决中暂准费用令」

**情形区分**：通常即席付款；另定付款日；判决中暂准费用令。下面范文按这些情形分段。

<!-- BEGIN:compiled J7 (来源：[CO17] Costs, Assessment and Taxation.md 答题块，勿在此处修改) -->
**制度卡**：J 卡 · 4.1 简易评估（CO17；答题块原文，深查看该节）

**题面信号**：当事人要求今天取回申请费，或主案已经宣判但费用暂准；中间申请胜诉后能否即时取回讼费。

**给分句**
- J7-1　Seek costs now and invite summary assessment on the schedule.
- J7-2　If the resulting direction falls within O.62 r.9B, comply within 14 days or by the date specified, subject to the aided-person exception.
- J7-3　If the judgment gives only a provisional costs order, apply to the deciding court within the stated window with the relevant offer and comparison.
- J7-4　Do not treat this as a review of an item in a taxed bill.
- J7-5　The costs of an interlocutory application are normally dealt with when that application is disposed of, and only the costs of that application may be summarily assessed; the costs of preparing pleadings in the main action are not included.
- J7-6　A party normally cannot recover costs without an express costs order.
- J7-7　The court may deal with costs at any stage and may order a person who is not an assisted person to pay them forthwith even before the proceedings conclude (O.62 r.4(1)).
- J7-8　A party subject to a summary assessment may have the costs taxed, but may face further sanction if taxation was unnecessary or produces a disproportionately low outcome.
- J7-9　At the end of an interlocutory application the court may summarily assess the costs in place of taxation; the assessed costs are payable within 14 days of the order (O.62 rr.9A–9B).

**期限句**
- J7-T1　within 14 days of the date of the direction or order; or 　Master 期限表「Summary assessment」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 受助人有例外。
- 判决中 costs order nisi 不是 Master 的 provisional taxation，不可直接套 r.21B。
- 若要约受保密限制，要在可披露时尽快交给作费用裁判的法官。

**范文**

**【通常即席付款】**

The payment direction was made on [即席命令日]. If O.62 r.9B applies and no alternative date was fixed, pay by [14日期满日], subject to the aided-person exception.

**【另定付款日】**

The court expressly fixed [法院另定日期]. Comply on that date rather than starting a fresh period after taxation.

**【判决中暂准费用令】**

Apply to the deciding judge by [判决所列异议末日] with the relevant offer and comparison. This concerns entitlement under a provisional costs order, not review of an item in a provisional taxation.




> **事实改变时**　If the order fixes a different payment date, follow it. An aided person does not fall within the ordinary r.9B(1) rule.

**连带考点**：B4 · B8 · D1 · D3 · F8 · I2 · I4 · J2 · J3 · J4 · Master「算日方法」
<!-- END:compiled J7 -->

## L　执行及回收

依据卡：CO18

### L·0 主题规则总览（取自 L 卡，即 CO18）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **须由债权人申请，法院不能自行下令。** 理由之一是监禁会让债权人负担赡养费，法院不应自行加诸债权人。
- **证明标准是排除合理怀疑。** 监禁与藐视程序同属刑事性质（讲师："more criminally related"）。
- **只适用于个人。** 对公司或公司 officer，监禁在概念上难以成立（讲师："difficult to put a company in prison"）。
- **除外**：债务人的营业工具，以及本人和受养家人的必要衣物与寝具，合计不超过 HK$10,000（讲义口径，见 open O-18-6）。
- **约束时点**：writ 自交付执达吏时起约束债务人的货物（s.21C HCO）；执达吏只取得扣押权，不取得业权；债务人其后转让的货物仍受追及；例外是善意有偿取得而不知 writ 已交付者。执达吏须在 writ 背面批注收到的时间。
- **扣押**：进入货物所在处所并表达扣押意图。实务上，执达吏通常先发通知（讲师经验约 2–3 次），入场后列清单，派保安看管、锁场，给债务人约 5 个工作日清偿，否则公开拍卖。
- **售卖**：执达吏必须变卖，不能把货物直接交给债权人抵债；原则上公开拍卖（O.47 r.6(1)）；债权人、债务人或执达吏可以传票申请其他方式（如私人出售），须说明理由（O.47 r.6(2)），并在 return day 前不少于 4 个整天送达各方。须在合理时间内以可得的最佳价格出售；买家取得良好业权；售后 14 个整天内把扣除执行费用后的所得付给债权人。
- **前提**：须是已确定的款项；尚未评估的损害赔偿、尚未完全评定的讼费单都不行（*Cheung Yuk Chun v Yeung Wo Fai*，讲义口径）。权力来自 ss.20–20B HCO（区院 s.48、ss.52A–52AB DCO）；O.50 规定程序，本身不产生全部实体权限。
- **可押财产只有三类**：土地（包括实益权益及售卖收益）；证券（政府债券、香港公司股票、股东名册在港的海外公司股票、香港单位信托）；法院存款（例如讼费担保金）。车辆等动产不可押记。为第三人以信托持有的财产不可押记（*S-J v Chau Mei Ha*，讲义口径）。
- **土地**：优先次序按注册日期（s.3(1) LRO）。例：A 于 5 月 5 日取得押记，6 月 3 日才注册；B 于 5 月 19 日取得、5 月 26 日注册，则 B 优先。不注册，对其后善意付费的买家或承按人无效；resulting 或 constructive trust 不能注册，可能优先于其后注册的押记（*Si Tou Choi Kam v Wealth Credit*，讲义口径）；注册 5 年后失效，可重新注册（s.17 LRO）。售卖所得先清偿按揭银行，再到押记人。
- **证券**：nisi 后债务人的任何处分对债权人无效；获送达者不得转让证券或支付股息利息，除非法院许可，违者须赔偿；absolute 后连同 stop notice 送达保管机构，阻止转让登记，stop notice 送达后才生约束。
- **衡平执行接管人（O.51）**：法院考虑债权人申索的金额、接管人可能取得的金额，以及委任的成本，决定是否公正便利。

### L1 判后资产与问询

> **本块回答**：判决后债务人资产情况不明时怎么查。公司可讯问高级人员，个人可申请债务人问询；先查余额与暂缓执行状态。

**判断次序**
- 先查判决还未清偿的余额，以及是否已有暂缓执行（抄 L1-R1）
- 判定债务人是公司还是个人？
 - 公司 → 依 O.48 申请命令，讯问能解释账目和资产转移的高级人员（抄 L1-1）；写明要出示的簿册，送达命令，在聆案官席前讯问（抄 L1-2）；整段答案见下方范文「公司欠债」
 - 讯问只是为了找出资产，不会令该高级人员对公司债务负个人责任（抄 L1-4、L1-R2）
 - 个人 → 考虑 O.49B 及要求出庭的措施（抄 L1-3）；整段答案见下方范文「个人金钱判债」
 - 债务人不遵守分期付款命令 → 可申请监禁最多三个月（Form 105）（抄 L1-6）；监禁不消灭判决债务（抄 L1-5）；门槛三句不可少：只能由债权人申请、法院不主动（抄 L1-12）；排除合理怀疑证明 r.1B(1) 三肢之一（抄 L1-13）；单纯无力清偿不能监禁、推论须唯一合理（抄 L1-14）
- 不按命令出席讯问 → 可构成藐视并被交付羁押（抄 L1-7）
 - 交付羁押的程序：先单方取得许可，再以原诉传票申请（抄 L1-11）；整套见本卡 7.2
- 讯问的讼费：有成果的通常归债权人，没有成果的不作讼费命令（抄 L1-8）；债务人说谎的，债权人可按弥偿基准取回（抄 L1-9）；讼费加入判决债务（抄 L1-10）

**情形区分**：公司欠债；个人金钱判债。下面范文按这些情形分段。

<!-- BEGIN:compiled L1 (来源：[CO18] Judgment Enforcement and Asset Recovery.md 答题块，勿在此处修改) -->
**制度卡**：L 卡 · 2.1 两种问询的分工（CO18；答题块原文，深查看该节）

**题面信号**：判决未付款，只有董事姓名或怀疑财产转移。

**给分句**
- L1-1　For a corporate debtor obtain an O.48 order for examination of an officer able to explain [accounts and transfers].
- L1-2　Specify the books to be produced, serve the order and question the officer before the Master.
- L1-3　For an individual money debtor consider O.49B and the available attendance measures.
- L1-4　The examination identifies assets.
- L1-5　Imprisonment under O.49B does not extinguish the judgment debt (O.49B r.1C).
- L1-6　If the debtor defaults on an instalment order, the creditor may apply for imprisonment for up to three months using Form 105 (O.49B r.1B(3), (5)).
- L1-7　Failure to attend in compliance with the examination order may constitute contempt and lead to committal.
- L1-8　The costs of a productive examination are ordinarily awarded to the judgment creditor, while no order as to costs is made where the examination is unproductive (Trading Consultants).
- L1-9　If the debtor lies at the examination, the judgment creditor may recover costs on an indemnity basis (Hung Kai Finance).
- L1-10　The costs of the examination are added to the judgment debt (Tadashi Furusawa).
- L1-11　An order of committal requires leave, applied for ex parte to a judge with a statement and an affidavit (O.52 r.2); once leave is granted, the originating summons must be entered for hearing within 14 days and served personally at least 8 clear days before the hearing (O.52 r.3).
- L1-12　Imprisonment may be ordered only on the judgment creditor’s application and never of the court’s own motion, because the creditor must fund the debtor’s maintenance during imprisonment (Hung Kai Finance).
- L1-13　The creditor must prove beyond reasonable doubt one of the three alternative limbs of O.49B r.1B(1): ability to pay but failure to do so, disposal of assets to avoid satisfaction, or wilful failure to make a full disclosure (Citibank NA v Chow Tat Sang).
- L1-14　Imprisonment punishes evasion of the judgment, not poverty: mere inability to pay is never a ground, and an inference of intention must be the only reasonable inference from clearly proved primary facts (Ferryhill; Glory Link).

**后果句**
- L1-R1　Check the unsatisfied judgment balance and any actual stay first.
- L1-R2　It does not make an officer personally liable for the company’s debt.

**常见错误**
- 公司董事被问不因此成为个人债务人。
- 缺席或故意规避另查法定措施。
- 不能从无财产直接推监禁。

**范文**

**【公司欠债】**

[判债人准确名称] owes HK$[尚欠净额]. Under O.48 seek examination of [知悉账目的 officer] about [拟追查的应收款] and require production of [相关账册]. Obtain and serve the attendance order. Examination does not make the officer personally liable.

**【个人金钱判债】**

Consider O.49B as well as O.48. Ask what property and receivables are presently available to satisfy HK$[尚欠净额]. Distinguish a refusal to comply with an attendance order from genuine inability to pay.




> **事实改变时**　Ask what receivables are presently available, their debtor and maturity date. A refusal to answer is a different problem from an inability to pay.
<!-- END:compiled L1 -->

### L2 扣押动产

> **本块回答**：如何扣押债务人的动产抵债。签发扣押令状并向执达主任提供清单按金；第三人主张所有权的走间际程序；超过六年须许可。

**判断次序**
- 要扣押的财物是不是判定债务人的？
 - 是 → 签发扣押债务人财产令状，指明地点（抄 L2-1）；向执达主任提供清单、按金和拥有权资料（抄 L2-2）；整段答案见下方范文「属于债务人」
 - 登记处凭判决和付款期已过的确认才盖印令状（抄 L2-5）
 - 不能扣押：只是租用的处所、租购而债务人没有实益权的货物（抄 L2-6）；营业工具和必要的衣物寝具，合计 HK$10,000 以内（抄 L2-7）
 - 排除租来的货物，比较预计变卖所得与扣押和储存的费用（抄 L2-R1）；按令状变卖的买家取得良好业权（抄 L2-10）
 - 第三人声称财物属于他 → 可能要以互争权利诉讼处理（抄 L2-3）；债权人承认其申索的，执达主任撤回占有（抄 L2-9）；整段答案见下方范文「第三人主张」
- 要不要先取得法院许可？
 - 判决已满六年，或当事人有变动（例如死亡）→ 要许可（抄 L2-8）；整段答案见下方范文「已满六年」
- 债务人要求暂缓执行或分期付款吗？
 - 理由：有特殊情况使执行不适宜，或无力支付（抄 L2-4）；要有经济能力的证据和可行的付款建议（抄 L2-R2）
 - 申请：判决时口头申请，或其后以传票加誓章申请，回讯日前至少 4 日送达债权人（抄 L2-11）

**情形区分**：属于债务人；第三人主张；已满六年。下面范文按这些情形分段。

<!-- BEGIN:compiled L2 (来源：[CO18] Judgment Enforcement and Asset Recovery.md 答题块，勿在此处修改) -->
**制度卡**：L 卡 · 4.1 性质与可扣范围（CO18；答题块原文，深查看该节）

**题面信号**：债务人在店内有机器、存货，第三人称设备租回。

**给分句**
- L2-1　Issue a writ of fieri facias directed to [location] for goods owned by the judgment debtor, after obtaining leave under O.46 r.2 if required.
- L2-2　Provide the bailiff with the inventory, deposit and ownership information.
- L2-3　A third-party claim may require interpleader.
- L2-4　Execution may be stayed under O.47 r.1(1) where there are special circumstances which render it inexpedient to enforce the judgment, or where the applicant is unable to pay (BIS Consultants Ltd v Dao Heng Bank Ltd).
- L2-5　The Registrar seals the writ only upon production of the judgment and confirmation that the time for payment has expired (O.46 r.6(2), (4)).
- L2-6　Premises that are merely rented cannot be the subject of execution; goods held under hire-purchase in which the debtor has no beneficial title cannot be seized.
- L2-7　Tools of the debtor’s trade and necessary clothing and bedding of the debtor and dependants are exempt up to a total value of HK$10,000.
- L2-8　Leave is required to issue execution where a change has occurred in the parties, such as death (O.46 r.2(1)(b)).
- L2-9　If the execution creditor admits the third-party claim, the bailiff withdraws from possession (O.17 r.2(4)).
- L2-10　A purchaser of goods sold under the writ obtains good title (HCO s.21D(2)).
- L2-11　The application may be made orally when judgment is given or afterwards by summons supported by affidavit, served on the judgment creditor not less than four days before the return day; the stay may be absolute or for a period and on conditions (O.47 r.1(2)–(4)).

**后果句**
- L2-R1　Exclude leased goods and compare expected sale proceeds with seizure and storage costs.
- L2-R2　The debtor may seek a stay under O.47 r.1 on evidence of means and a practicable payment proposal.

**期限句**
- L2-T1　Master 期限表「Writ of execution」行（期限表；算日按 Master「算日方法」八步）：O.46 r.2：判决已满 6 年等情形先求 leave 记判决或命令日期；判决债时效与 writ 许可另算；先扣已收及核 stay

**常见错误**
- 第三人主张可触发 interpleader。
- 债务人以特殊情况或无力一次偿付申请 O.47 stay，提出可靠分期。

**范文**

**【属于债务人】**

Subject to any required leave under O.46 r.2, issue a writ of fieri facias. Instruct the bailiff to seize [财物名称] at [地点]. The estimated net proceeds are HK$[预计拍卖净额] after removal and storage.

**【第三人主张】**

[权属文件] suggests that [财物名称] is leased. Resolve title and any interpleader issue before treating the goods as available for sale.

**【已满六年】**

More than six years have passed since [判决日]. Seek leave before issuing the writ of execution and explain the delay and balance.




> **事实改变时**　If a supplier retained ownership, identify the precise asset and title evidence before giving further seizure instructions.

**连带考点**：B8 · L4 · L5 · M1 · Master「算日方法」
<!-- END:compiled L2 -->

### L3 银行扣债

> **本块回答**：如何冻结并扣取债务人的银行存款。第三债务人命令须债务已到期且单独实益拥有；先取得 nisi 命令再排期。

**判断次序**
- 判决债务已确定且至少 HK$1,000 吗？（抄 L3-1）
- 银行欠判定债务人的钱符合条件吗？
 - 债务须现已到期，或基于现有义务将来到期（抄 L3-8）；须由判定债务人单独并实益拥有，不是以受托人或代理人身份持有（抄 L3-9）；公司银行在香港经营业务即属在司法管辖区内（抄 L3-10）
 - 有账户线索（例如对方的汇款记录）→ 依 O.49 单方申请暂准命令（抄 L3-2）；出示线索，说明为何相信该银行欠债务人的钱（抄 L3-3）；整段答案见下方范文「有账户线索」
 - 只有旧记录，或账户是透支 → 没有可扣押的债务；整段答案见下方范文「只有旧记录或透支」
- 暂准命令以后
 - 暂准命令作出后，有关债务在回讯日前被扣押（抄 L3-11）
 - 回讯日前至少 15 日亲自送达银行（抄 L3-4）；除非另有命令，其后至少 7 日、且聆讯前至少 7 日送达债务人（抄 L3-5）；整段答案见下方范文「接排期」
 - 申请绝对命令：法院有酌情权，由债务人说明为何不应作出（抄 L3-6）；仅有无力偿债或清盘传闻，通常不足以拒绝（抄 L3-7）；清盘呈请已提出或已清盘的，看 L6
- 结果：银行按绝对命令付款，即解除其对债务人的责任（抄 L3-12）；债权人的扣押程序讼费优先于判决债务取回（抄 L3-13）

**情形区分**：有账户线索；接排期；只有旧记录或透支。下面范文按这些情形分段。

<!-- BEGIN:compiled L3 (来源：[CO18] Judgment Enforcement and Asset Recovery.md 答题块，勿在此处修改) -->
**制度卡**：L 卡 · 5.2 成立条件（CO18；答题块原文，深查看该节）

**题面信号**：已知判定债务人在某银行有存款或账户（例如曾收到对方转账），想扣押银行欠债务人的款项。

**给分句**
*答题主线*
- L3-1　Check that the quantified judgment debt is at least HK$1,000.
- L3-2　Apply ex parte under O.49 for a garnishee order nisi.
- L3-3　Exhibit [remittance] and explain why the bank within the jurisdiction is believed to owe a debt due or accruing due to the judgment debtor.
- L3-4　Serve the bank personally at least 15 days before the return day.
- L3-5　Unless otherwise ordered serve the debtor at least seven days later and at least seven days before the hearing.
- L3-6　Seek an absolute order; the court has a discretion, and the burden of showing why the order should not be made absolute is on the debtor.
*条件与测试*
- L3-7　Insolvency or a rumour of winding up alone does not usually justify refusing an absolute order; the burden of showing cause is on the judgment debtor (Roberts Petroleum v Bernard Kenny; Rooke v HV Construction Services).
- L3-8　A debt accruing due must arise from an existing obligation, even though payment becomes due only in the future.
- L3-9　The garnished debt must be solely and beneficially owned by the judgment debtor rather than held as trustee or agent.
- L3-10　A corporate garnishee is within the jurisdiction if it carries on business in Hong Kong (Transunion Ltd v Hongkong Taijin Industry Ltd).
*后果*
- L3-11　When a garnishee order nisi is made, the relevant debt is attached pending the return day.
- L3-12　Payment by the garnishee in compliance with an order absolute is a valid discharge of the garnishee’s liability to the judgment debtor (O.49 r.8).
- L3-13　The judgment creditor’s costs of the garnishee proceedings are retained in priority to the judgment debt (O.49 r.10).

**常见错误**
- 亲送银行至少早 15 天，自送达约束。
- 其后至少 7 日再送债务人，且至少在回庭前 7 日。
- 查联名、透支、抵销及竞争权利。

**范文**

**【有账户线索】**

The quantified debt of HK$[判债余额] meets the HK$1,000 threshold. The transfer on [汇款记录日] supports an application under O.49 against [银行名]. Prove a debt due or accruing due and seek a garnishee order nisi ex parte.

**【接排期】**

Serve [银行名] personally on [银行亲送日], at least 15 days before [回庭日]. Unless otherwise directed serve the debtor on [债务人送达日], at least seven days after bank service and seven days before [回庭日]. Seek an absolute order if undisputed.

**【只有旧记录或透支】**

The old transfer does not establish a current credit balance. An overdrawn account supplies no debt to attach.




> **事实改变时**　A transfer record can identify a bank but cannot establish a present credit balance. Check competing title and any right of set-off.

**连带考点**：L4 · L6
<!-- END:compiled L3 -->

### L4 押记与出售

> **本块回答**：债务人的物业或股份如何押记变现。先查剩余价值与实益权益归属；已订约出售或信托持有的不能押记；用答题框架组织「能否执行」的答案。

**判断次序**
- 判定债务人对该物业或股份有可执行的实益权益吗？
 - 先确定已有的押记（例如按揭）之后还有没有剩余价值（抄 L4-7）；合伙经营的处所，查是买下还是租用、业权在谁名下（抄 L4-6）
 - 只能押记债务人实际持有的权益；债务人已订约出售的，实益权益已转给买家（抄 L4-8）；为第三人以信托持有的，不能押记（抄 L4-11）
 - 有可执行的权益 → 依 O.50 申请暂准押记令（抄 L4-1）；整段答案见下方范文「存在可执行权益」
 - 没有剩余价值或不值得申请 → 整段答案见下方范文「不值得申请」
- 申请时要注意什么？
 - 只能就已确定的款项申请，未评估的损害赔偿或未评定完的讼费不可以（抄 L4-9）
 - 誓章写明判决、余额、已知债权人、业权证据和已有的押记（抄 L4-2），并核实该权益由债务人实益拥有（抄 L4-10）
 - 登记暂准和绝对押记令，暂准命令文件在聆讯前至少 7 日送达（抄 L4-3）；不登记的，对其后善意付款的买家或承按人无效（抄 L4-15）；登记五年后失效，可续期（抄 L4-18）
- 暂准命令以后
 - 暂准命令即施加临时押记（抄 L4-13）；押记令使债权人取得衡平押记，成为有担保债权人（抄 L4-14）
 - 证券：暂准命令后债务人的处置对债权人无效（抄 L4-16）；法院内的款项被押记的，债务人不得处置（抄 L4-17）
 - 申请绝对命令前，处理对其他债权人的不利影响（抄 L4-4）；配偶已就婚姻居所提出附属济助申请的，通常不作绝对命令（抄 L4-12）
- 要把物业变卖收回款项 → 另以原诉传票加誓章依 O.50 r.9A 申请出售（抄 L4-5）；整段答案见下方范文「接实现步骤」
 - 共有物业只押记到债务人份额、整幢出售不获准 → 申请衡平执行接管人收取其份额的租金（抄 L4-19）

**情形区分**：存在可执行权益；接实现步骤；不值得申请。下面范文按这些情形分段。

<!-- BEGIN:compiled L4 (来源：[CO18] Judgment Enforcement and Asset Recovery.md 答题块，勿在此处修改) -->
**制度卡**：L 卡 · 6.3 absolute 的裁量（CO18；答题块原文，深查看该节）

**答题框架**（「物业/股份能否执行、应否执行」题整段写；资产筛查先看 L5 对照表）

【能否押记＋取决于哪些事实】

> A charging order is available only over the judgment debtor's beneficial interest in land, securities or funds in court, and only for a liquidated sum. Three facts decide whether it is worthwhile: (1) the equity remaining after prior charges — [按揭余额与估值]: if there is no equity the application is pointless; (2) whether the debtor has already contracted to sell — if so the beneficial interest has passed to the purchaser (Tse Fook Choy, Joey Callan v Kwong On Bank Ltd); (3) whether the spouse has applied for ancillary relief over the matrimonial home — an absolute order is usually refused in that case (Harman v Glencross). Interest held on trust for a third party cannot be charged. Further instructions needed: [产权登记与名义], [按揭余额], [婚姻状况与任何附属济助申请].

【程序步骤】

> (1) Apply ex parte under O.50 for an order nisi with an affidavit deposing to the judgment, the amount outstanding, known creditors, the debtor's title and existing charges. (2) Register the order nisi and serve the papers at least 7 days before the hearing; unregistered orders are ineffective against subsequent bona fide purchasers or mortgagees for value. (3) At the hearing address any prejudice to other creditors before the order is made absolute. (4) To realise the security, apply separately by originating summons with affidavit under O.50 r.9A for an order for sale.

**题面信号**：查到楼宇或证券，但有按揭、共同业主或代持；判定债务人与配偶联权共有、已按揭的婚姻居所能否执行。

**给分句**
*答题主线*
- L4-1　Seek a charging order nisi under O.50 over the debtor’s beneficial interest in [asset].
- L4-2　Identify the judgment, balance, known creditors, title evidence and prior encumbrances.
- L4-3　Register both the nisi and, when made, the absolute order where appropriate and serve the nisi papers at least seven days before the hearing unless directed otherwise.
- L4-4　Address prejudice to other creditors before seeking an absolute order.
- L4-5　To realise the security, apply separately for sale by originating summons with affidavit evidence under O.50 r.9A.
*规则与依据*
- L4-6　For premises run by a partnership, check whether they were bought or rented and, if bought, whether title is held in the debtor’s own name (whatever his share) or in the partnership’s name; valuable goods in the shop belonging to the debtor may be taken by writ of fi fa.
- L4-7　Whether the judgment can be enforced against the property depends first on whether any equity remains after prior charges such as the mortgage.
- L4-8　A charging order attaches only to the interest the judgment debtor actually holds; once the debtor has contracted to sell, the beneficial interest passes to the purchaser (Ho King-yim v Lau King-mo [1980] HKLR 42; the past mark sheet cites Tse Fook Choy, Joey Callan v Kwong On Bank Ltd).
*条件与测试*
- L4-9　A charging order requires an ascertained sum and is unavailable for unassessed damages or costs not fully assessed.
- L4-10　The charging order affidavit must verify that the interest to be charged is beneficially owned by the judgment debtor (O.50 r.1(3)(d)).
*例外*
- L4-11　Property held on trust for a third party cannot be charged for the trustee’s personal judgment debt (S-J v Chau Mei Ha).
*后果*
- L4-12　Where the debtor’s spouse has a pending application for ancillary relief over the matrimonial home, the court will usually not make the order absolute but will transfer the application to be heard with the ancillary relief proceedings (Harman v Glencross).
- L4-13　A charging order nisi imposes an interim charge pending the return day.
- L4-14　A charging order gives the judgment creditor an equitable charge and makes the creditor a secured creditor (HCO s.20B(3)).
- L4-15　An unregistered charging order over land is void against a subsequent good-faith purchaser or mortgagee for valuable consideration (LRO s.3(2)).
- L4-16　After a charging order nisi over securities, any disposition by the judgment debtor is invalid as against the judgment creditor (O.50 r.5(1)).
- L4-17　Where money in court is charged, the judgment debtor must not dispose of it (O.50 r.6).
*期限与程序*
- L4-18　Registration of a charging order over land ceases to have effect after five years but may be renewed from time to time (LRO s.17).
*替代途径*
- L4-19　Where a charging order attaches only to the debtor’s share of co-owned property and a sale of the whole property is not ordered, the creditor may apply for a receiver by way of equitable execution to receive the debtor’s share of the rents and profits (Chan Ching Kit Katherine v Lam Sik Shi).

**常见错误**
- 通常至少提前 7 日送达。
- absolute 是担保，收款仍须另求 sale。
- 优先权和他人损害影响法院决定。

**范文**

**【存在可执行权益】**

Seek a charging order nisi under O.50 over [实益拥有人]’s beneficial interest in [资产编号]. Disclose known creditors and the prior charge of HK$[先押余额]. The apparent available equity is HK$[可用净值].

**【接实现步骤】**

Register where applicable and serve the nisi papers at least seven days before [聆讯日] unless otherwise directed. Seek an absolute order, register and serve it, then apply separately for sale by originating summons with evidence under r.9A.

**【不值得申请】**

The prior charge appears to exhaust the equity. Obtain a redemption figure before incurring further sale costs.




> **事实改变时**　If the prior mortgage consumes the equity, a charging order may yield no economic recovery. Obtain the redemption balance before seeking sale.

**连带考点**：A6 · F3 · F4 · F6 · F10 · J2 · L2 · L3 · L5 · L6 · M4
<!-- END:compiled L4 -->

### L5 收款策略与竞合

> **本块回答**：判后掌握债务人资产线索时，应选哪种执行手段、按什么顺序追收。先按资产—手段对照表定首选与后备，联名账户、合伙资产、已按揭物业各有专门排除规则；多种资产并存的题目按连带考点逐资产展开。

**判断次序**
- 债务人有多种资产，先执行哪一种？
 - 先执行容易变现、成本低的（例如银行存款）（抄 L5-1）；余额再以已有押记后的物业剩余价值作担保（抄 L5-2）；整段答案见下方范文「多种资产」
 - 所有收回的款项都从同一余额中扣减，并告知法院有重叠的命令（抄 L5-3）
 - 一种执行方式被暂缓，不妨碍使用其他方式（抄 L5-6）；判决债务按法院命令或首席法官所定利率计单利，现为年息 8.000%（抄 L5-5）
- 能执行谁的财产？只能执行判定债务人本人的财产，不能执行配偶的财产（抄 L5-7）；境外的财产要取得当地承认和执行的意见（抄 L5-4）
- 要不要申请破产或清盘？
 - 个人：欠款至少 HK$10,000（抄 L5-8），通常先送达法定要求偿债书，三星期不付再提出呈请（抄 L5-9）
 - 公司：法定要求偿债书至少 HK$10,000，送达注册办事处三星期未清偿，可视为无力偿债（抄 L5-10）
 - 集体清偿程序已经开始 → 先查暂缓、优先次序和提出债权证明的途径，再决定是否继续执行（抄 L5-R1）；整段答案见下方范文「集体程序已开始」
- 其他手段：普通执行不可行时可申请衡平执行接管人（抄 L5-11）；交付羁押与扣押财产令状只适用于判令指明付款时限的情形，并须亲身送达、附违令后果通知（抄 L5-12）；见本卡 7.1、7.2

**情形区分**：多种资产；集体程序已开始。下面范文按这些情形分段。

<!-- BEGIN:compiled L5 (来源：[CO18] Judgment Enforcement and Asset Recovery.md 答题块，勿在此处修改) -->
**制度卡**：L 卡 · 3.1 顺序看事实，不按一张固定清单（CO18；答题块原文，深查看该节）

**资产手段对照表**（策略题第一步：逐项资产对号，再翻右列子题写程序；本表压缩自本卡第 3 节）

| 资产线索 | 执行手段 | 排除或前提 | 先核实 | 程序子题 |
| --- | --- | --- | --- | --- |
| 债务人在港储蓄／往来户口 | garnishee | 透支户、联名户、遗产或信托款不可（*CCIG Credit*） | 账户名义、余额 | L3 |
| 债务人手中的货物动产、车辆 | fi fa | 第三人业权 → interpleader；押记令不适用于动产 | 货物归属、净值 | L2 |
| 土地物业 | charging order，再申请售卖 | 无净值、已签出售协议（*Tse Fook Choy, Joey Callan v Kwong On Bank Ltd*）、配偶有附属济助申请（*Harman v Glencross*）→ 不值或受阻 | 按揭余额、净值、是否已售、婚姻状况 | L4 |
| 证券、私人公司股份 | charging order | 无变现价值则不值 | 持股比例、公司财政 | L4 |
| 法院存款 | charging order | — | 存款所属案件 | L4 |
| 合伙或生意店铺 | 先看物业是租是买：租则无产权可押；买则看登记在债务人个人还是合伙名义，个人份额可 charging，合伙财产按合伙规则处理 | 勿跳过名义核查直接申请 | 租约或产权登记、名义比例 | L4 |
| 店内生财货物 | fi fa（评分表常给替代分） | 同货物行动产 | 归属与估值 | L2 |
| 海外银行存款 | 原则上不可在港执行 | 先查该行在港分行及债项所在地法能否解除责任（*Société Eram*） | 银行结构、当地法律意见 | L3、L6 |
| 配偶或董事个人的财产 | 不可 | 判决只及于判定债务人本人 | — | — |
| 现金流或其他权益 | 评估 receiver | 比较可取金额与委任成本 | 现金流规模 | 本卡第 7 节 |

不知道债务人有什么资产 → 先翻 L1 判后问询，再回本表。

**题面信号**：多个执行可能同时进行，资产不足，或有外国资产。

**给分句**
- L5-1　Prioritise [identified debt] because it offers liquid recovery at lower cost.
- L5-2　Secure the remaining shortfall against [equity after prior charges].
- L5-3　Credit all realisations against one running balance and notify the court of overlapping orders.
- L5-4　For property abroad obtain advice on recognition and enforcement where the property is situated.
- L5-5　Judgment debts carry simple interest at the rate ordered or, absent an order, at the rate fixed by the Chief Justice; the rate has been 8.000% per annum from 1 April 2026 (HCO s.49(1)).
- L5-6　A stay of one mode of execution does not prevent the creditor from using another available mode of enforcement.
- L5-7　In Hong Kong a judgment cannot be enforced against the property of the judgment debtor’s spouse.
- L5-8　A common ground for a bankruptcy petition is an unpaid debt of at least HK$10,000 (BO s.6(2)).
- L5-9　A bankruptcy petition commonly follows service of a statutory demand and non-payment for three weeks.
- L5-10　A company may be deemed unable to pay its debts where a statutory demand for at least HK$10,000 is served at its registered office and not satisfied for three weeks (CWUMPO s.178(1)(a)).
- L5-11　A receiver by way of equitable execution may be appointed where execution by ordinary means is impracticable, for example to receive future dividends or rents; the court considers the amount claimed, the amount likely to be obtained by the receiver and the probable costs of the appointment (O.51 r.1; Karaha Bodas).
- L5-12　Committal and sequestration enforce a money judgment only where it specifies a time for payment (O.45 r.1(1)(e)–(f)); before enforcement the order must be served personally, endorsed with a penal notice (O.45 r.7(2), (4)), and an officer of a company can be committed or have his property sequestrated only if the order was also served on him personally (O.45 r.5(1), r.7(3)).

**后果句**
- L5-R1　If collective insolvency proceedings have intervened, check any stay, priority and proof-of-debt route before incurring more execution costs.

**常见错误**
- 不得以破产或清盘迫付有实质争议的债务。
- 外国资产须向所在地核承认、登记及当地执行。

**需索资料**（执行策略题逐项写，每项给两种结果）

- [资产登记或账户名义]：债务人单独实益拥有 → 可用对应手段；联名、配偶或第三人名下 → 该手段不可用。
- [物业估值与按揭余额]：有净值 → charging order 值得做；无净值或已签出售协议 → 不值得，转看其他资产。
- [银行户口类型]：贷方余额 → garnishee；透支或借方 → 不可 garnishee。
- [货物是否经营必需]：属债务人生意工具且价值有限 → 豁免或低值；多余存货设备 → fi fa 可变现。
- [是否已有清盘或破产呈请]：有 → 先查暂缓、优先次序和债权证明，个别执行可能白费；无 → 个别执行可继续。

**范文**

**【多种资产】**

Pursue [最易实现资产] first because net recovery is estimated at HK$[预计净额]. Secure only the remaining HK$[剩余缺口] against [后备资产]. Credit each recovery against a single balance to prevent double payment.

**【集体程序已开始】**

Check the stay, priority and proof-of-debt position before individual execution. Compare the real return after prior claims and costs, not the gross asset value.





**连带考点**：L2 · L4
<!-- END:compiled L5 -->

### L6 境外存款与集体清偿

> **本块回答**：存款在境外分行或债务人进入集体程序时怎么办。境外存款须证明香港命令能解除债务；集体程序开始后个别执行让位。

**判断次序**
- 存款在香港以外的分行吗？
 - 是 → 只有银行在司法管辖区内，且按香港命令付款能解除该存款债务，才考虑第三债务人命令（抄 L6-4）；取得专家证据，说明按管辖该存款的法律付款能否解除债务（抄 L6-R1）；不能解除的，银行有付两次的风险（抄 L6-R2）；整段答案见下方范文「境外存款」
- 债务人公司可能无力偿债吗？先查实际已开始或即将开始的集体程序（抄 L6-1）
 - 只有清盘传闻 → 不足以说明拒绝绝对命令能保障债权人公平分配（抄 L6-R3）；整段答案见下方范文「单纯清盘传闻」
 - 已经提出清盘呈请 → 一般政策是任何债权人不得取得优先，执行可被暂缓（抄 L6-2）；整段答案见下方范文「已见正式文件」
 - 公司最终被清盘 → 扣押须在清盘开始前已完成（即已收到款项），才可对抗清盘人（抄 L6-3）

**情形区分**：境外存款；单纯清盘传闻；已见正式文件。下面范文按这些情形分段。

<!-- BEGIN:compiled L6 (来源：[CO18] Judgment Enforcement and Asset Recovery.md 答题块，勿在此处修改) -->
**制度卡**：L 卡 · 7. 其他手段与集体清偿（CO18；答题块原文，深查看该节）

**题面信号**：债在外国分行，或另有债权人筹划清盘。

**给分句**
- L6-1　For an insolvent company examine what collective process has actually begun or is imminent.
- L6-2　Once a winding-up petition has been presented, the general policy is that no creditor should thereafter gain priority, and execution may be stayed save in very exceptional circumstances (Attlee Investments v Lee Chuen).
- L6-3　If the company is wound up, a creditor cannot retain the benefit of an attachment against the liquidator unless it was completed before the winding up commenced, and an attachment of a debt is completed only by receipt of the debt (Cap. 32 s.269).
- L6-4　For a debt situated outside Hong Kong, cite Astro Nusantara v Mitra and Société Eram: a garnishee order may be considered only if the bank is within the jurisdiction and payment under the Hong Kong order would discharge the debt under the law governing it, which requires expert evidence of that foreign law.

**后果句**
- L6-R1　Obtain expert evidence whether payment under the Hong Kong order would discharge the deposit debt under the law governing it (Société Eram).
- L6-R2　Without discharge the bank risks paying twice.
- L6-R3　Mere rumours of winding up do not establish that refusing an absolute order would secure distribution among creditors.

**常见错误**
- 日本定存不能只凭本地分行扣押。
- 清盘传闻、财困或未落实方案不等于集体清偿已开始或迫在眉睫。

**需索资料**（「执行境外存款还需什么资料」题逐项写，每项给两种结果）

- [存款银行及分行所在地]：在香港分行且付款可解除债项 → 第三债务人命令可考虑；纯境外分行 → 须专家证据或转当地执行（抄 L6-4、L6-R1）。
- [管辖该存款的法律下，按香港命令付款能否解除债务]：专家证据肯定 → 继续申请；否定 → 银行有双重支付风险，法院一般不批（抄 L6-R2）。
- [账户名义与实益拥有]：债务人单独实益拥有 → 可执行；信托、代理或联名持有 → 受阻。
- [该银行是否在香港经营业务]：是 → 处司法管辖区内；否 → 命令无从对其生效。
- [债务人公司集体程序状态]：已有清盘呈请 → 执行一般让位集体程序（抄 L6-2）；仅传闻 → 不足阻却绝对命令（抄 L6-R3）。

**范文**

**【境外存款】**

Confirm that [当地银行或分行] is within the jurisdiction. For the deposit of [存款币种及余额] obtain expert evidence that payment under a Hong Kong order will discharge the debt under the law of [境外存款国家]. Otherwise the bank risks double payment (Société Eram).

**【单纯清盘传闻】**

Insolvency rumours alone do not show that refusing an absolute order would secure equal distribution. Identify an actual or imminent collective process.

**【已见正式文件】**

Examine the effect of the step taken on [清盘呈请或决议日期] before pursuing individual priority. Consider the competing creditors and the collective distribution now available.




> **事实改变时**　If the local branch cannot discharge the foreign debt by paying here, investigate enforcement where the deposit is maintained.

**连带考点**：A7 · C2 · C4 · D3 · L3 · L4 · M4 · M5
<!-- END:compiled L6 -->

## M　上诉及暂缓

依据卡：CO07 · CO19

### M·0 主题规则总览（取自 M 卡，即 CO19）

以下是制度卡开头列出的核心规则，先通读，再看下面各子题。

- **这类上诉没有讼费担保的条文。** 往届讲评：2024-01 卷的上诉不由上诉法庭审理，没有容许讼费担保的条文；O.59 r.10 是上诉法庭的权力，不能引用。
- **逾期上诉要交代延误理由。** 往届讲评：本案理由是期限过后才发现新证据，须同时按 Ladd v Marshall 申请提出新证据。
- **区域法院法官驳回简易判决。** 往届讲评：题目写明是法官而不是聆案官，上诉由区域法院法官到上诉法庭：先向该法官申请上诉许可，被拒再向上诉法庭申请；驳回简易判决属非正审决定，考生误用正审的 28 天。除非明文规定不得上诉，任何决定都可以复核或上诉。
- **上诉只改赔偿额时的原审讼费。** 往届讲评：上诉只就赔偿额获部分胜诉，原告仍是原审胜方，原审讼费仍按结果判给原告。

### M1 聆案官上诉

> **本块回答**：对聆案官的决定不服，上诉到哪里去、要不要许可。一般决定上诉内庭法官无须许可；O.58 r.2 列明的特殊事项直接到上诉庭。

**判断次序**
- 聆案官作的是哪一类决定？
 - 先排陷阱：若决定是司法常务官依 O.5 r.6 或 O.12 r.1 就诉讼代表方式（法团由董事代表出庭）批出、拒绝或撤销许可 → 规则明文不准上诉，两条路都没有，直接答 no appeal lies（抄 M1-8）
 - O.58 r.2 列明的几类（如 O.14 r.6(2) 或 O.36 r.1 下的审讯、评估损害赔偿、O.49B、清盘或破产呈请）→ 上诉到上诉庭，不是内庭法官（抄 M1-6），接着看 M2；整段答案见下方范文「特殊事项」
 - 其他决定 → 不需要许可，直接上诉到内庭法官（抄 M1-1）；整段答案见下方范文「普通 CFI Master」
 - 期限：决定后 14 日内发出通知，发出后 5 日内送达（抄 M1-2）；送达后至少隔两个完整日才聆讯（抄 M1-3）；日期怎么数看 B8
 - 聆讯怎样进行：重新审理，法官可以参考但不受聆案官的意见约束（抄 M1-4、M1-5）；一般不接受新证据（抄 M1-7）；整段答案见下方范文「接聆讯效果」
- 上诉不会自动暂停原来的命令，要另外申请（抄 M1-R1）

**情形区分**：普通 CFI Master；接聆讯效果；特殊事项。下面范文按这些情形分段。

<!-- BEGIN:compiled M1 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 2.1 往届给分的操作顺序（CO19；答题块原文，深查看该节）

**题面信号**：原讼法庭 Master 作出特定披露等普通中间命令。

**给分句**
- M1-1　Appeal as of right to a Judge in Chambers under O.58 r.1.
- M1-2　Issue the notice within 14 days after the Master’s decision and serve all other parties within five days after issue.
- M1-3　Allow at least two clear days after service.
- M1-4　The appellant opens a rehearing.
- M1-5　The Judge may consider but is not bound by the Master’s view.
- M1-6　An appeal from a Master lies to the Court of Appeal, not a judge in chambers, only for the non-interlocutory decisions listed in O.58 r.2: trials under O.14 r.6(2) or O.36 r.1, assessments of damages, O.84A r.3, O.49B, winding-up or bankruptcy petitions and O.17 r.11(2) issues.
- M1-7　On an appeal from a master, no further evidence may be received except evidence of matters occurring after the decision or where special grounds exist (O.58 r.1(5)).
- M1-8　No appeal lies at all from a Registrar’s decision under O.5 r.6 or O.12 r.1 on the mode of representation — whether giving or refusing leave for a director to represent the corporation, or revoking such leave; do not frame it as a 14-day as-of-right appeal.

**后果句**
- M1-R1　Seek a separate stay and ask expressly for the costs of both hearings.

**期限句**
- M1-T1　Unless the Court otherwise orders, the notice must be issued within 14 days after the judgment, order or decision appealed against was given or made and must be served within 5 days after issue and an appeal to which this rule applies shall not be heard sooner than 2 clear days after such service. ( L.N. 404 of 1991 ; L.N. 129 of 2000 ) 　Master 期限表「HC Master → Judge」行（期限表；算日按 Master「算日方法」八步）
- M1-T2　O.3 r.2(2): Where the act is required to be done within a specified period after or from a specified date, the period begins immediately after that date.
- M1-T3　O.3 r.2(5): Where, apart from this paragraph, the period in question, being a period of 7 days or less, would include a specified day , that day shall be excluded. A specified day means a Saturday, a general holiday, a gale warning day, a black rainstorm warning day, or (where the act is to be done at an office of the Court) another day on which the office is closed (O.3 r.2(6)).

**常见错误**
- 由上诉人先陈词，重新聆讯。
- 没有自动 stay。
- 先查特别事项及区院是否走独立路线，不把所有 Master 等同。

**范文**

**【普通 CFI Master】**

Appeal as of right to a Judge in Chambers under O.58 r.1. The decision of [聆案官决定日] gives an issue deadline of [发通知最后日]. Issue on [实际发出日] requires service by [送达最后日]. Allow two clear days after actual service. The earliest hearing is [最早可听日期].

**【接聆讯效果】**

The appellant opens a rehearing. The Judge can consider but need not follow the Master’s view. Apply separately for a stay and seek the costs of both hearings.

**【特殊事项】**

Check O.58 r.2 before using that route. A decision falling within the specified exceptions is not an ordinary chambers appeal.




> **事实改变时**　If the decision falls within a special route under O.58 r.2, do not issue the ordinary notice to a Judge in Chambers.

**连带考点**：B8 · D7 · M2 · M3 · M4 · M7 · M9 · Master「算日方法」
<!-- END:compiled M1 -->

### M2 CFI 法官与区院上诉

> **本块回答**：对原讼庭或区院法官的决定上诉，路径与期限是什么。终局与中间决定分开；中间决定一般要许可且期限更短；程序步骤框架按次序写。

**判断次序**
- 先确定是哪个法院、终局还是中间的决定（抄 M2-1）
 - 原讼法庭法官的终局决定 → 不需许可，28 日内依 O.59 送达上诉通知（抄 M2-2、M2-10）；整段答案见下方范文「CFI 普通终局」
 - 原讼法庭法官的中间决定 → 一般需要许可，期限通常 14 日（抄 M2-4）；整段答案见下方范文「须许可的中间裁决」
 - 区域法院法官的决定 → 终局的 28 日、中间的 14 日内申请许可；被拒后 14 日内向上诉庭再申请（抄 M2-5）；整段答案见下方范文「区院法官终局」
- 需要许可时怎样申请？
 - 先向原审法官附上诉理由草稿申请（抄 M2-3）；被拒后 14 日内向上诉庭再申请（抄 M2-R1）
 - 直接向上诉庭申请 → 只在特殊情况下准许（抄 M2-12、M2-13）；不先向原审申请的，会不经考虑案情就被拒绝（抄 M2-14）
 - 对方反对 → 送达后 14 日内存档并送达反对陈述（抄 M2-15）；书面决定的，受屈一方可在 7 日内要求口头聆讯（抄 M2-16）；上诉庭认为完全没有理据的，可命令不得要求口头复议（抄 M2-11）
 - 获准后通常 7 日内送达上诉通知（抄 M2-6）
- 已过申请许可的期限 → 原审法院或上诉庭可在届满前后延长（抄 M2-7）；逾期上诉看 M5
- 谁可以上诉？对诉讼没有法律利益的人不能只因受影响而成为上诉方（抄 M2-8）；第三方只有在被命令受原告与被告之间的诉讼约束时才可上诉（抄 M2-9）
- 聆案官的决定看 M1
- 日期怎么数看 B8；获准上诉以后的程序看 M9

**情形区分**：CFI 普通终局；须许可的中间裁决；区院法官终局。下面范文按这些情形分段。

<!-- BEGIN:compiled M2 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 1.1 上诉庭拒绝“向上诉庭上诉”的许可，不能再去终审法院（CO19；答题块原文，深查看该节）

**程序步骤框架**（「怎样上诉／上诉途径」题按步编号写）

【法官决定的上诉】

> (1) Classify the decision: final or interlocutory, and by which court. (2) For a final decision of a CFI judge, no leave is needed: serve the notice of appeal within 28 days under O.59. (3) For an interlocutory decision of a judge, leave is generally required and the time is usually 14 days: apply first to the trial judge with draft grounds of appeal; if refused, renew the application to the Court of Appeal within 14 days. Going to the CA directly is allowed only in exceptional circumstances and is otherwise refused without consideration of the merits. (4) If leave is granted, serve the notice of appeal, usually within 7 days. (5) The respondent may file and serve a statement of opposition within 14 days of service; a party aggrieved by a paper decision may require an oral hearing within 7 days. (6) Out of time: the court below or the CA may extend time before or after expiry.

【聆案官决定】先看 M1；区院决定按树状对应分支。

**题面信号**：原审由原讼法庭法官或区域法院法官作出，问上诉的路径、许可与期限。

**给分句**
*答题主线*
- M2-1　Identify [court and final or interlocutory decision] first.
- M2-2　For an ordinary final CFI decision serve notice under O.59 within 28 days.
- M2-3　Where leave is needed, apply first below with draft grounds by [date].
- M2-4　The usual CFI interlocutory period is 14 days.
- M2-5　Under RDC O.58 r.2(4)(b)–(c) a District Judge’s final decision normally requires leave within 28 days, an interlocutory decision within 14; if refused, renew to the Court of Appeal within 14 days (r.2(4A)).
- M2-6　Once granted, normally serve notice within seven days.
*规则与依据*
- M2-7　The court below or the Court of Appeal may extend the period for applying for leave to appeal before or after its expiry (O.59 r.2B(6)).
*条件与测试*
- M2-8　A person without a legal interest in the proceedings cannot be a party to an appeal merely because commercially or otherwise affected by the decision.
- M2-9　A third party may appeal only if an order was made that it should be bound by the proceedings between the plaintiff and defendant.
*例外*
- M2-10　Except as otherwise provided, a notice of appeal from a final judgment of the Court of First Instance must be served within 28 days from the date of the judgment (O.59 r.4(1)(c)).
- M2-11　If the Court of Appeal considers a leave application totally without merit, it may order that no party may request oral reconsideration (O.59 r.2A(8)).
- M2-12　The Court of Appeal may allow a direct application for leave without an initial application to the judge or master below (O.59 r.2B(4)).
- M2-13　A direct application to the Court of Appeal without first applying to the judge or master below is available only in exceptional circumstances.
*后果*
- M2-14　A direct application to the Court of Appeal contrary to the requirement first to apply below will be refused without consideration of the merits (PD 4.1 para.18).
*期限与程序*
- M2-15　A party resisting an inter partes leave application must file and serve a statement of opposition within 14 days after service (O.59 r.2A(4)).
- M2-16　Where leave is determined on paper, an aggrieved party may within seven days request reconsideration at an inter partes oral hearing (O.59 r.2A(7)).

**后果句**
- M2-R1　If refused renew in the Court of Appeal within 14 days.

**常见错误**
- 一般拒后 14 日向 CA 再求，获准后 7 日送 notice。
- 核不可上诉事项、个别例外、档案与排期。

**范文**

**【CFI 普通终局】**

Serve the notice of appeal by [适用首个期限], 28 days after [原决定日] under O.59 r.4. Check the statutory exclusions before assuming a right of appeal.

**【须许可的中间裁决】**

Apply first to the judge below by [适用首个期限], ordinarily 14 days from [原决定日]. On refusal on [拒绝日], renew before the Court of Appeal by [拒后14日].

**【区院法官终局】**

Apply to the trial judge under RDC O.58 r.2 with draft grounds by [适用首个期限], 28 days after [原决定日]. If refused renew within 14 days. On grant serve notice by [准许后7日].




> **事实改变时**　If leave is refused on paper, check the right and time to request oral reconsideration before treating the application as finally disposed of.

**连带考点**：B8 · D6 · D7 · F2 · I3 · M1 · M3 · M5 · M9 · Master「算日方法」
<!-- END:compiled M2 -->

### M3 许可、事实与裁量

> **本块回答**：上诉许可的门槛是什么、哪类理据能打。合理胜诉机会指不只是空想；事实认定与裁量行使的攻击各有标准。

**判断次序**
- 能不能取得上诉许可？要有合理的胜诉机会，或其他符合公正利益的理由（抄 M3-1）；合理机会指不只是空想，但不必证明很可能胜诉（抄 M3-8）
 - 区域法院的决定 → 合理机会指有基于法律适用或事实认定错误的可争辩理由（抄 M3-7）
- 要质疑的是什么？
 - 只是不同意法官相信哪位证人或判多少 → 上诉庭不会推翻可信性的认定，除非明显错误（抄 M3-3、M3-6）；单纯不同意不太可能获许可（抄 M3-R1）；整段答案见下方范文「只有不同看法」
 - 纯粹基于推论、与证人神态无关的认定 → 不适用「明显错误」标准（抄 M3-9）
 - 有客观矛盾（例如文件与认定不符）→ 指出矛盾及其影响（抄 M3-4）；上诉庭按卷宗重新审理（抄 M3-2）；整段答案见下方范文「客观矛盾」
 - 质疑法官的酌情决定 → 要显示原则错误、遗漏重要因素、考虑无关因素或结果明显站不住（抄 M3-5）；整段答案见下方范文「裁量争议」

**情形区分**：只有不同看法；客观矛盾；裁量争议。下面范文按这些情形分段。

<!-- BEGIN:compiled M3 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 3.1 许可门槛（CO19；答题块原文，深查看该节）

**题面信号**：客户只是不同意法官相信哪位证人或金额高低。

**给分句**
- M3-1　The proposed appeal needs a reasonable prospect of success or some other reason in the interests of justice.
- M3-2　The appellate court reviews the record on a rehearing.
- M3-3　It will not disturb credibility findings unless plainly wrong (Ageas).
- M3-4　Identify [objective contradiction] and explain its effect.
- M3-5　For discretion, show a wrong principle, a material omission, an irrelevant consideration or a plainly untenable result.
- M3-6　A finding partly based on demeanour and partly on inherent probabilities is a finding of primary fact and can be overturned only if plainly wrong (Ageas).
- M3-7　For leave from a District Court decision, reasonable prospect of success means an arguable case based on a mistake in the application of law or a mistake in the finding of facts (楊嬡 v 南華金融控股有限公司).
- M3-8　A reasonable prospect of success means prospects that are more than fanciful but need not be shown to be probable (KNM v HTF).
- M3-9　The plainly wrong test does not apply where the challenged finding is based purely on inference or has nothing to do with witness demeanour or the trial judge’s firsthand receipt of evidence (Ageas).

**后果句**
- M3-R1　Leave is unlikely on a bare disagreement.

**常见错误**
- rehearing 并非重新听所有证人。
- 指出记录页和该错怎样改变结果，不能只说另一结论更好。

**范文**

**【只有不同看法】**

Leave is unlikely. Disagreement with “[受挑战认定原句]” at page [原判理由页码] identifies no plainly wrong finding under Ageas and no reasonable prospect of success or other reason in the interests of justice.

**【客观矛盾】**

[相反同期文件] records “[相反记录的原话]”, directly contradicting “[受挑战认定原句]”. If overlooked, that is a specific basis for disturbing the finding and reconsidering [受影响的救济], not simply a request to prefer another witness.

**【裁量争议】**

Identify a wrong principle or material omission, not simply a preferable result. Show why omission of [相反同期文件] affected [受影响的救济].




> **事实改变时**　Identify the passage of the judgment and the objective record said to contradict it. An alternative view of credibility is not enough by itself.

**连带考点**：B8 · M1 · M2 · M9 · Master「算日方法」
<!-- END:compiled M3 -->

### M4 新证据与新论点

> **本块回答**：上诉时能否提出新证据或新论点。新证据须过 Ladd v Marshall 三关；原审未提的新论点一般不被接纳。

**判断次序**
- 上诉时想提出新证据吗？
 - 按 Ladd v Marshall 三项条件：原审时尽合理努力也取得不到、很可能对结果有重要影响、表面上可信（抄 M4-2）；以誓章申请准许，说明搜寻和发现经过（抄 M4-1）
 - 原审时尽力仍拿不到 → 整段答案见下方范文「原审尽力仍拿不到」
 - 原审时一直可以搜到 → 不符合第一项条件（抄 M4-3）；整段答案见下方范文「一直可搜到」
 - 判决后才发生的事 → 另行区分（抄 M4-4）
 - 不符合三项条件 → 法院在特殊情况下仍有剩余酌情权（抄 M4-6）
 - 聆案官上诉中的新证据 → 看 M1；整段答案见下方范文「聆案官上诉中的新证据」
- 上诉时才提出新论点吗？若原审时提出、对方本会传召其他证据的，依 Flywin 反对（抄 M4-5）；整段答案见下方范文「上诉才提的新论点」

**情形区分**：原审尽力仍拿不到；一直可搜到；上诉才提的新论点。下面范文按这些情形分段。

<!-- BEGIN:compiled M4 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 4.1 审讯前已存在的新证据（CO19；答题块原文，深查看该节）

**题面信号**：上诉才找到旧邮件、判后发生新事件，或想换论点。

**给分句**
- M4-1　Seek permission to adduce [record] by affidavit explaining the search and discovery.
- M4-2　Under Ladd v Marshall the evidence could not with reasonable diligence have been obtained below, would probably have an important influence on the result and is apparently credible.
- M4-3　Here [earlier access] undermines the first condition.
- M4-4　Distinguish genuinely subsequent events.
- M4-5　Resist the new point under Flywin if the respondent would have called other evidence had it been raised below.
- M4-6　Even if the Ladd v Marshall conditions are not satisfied, the court retains a residual discretion to admit further evidence in exceptional circumstances, usually in public law cases, where the interests of justice require it.

**常见错误**
- 判后事实单独处理。
- Flywin 下新法律点若需对方本可提出的其他事实，反对不公平。
- 上诉不得补做本可完成的举证。

**范文**

**【原审尽力仍拿不到】**

Seek leave to adduce [新文件名称]. Despite [原审取证尝试], it became available only on [发现日]. The statement “[关键原文]” could materially influence the result. [能核实真伪的人] can authenticate it. These facts address diligence, importance and apparent credibility under Ladd v Marshall.

**【一直可搜到】**

[新文件名称] was searchable in the appellant’s own files before trial. Later discovery on [发现日] does not establish reasonable diligence.

**【上诉才提的新论点】**

Resist the point under Flywin if it would have required evidence the respondent lost the opportunity to call at trial.

**【聆案官上诉中的新证据】**

On an appeal from the Master to the Judge in Chambers, O.58 r.1(5) admits no further evidence, other than evidence of matters occurring after the Master’s decision, except on special grounds. [新文件名称] predates the decision and was not put before the Master by either party. No special ground explains why it could not have been produced then, so [the appellant] should not be permitted to rely on it.





> **事实改变时**　If the email remained searchable in the appellant’s own records throughout, explain why reasonable diligence was nevertheless insufficient.

**连带考点**：D3 · F4 · J2 · L4 · L6 · M1 · M5
<!-- END:compiled M4 -->

### M5 Stay 与逾期

> **本块回答**：上诉期间判决要不要暂停执行、逾期上诉怎么办。上诉本身不暂停执行，须另申请暂缓；逾期上诉须先申请延期并解释。

**判断次序**
- 已经上诉，胜方要执行判决吗？提出上诉本身不暂停执行（抄 M5-1）；要另外尽快申请暂缓（抄 M5-R1）；路径：先向作出命令的聆案官或原审法官申请（抄 M5-8），除非不可能或不切实际否则不得直接向上诉庭申请（抄 M5-9），聆案官拒绝的可就该拒绝上诉至法官（抄 M5-10）
 - 代表申请暂缓的一方 → 至少要有可争辩的上诉（抄 M5-7）；出示财务或资产处置的证据，说明不暂缓的话上诉胜诉也会落空（抄 M5-2）；整段答案见下方范文「要求暂缓」
 - 代表反对的一方 → 把这种损害与胜方享有判决成果的权利相衡量，并要求付款入法院或提供担保（抄 M5-3）；整段答案见下方范文「反对暂缓」
- 已经过了上诉期限吗？
 - 是 → 另行申请延期，指出延期的权力，解释迟延的长短和原因、上诉理据和对对方的影响（抄 M5-4）；终局判决的上诉期已过的，向上诉庭申请延期（抄 M5-6）；整段答案见下方范文「已过期限」
 - 迟延是因为新发现的证据 → 在同一申请中一并依 Ladd v Marshall 申请提出该证据（抄 M5-5）；看 M4

**情形区分**：要求暂缓；反对暂缓；已过期限。下面范文按这些情形分段。

<!-- BEGIN:compiled M5 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 5. 暂缓执行（CO19；答题块原文，深查看该节）

**题面信号**：已上诉，胜方要执行，败方错过期限。

**给分句**
- M5-1　Filing notice alone does not suspend enforcement.
- M5-2　Exhibit [financial or disposal evidence] showing why successful recovery on appeal would otherwise be nugatory.
- M5-3　Balance that prejudice against the winner’s entitlement to the fruits of judgment and offer payment into court or security.
- M5-4　If out of time, identify the power to extend and explain the length and reasons for delay, merits and prejudice in a separate application.
- M5-5　If the delay is explained by newly discovered evidence, include the Ladd v Marshall application to adduce that evidence in the same application, because the late discovery is the reason for the delay.
- M5-6　Where time for appealing a final judgment has expired, apply to the Court of Appeal for an extension of time (O.59 r.15; a past marking scheme describes this as an originating summons to the Court of Appeal seeking leave to appeal out of time), showing good reasons, a reasonable explanation, short delay and no serious prejudice.
- M5-7　An applicant for a stay pending appeal must demonstrate at least an arguable appeal.
- M5-8　Apply for the stay in the first instance to the master or judge who made the order: he has heard the argument and can best assess the prospects of the appeal (Source View Development v Café Happy Post).
- M5-9　Under O.59 r.14(4) an application that may be made either to the court below or to the Court of Appeal must not be made in the first instance to the Court of Appeal, unless special circumstances make it impossible or impracticable to apply to the court below.
- M5-10　If the master refuses the stay, the refusal may itself be appealed to a judge in chambers under O.58 r.1(1).

**后果句**
- M5-R1　Apply promptly for a stay pending appeal.

**常见错误**
- 延时另写逾期长短、每段原因、胜算和损害。
- 先确认该项期限有无延长权限，不能把一般规则无条件套入。

**范文**

**【要求暂缓】**

Appeal does not itself stay [已启动的执行步骤]. Seek a stay under O.59 supported by [对方不能返还的记录]. If the money cannot be recovered a successful appeal may be nugatory. Offer [可提供担保] to protect the winner meantime.

**【反对暂缓】**

The respondent can repay. The proposed appeal does not justify withholding the undisputed benefit of judgment. Consider partial execution instead.

**【已过期限】**

Also identify the power to extend. Account for the entire [逾期长度] delay and the steps taken since discovery on [发现误期日期]. Address merits and specific prejudice.




> **事实改变时**　If repayment is demonstrably secure, consider payment of the undisputed part instead of seeking a blanket stay.

**连带考点**：D3 · L6 · M2 · M4
<!-- END:compiled M5 -->

### M6 被上诉人与终审法院

> **本块回答**：被上诉人想维持或更改判决怎么办、如何上诉到终审法院。被上诉人通知有期限；赴 CFA 须先向上诉庭申请许可。

**判断次序**
- 代表上诉中的哪一方、要做什么？
 - 被上诉人想更改判决，或想以其他理由维持判决 → 依 O.59 r.6 送达被上诉人通知（抄 M6-1）；中间上诉 14 日、其他上诉 21 日（抄 M6-2）；送达后 2 日内交两份给司法常务官（抄 M6-3）；整段答案见下方范文「被上诉人」
 - 要上诉到终审法院 → 先在 28 日内、给 7 日通知向上诉庭申请许可，被拒后再向终审法院申请（抄 M6-R1）
 - 要指出具有重大广泛或公众重要性的具体问题，或其他应予考虑的理由（抄 M6-4）；首先要有合理可争辩的案（抄 M6-5）；整段答案见下方范文「实体判决赴 CFA」
 - 特殊情况下可由原讼法庭直接上诉到终审法院（抄 M6-6）
 - 上诉庭拒绝给予向上诉庭上诉的许可 → 该拒绝是终局的，不能再到终审法院争议（抄 M6-R2）；整段答案见下方范文「只是拒绝赴 CA」

**情形区分**：被上诉人；实体判决赴 CFA；只是拒绝赴 CA。下面范文按这些情形分段。

<!-- BEGIN:compiled M6 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 7. 终审法院（CO19；答题块原文，深查看该节）

**题面信号**：希望维持判决但采用其他理由、改变命令或挑战 CA 判决。

**给分句**
- M6-1　Serve a respondent’s notice under O.59 r.6 if seeking variation or relying on additional grounds for affirmance.
- M6-2　Allow 14 days for interlocutory or 21 days for other appeals from service.
- M6-3　Supply two copies to the Registrar within two days after service of the respondent’s notice.
- M6-4　For a final appeal identify the precise question of great general or public importance or why the matter otherwise ought to be considered.
- M6-5　As an initial threshold, an applicant for leave to appeal to the CFA must show a reasonably arguable case (Lee Kin Pong v HKSAR).
- M6-6　In particular and extraordinary circumstances, an appellant may appeal directly from the Court of First Instance to the Court of Final Appeal under HKCFAO ss.27A–27F.

**后果句**
- M6-R1　Apply first to the Court of Appeal within 28 days on seven days’ notice, then to the CFA within the applicable period if refused.
- M6-R2　A refusal of leave to appeal to the Court of Appeal itself is final under HCO s.14AB.

**期限句**
- M6-T1　where the notice of appeal related to an interlocutory order, within 14 days, and 　Master 期限表「Respondent／CFA」行（期限表；算日按 Master「算日方法」八步）

**常见错误**
- 一般 CA 判后 28 日内 motion，给 7 日通知，被拒再核 28 日。
- CA 拒绝向 CA 上诉的许可与实体上诉败诉不同。

**范文**

**【被上诉人】**

Seek variation of [拟改命令部分] by respondent’s notice under O.59 r.6 by [回应截止日], calculated from service on [上诉通知送达日]. Supply two copies to the Registrar within two days after service.

**【实体判决赴 CFA】**

Seek leave first from the Court of Appeal by [28日后], within 28 days of [CA 判决日], on seven days’ notice. Explain why “[拟提交的一般重要法律问题原句]” is of great general or public importance or why the matter otherwise ought to be considered.

**【只是拒绝赴 CA】**

The Court of Appeal’s refusal of leave to appeal to it is final under s.14AB HCO. An application to the CFA cannot reopen that refusal.




> **事实改变时**　Separate an appeal from a substantive judgment of the Court of Appeal from an attempt to reopen that court’s refusal of leave to appeal to it.

**连带考点**：A1 · B8 · F10 · I8 · M1 · M7 · Master「算日方法」
<!-- END:compiled M6 -->

### M7 上诉讼费担保

> **本块回答**：能否要求上诉人提供上诉讼费担保。向上诉庭的上诉须证明特殊情况；担保未按期提供的许可可被撤销。

**判断次序**
- 上诉到哪里？
 - 上诉庭 → 先去信要求对方提供上诉讼费担保（抄 M7-1）；对方拒绝的，依 O.59 r.10(5) 证明特殊情况，附上实际无力支付的证据和上诉讼费估算（抄 M7-R1）；整段答案见下方范文「CA」
 - 担保条件三个月内未满足 → 许可撤销，申请视为驳回（抄 M7-2）
 - 区域法院聆案官的决定上诉到内庭法官 → 不适用这项权力（抄 M7-R2）；整段答案见下方范文「区院 Master 至 Judge」
 - 终审法院 → 标准许可命令要求 14 日内为每名答辩人付 HK$400,000 入法院作担保（抄 M7-3）
- 对方只是未付判决债务 → 这与上诉讼费担保不同；暂缓执行所附的条件针对的是另一种风险（抄 M7-R3）；整段答案见下方范文「仅判债未付」

**情形区分**：CA；区院 Master 至 Judge；仅判债未付。下面范文按这些情形分段。

<!-- BEGIN:compiled M7 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 5. 暂缓执行（CO19；答题块原文，深查看该节）

**题面信号**：区院聆案官裁决后对方向法官上诉，或案件已进入 CA。

**给分句**
- M7-1　If this is an appeal to the Court of Appeal, first request security by letter.
- M7-2　If the security condition is not satisfied within three months, leave is rescinded and the application stands dismissed with costs to the respondent (PD 2.3 Schedule 1).
- M7-3　The standard CFA leave order requires the applicant, within 14 days, to pay HK$400,000 into court for each respondent as security for prosecution of the appeal and costs (PD 2.3 Schedule 1).

**后果句**
- M7-R1　If refused, prove special circumstances under O.59 r.10(5) with evidence of actual inability to pay and an estimate of appeal costs.
- M7-R2　For an ordinary appeal from a District Court Master to a Judge in Chambers that appellate power is unavailable.
- M7-R3　A condition attached to a stay of execution addresses a different risk.

**常见错误**
- 区院 Master 至 Judge in Chambers 的普通上诉不能直接引用 CA 权力。
- 区分保障上诉讼费与暂缓执行原判所需的担保。

**范文**

**【CA】**

Following the unanswered request of [申请担保函日期], seek HK$[预计上诉讼费] as security under O.59 r.10(5). [无力支付的账目] shows actual difficulty meeting the costs of the appeal and supports the special circumstances required.

**【区院 Master 至 Judge】**

The present appeal goes to [上诉法院], not the Court of Appeal. O.59 r.10(5) supplies no power on this ordinary chambers appeal.

**【仅判债未付】**

Inability to satisfy the entire judgment does not without more establish inability to pay the estimated appeal costs of HK$[预计上诉讼费].




> **事实改变时**　An inability to satisfy the judgment is not automatically proof that the appellant cannot meet the estimated costs of the appeal.

**连带考点**：D7 · J3 · J4 · M1 · M6
<!-- END:compiled M7 -->

### M8 宣判后未盖印

> **本块回答**：宣判后命令尚未盖印时发现漏判或错误怎么办。未盖印前可请原法官重新考虑；已盖印的只能上诉或按 slip rule 处理。

**判断次序**
- 法官宣判时漏判了已申请的救济（例如利息），书面命令盖印了吗？
 - 尚未盖印 → 尽快请审讯法官在命令盖印前重新考虑（抄 M8-1）；指出已陈述的权利、已在证据中的协议、期间和建议的措辞（抄 M8-2），并说明为何现在更正是合理的（抄 M8-3）；整段答案见下方范文「尚未盖印」
 - 已经盖印 → 整段答案见下方范文「已经盖印」
- 命令什么时候生效？依 O.42 r.3，通常在宣告时生效（抄 M8-5）；不要以为盖印前判决无效（抄 M8-4）
- 同时保住上诉期限：终局判决 28 日内送达上诉通知（抄 M8-6）；需要的话另行申请暂缓（抄 M8-R1）

**情形区分**：尚未盖印；已经盖印。下面范文按这些情形分段。

<!-- BEGIN:compiled M8 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 2.1 往届给分的操作顺序（CO19；答题块原文，深查看该节）

**题面信号**：法官宣判后发现漏判已请求的救济（如利息）或有明显错误，书面命令尚未盖印。

**给分句**
- M8-1　Ask the trial judge promptly to reconsider the omitted interest before the formal order is sealed (In re L).
- M8-2　Identify the pleaded entitlement, the agreement already in evidence, the period and the proposed wording.
- M8-3　Explain why correction now is justified.
- M8-4　Do not assume the award is ineffective until sealing.
- M8-5　Under O.42 r.3 it ordinarily takes effect when pronounced.
- M8-6　Except as otherwise provided, a notice of appeal from a final judgment of the Court of First Instance must be served within 28 days from the date of the judgment (O.59 r.4(1)(c)).

**后果句**
- M8-R1　Preserve the applicable appeal deadline and seek a stay separately if required.

**常见错误**
- O.42 r.3 通常从宣告日生效，尚未盖印不等于未生效。
- 另记上诉限期，申请重开本身不替代 appeal 或 stay。

**范文**

**【尚未盖印】**

Ask the trial judge promptly to revisit the omission of [遗漏的已诉救济] before sealing (In re L). Identify the pleaded claim, [对应文件编号] already in evidence, and the calculation supporting HK$[拟补金额]. Preserve the appeal deadline from [宣判日].

**【已经盖印】**

The record shows [盖印状态]. Do not assume the pre-sealing jurisdiction remains available. Identify the proper challenge. Under O.42 r.3 the order ordinarily took effect when pronounced on [宣判日].




> **事实改变时**　If the order has been sealed, do not rely on the pre-sealing jurisdiction alone. Identify the appropriate challenge and its deadline.

**连带考点**：A1
<!-- END:compiled M8 -->

### M9 许可之后的上诉程序

> **本块回答**：取得上诉许可后还有哪些程序步骤。上诉通知写明质疑部分与理由并送达受影响的人；七日内向司法常务官交齐文件。

**判断次序**
- 获准上诉以后要做什么？
 - 上诉通知要写明质疑的具体部分、理由和所求济助，送达所有直接受影响的人（抄 M9-1）；整段答案见下方范文「通知正文」
 - 送达后 7 日内，向司法常务官提交盖印命令、判决理由（如有）和两份上诉通知（抄 M9-2）；一份附缴费，一份附送达证明（抄 M9-3）
 - 排期后 4 日内通知所有已送达的人（抄 M9-4）；整段答案见下方范文「送达后」
 - 通知以外的上诉理由 → 要先取得许可（抄 M9-5）
- 程序出问题
 - 上诉人送达通知后不排期 → 被上诉人可以传票申请剔除，并要求讼费（抄 M9-6）
 - 上诉通知无效或无理 → 上诉庭可剔除（抄 M9-7）
 - 上诉人不想继续 → 上诉通常被驳回并判讼费（抄 M9-8）
- 日期怎么数看 B8

**情形区分**：通知正文；送达后。下面范文按这些情形分段。

<!-- BEGIN:compiled M9 (来源：[CO19] Civil Appeals, Leave and Stay.md 答题块，勿在此处修改) -->
**制度卡**：M 卡 · 6. 上诉庭的程序与结果（CO19；答题块原文，深查看该节）

**题面信号**：已准 leave，客户问下一步直至 hearing，或被上诉人另争理由。

**给分句**
- M9-1　Serve notice identifying the precise parts challenged, the grounds and the relief sought on everyone directly affected.
- M9-2　Within seven days after service lodge the sealed order, the reasoned decision if any and two copies of the notice with the Registrar.
- M9-3　Endorse one with the fee and the other with the certificate of service.
- M9-4　Within four days after setting down notify everyone served.
- M9-5　Obtain leave before pursuing any ground outside the notice.
- M9-6　If the appellant serves a notice of appeal but fails to set the appeal down, the respondent may apply by summons to strike it out with costs.
- M9-7　The Court of Appeal may strike out a notice of appeal which is incompetent or frivolous.
- M9-8　Where an appellant asks not to proceed, the appeal is ordinarily dismissed with costs and struck out of the list (PD 4.1 para.74).

**常见错误**
- 两份通知分别加费用及送达日证明。
- setting down 后 4 日内通知先前受送达人。
- 新理由另求许可。
- 被上诉人变更结果或增理由接 M6。

**范文**

**【通知正文】**

Appeal against [受挑战命令部分] and ask that the court [要求代替的具体命令]. State each ground precisely under O.59 r.3 and serve all directly affected parties. Leave is needed to go beyond the notice.

**【送达后】**

Following service on [通知送达日], lodge the sealed order, written reasons if any and two copies of the notice by [送后7日]. Endorse one with the fee and one with the certificate of service. Notify the parties by [setting down 后4日] after setting down under r.5.




> **事实改变时**　A notice attacking only quantum will not ordinarily permit an attack on liability without leave. Identify the exact substituted order sought.

**连带考点**：B8 · M1 · M2 · M3 · M6
<!-- END:compiled M9 -->

## 附　往届与本届口径冲突、易错选路（知识卷）

以下各行原载于往届试卷对照表，记录往届评分口径与本届讲义不同、或考生容易选错程序的地方。答题以本届口径为准。

| 对照 | 本届怎样写 | 对应 |
| --- | --- | --- |
| 押后聆讯指示中的日期规则号 | 往届 2024-01 Q3(b) 评分表把「from today 起 21 日」的依据写作 O.3 r.2(3)，「5 clear days」写作 O.3 r.2(4)。现行 RHC O.3 r.2(2) 才是「after or from a specified date」，r.2(3) 是「before a specified date」。写 O.3 r.2(2)，并说明 5 clear days 依 r.2(4)、r.2(5) 排除周六及公众假期。日期结论与评分表一致：26 January 2024、18 March 2024。 | [H10](#h10-冻结解除及判后追收) · [B8](#b8-期限计算) |
| 自然人邮寄和公司注册处 | 往届 2025-08 Q1(b) 给 6 月 20 日。按本届自然人挂号送达规则由 6 月 2 日加七日，AOS 期末为周日。登记处次日重开，确认未认收后最早 24 日入判。 | [B9](#b9-送达不当的后果) · [B3](#b3-对公司合伙海外公司与无行为能力人送达) |
| 改地址与加诉因 | 先查何时送达，再看改令状还是改 pleading。修订 SoC 后的 Defence 比较原期限及修订送达后 14 日。不要照着幻灯的简写直接减掉剩余时间。 | [C6](#c6-修改与过时效) · [C8](#c8-改令状与改认收) |
| O.19 入判警告 | r.8A(2) 明文为法院已指定或延长有关期限，或无记录律师兼无境内送达地址。不能仅因为 AOS 一栏空白就套这个例外。 | [D2](#d2-未交-defence) · [D3](#d3-撤销缺席判决) |
| Dotcon 三次换工具 | 往届 2023-07 Q5 先认责，后有 unless。先解除已触发的制裁，再求撤判。对方伪造副本的质疑还须另保 O.27 r.4 权利。 | [D9](#d9-认责失权与重新报价) · [G4](#g4-unless-order-与宽免) · [F11](#f11-争议文件真伪) |
| 两次 O.14 阻断 | 往届 2023-01 的诽谤先卡适用范围。2025-01 的瑕疵是原告诉状不完整。后者可以补正后重发传票。 | [D6](#d6-简易判决入口) · [D10](#d10-诉状本身残缺与有条件许可) |
| 文件不是同一件事 | 表列文件不等于交付全部副本。往届 Rainbow 的法律意见请求与附上的检测报告分开列。对方要求整类往来时另论必要性及范围。 | [F1](#f1-自动披露与遗失) · [F2](#f2-保密与法律特权) · [F4](#f4-特定披露) |
| Eton 的五分与十分 | 往届讲师明示失分来自绕开题末疑点。先说明风险证据不足，再说明售股后金钱仍可执行。程序、undertaking、送令和复讯留给下一问。 | [H6](#h6-mareva-冻结) · [H3](#h3-通知法院与聆讯) |
| 撤销与重新批出 | 往届 2024-01 先处理单方欠披露，再独立判断双方到庭后能否重批。问对原令如何处置，不去列无关的附带救济。 | [H4](#h4-充分披露与撤令) · [H8](#h8-令后转账与藐视) |
| 承诺数额 | 本届实录按净利润，不按营业额。10 万乘 12 个月为 120 万。28 日取自示例命令，并非每一案的强制期限。 | [H5](#h5-赔偿承诺与强化) |
| 连续提议 | 往届 2025-08 评分用各个接受期末的名义本息逐次比较。初次被告付款未触发，不妨碍原告稍后的有效要约触发 r.24。 | [I8](#i8-连续报价计算) · [I5](#i5-原告要约与平局) |
| 未成年人及清盘 | 往届 common fund 批注用于未成年人的和解。另一问清盘传闻只提示风险，须继续查集体程序是否已开始或迫在眉睫。 | [A7](#a7-未成年人和解) · [L6](#l6-境外存款与集体清偿) |
| 同一 Rainbow 案改变法院 | 往届原题由 Judge 作决定，向 CA 上诉先求 leave。本届改编由 Master 作决定，普通上诉转 Judge in Chambers。不能同时写两个结论。 | [M1](#m1-聆案官上诉) · [M2](#m2-cfi-法官与区院上诉) · [M9](#m9-许可之后的上诉程序) |
| 上诉层级 | 往届 2024-01 的区院 Master 上诉不能借用 CA 的 O.59 r.10(5) 请求担保。2025-08 两级均拒绝向 CA 上诉许可，不能改向 CFA 复争该项拒绝。 | [M7](#m7-上诉讼费担保) · [M6](#m6-被上诉人与终审法院) |

**联网核查后的口径（2026-12-16）**

以下各项已逐项核查条文、实务指示和判例，依据见口径冲突核查记录。答题按本表写。

| 问题 | 采用的口径 | 对应 |
| --- | --- | --- |
| 邮递或投信箱送达时被告在境外 | 被告须在送达时身在香港；送达时以第 7 日推定日为准，可反证；被告在港期间实际得知令状的，以得知日为送达日。寄出当时不在香港，本身不使送达无效。 | [B4](#b4-推定送达日与反证) |
| 无保留认收是否等于服从管辖 | 只有在抗辩期限内没有依 O.12 r.8(1) 或 (2) 申请、且未经许可撤回认收时，认收才视为服从管辖。 | [B7](#b7-认收送达与管辖权异议) |
| 合伙送达未用 O.81 r.3 方法 | 送达不规则，但法院可依 O.2 r.1 补救（3D-Gold v PwC）。 | [B3](#b3-对公司合伙海外公司与无行为能力人送达) · [B9](#b9-送达不当的后果) |
| 有限公司能否用 O.10 r.1(2) | 可以；与《公司条例》s.827 并行。 | [B3](#b3-对公司合伙海外公司与无行为能力人送达) |
| 第三方通知的时点 | 无须许可的条件是在送达抗辩书之前发出（O.16 r.1(2)）。 | [C4](#c4-第三方与分担) |
| 修订抗辩书后诉答关闭 | 无明文：原告在修订抗辩书送达后 14 日内送达 Reply 的，从该 Reply 起算；否则己方期限按原抗辩书的较早日期，并写明另一种算法。 | [C1](#c1-诉答期限与关闭) |
| 不规则判决 | 作为权利撤销，无须审查抗辩理由；法院保留剩余裁量权，可拒绝撤销或附加条件（Po Kwong Marble；Seres Properties [2025] HKCFI 5750）。 | [D3](#d3-撤销缺席判决) |
| 撤诉 14 日的起算 | 抗辩书送达后，不是提交后（O.21 r.2(1)）。 | [I7](#i7-撤诉与重诉) |
| 判定债项利率 | 自 2026-04-01 起年息 8.000%；讲义 8.25% 已过时。 | [L5](#l5-收款策略与竞合) |
| 不合理拒绝调解 | 可作不利讼费命令；PD 31 第 5 段两种情形除外。 | [J1](#j1-谁是真正胜方) · [G2](#g2-调解与早期和解) |
| 第三债务人与押记的绝对命令 | 属法院酌情，举证责任在债务人；仅有无力偿债不足以拒绝；呈请已提出时一般不让债权人取得优先，清盘后须已收款才可对抗清盘人。 | [L3](#l3-银行扣债) · [L4](#l4-押记与出售) · [L6](#l6-境外存款与集体清偿) |
| 上诉许可申请期限的延长 | 原审法院或上诉庭均可在期限届满前后延长（O.59 r.2B(6)）。 | [M2](#m2-cfi-法官与区院上诉) · [M5](#m5-stay-与逾期) |
| 聆案官决定的上诉分流 | 一般上诉至内庭法官；只有 O.58 r.2 所列的非中间决定上诉至上诉庭。 | [M1](#m1-聆案官上诉) |
| 区域法院上诉许可条号 | RDC O.58 r.2(4)(b)–(c)、(4A)。 | [M2](#m2-cfi-法官与区院上诉) |

**答案出现以下现象时**

| 现象 | 怎样修正 |
| --- | --- |
| 一套日期得出两种期限 | 在每个日期后标 issue、file、serve、notice received 或 order made，划出触发词后重算。 |
| 有规则但没有给客户答案 | 先写 who can do what，再解释关键事实为何满足或未满足。按题目分值决定是否展开备用路径。 |

<!-- BEGIN:past-freq（由脚本按往届对照表生成） -->
### 往届考查次数（按子题）

统计范围：2022-01 至 2026-01 共 9 届知识卷，依据 Past Papers - Coverage and Checks.md。「次」指出现过的届数；同一届在两道大题出现的，仍计 1 次，括号内注明题数。对照表按大题登记子题，归类由本层划分，数字为近似值。0 次的子题多为按本届讲义清查后补入的内容，同样可能考到。

| 子题 | 次 | 子题 | 次 | 子题 | 次 |
| --- | ---: | --- | ---: | --- | ---: |
| [A1 诉权与法院](#a1-诉权与法院) | 3（4 题） | [A2 时效与保护性令状](#a2-时效与保护性令状) | 1 | [A3 潜在损害与迟知](#a3-潜在损害与迟知) | 0 |
| [A4 人伤、死亡与未成年](#a4-人伤死亡与未成年) | 2 | [A5 诉前信与调解](#a5-诉前信与调解) | 1 | [A6 费用与诉讼资格](#a6-费用与诉讼资格) | 3 |
| [A7 未成年人和解](#a7-未成年人和解) | 1 | [B1 令状有效期与续期](#b1-令状有效期与续期) | 0 | [B2 对个人送达的方式](#b2-对个人送达的方式) | 2 |
| [B3 对公司、合伙、海外公司与无行为能力人送达](#b3-对公司合伙海外公司与无行为能力人送达) | 0 | [B4 推定送达日与反证](#b4-推定送达日与反证) | 2 | [B5 替代送达](#b5-替代送达) | 3 |
| [B6 境外送达](#b6-境外送达) | 2 | [B7 认收送达与管辖权异议](#b7-认收送达与管辖权异议) | 1 | [B8 期限计算](#b8-期限计算) | 1 |
| [B9 送达不当的后果](#b9-送达不当的后果) | 1 | [C1 诉答期限与关闭](#c1-诉答期限与关闭) | 2 | [C2 逐段回应与 Reply](#c2-逐段回应与-reply) | 1 |
| [C3 抵销与反申索](#c3-抵销与反申索) | 1 | [C4 第三方与分担](#c4-第三方与分担) | 4 | [C5 详情与剔除](#c5-详情与剔除) | 0 |
| [C6 修改与过时效](#c6-修改与过时效) | 1 | [C7 剔除与滥用](#c7-剔除与滥用) | 0 | [C8 改令状与改认收](#c8-改令状与改认收) | 1 |
| [C9 直接被告与第三方](#c9-直接被告与第三方) | 1 | [C10 第三方通知后的程序](#c10-第三方通知后的程序) | 0 | [D1 未认收与不拟抗辩](#d1-未认收与不拟抗辩) | 4 |
| [D2 未交 Defence](#d2-未交-defence) | 0 | [D3 撤销缺席判决](#d3-撤销缺席判决) | 3 | [D4 正式承认与分期](#d4-正式承认与分期) | 1 |
| [D5 承认事实直接入判](#d5-承认事实直接入判) | 0 | [D6 简易判决入口](#d6-简易判决入口) | 4 | [D7 抵御 O.14](#d7-抵御-o14) | 3 |
| [D8 中期付款](#d8-中期付款) | 0 | [D9 认责、失权与重新报价](#d9-认责失权与重新报价) | 1 | [D10 诉状本身残缺与有条件许可](#d10-诉状本身残缺与有条件许可) | 1 |
| [E1 普通传票与排期](#e1-普通传票与排期) | 0 | [E2 讼费担保](#e2-讼费担保) | 1 | [E3 命令、和解及执行措辞](#e3-命令和解及执行措辞) | 1 |
| [F0 先认文件类型（披露题入口）](#f0-先认文件类型披露题入口) | 0 | [F1 自动披露与遗失](#f1-自动披露与遗失) | 3 | [F2 保密与法律特权](#f2-保密与法律特权) | 2 |
| [F3 检视、真实性及使用](#f3-检视真实性及使用) | 3 | [F4 特定披露](#f4-特定披露) | 2 | [F5 第三方资料](#f5-第三方资料) | 0 |
| [F6 质问与不遵从](#f6-质问与不遵从) | 1 | [F7 新证人与传闻](#f7-新证人与传闻) | 3 | [F8 专家与第二意见](#f8-专家与第二意见) | 6 |
| [F9 清单不全与宣誓核实](#f9-清单不全与宣誓核实) | 0 | [F10 证人不愿作证](#f10-证人不愿作证) | 4 | [F11 争议文件真伪](#f11-争议文件真伪) | 2 |
| [F12 证人在境外](#f12-证人在境外) | 1 | [G1 诉答关闭至 CMS](#g1-诉答关闭至-cms) | 3 | [G2 调解与早期和解](#g2-调解与早期和解) | 0 |
| [G3 普通延期与里程碑](#g3-普通延期与里程碑) | 3 | [G4 Unless order 与宽免](#g4-unless-order-与宽免) | 1 | [G5 CMC 与缺席](#g5-cmc-与缺席) | 0 |
| [G6 PTR 与审讯文件](#g6-ptr-与审讯文件) | 0 | [G7 正审与缺席](#g7-正审与缺席) | 0 | [G8 把审讯控制在估时内](#g8-把审讯控制在估时内) | 3 |
| [G9 认收之后到审讯的全部步骤](#g9-认收之后到审讯的全部步骤) | 0 | [H1 禁止性临时禁令](#h1-禁止性临时禁令) | 2 | [H2 强制令与实质终局](#h2-强制令与实质终局) | 1 |
| [H3 通知、法院与聆讯](#h3-通知法院与聆讯) | 2 | [H4 充分披露与撤令](#h4-充分披露与撤令) | 2 | [H5 赔偿承诺与强化](#h5-赔偿承诺与强化) | 1 |
| [H6 Mareva 冻结](#h6-mareva-冻结) | 2 | [H7 财产权、收款公司与银行](#h7-财产权收款公司与银行) | 0 | [H8 令后转账与藐视](#h8-令后转账与藐视) | 2 |
| [H9 Search order 与保全](#h9-search-order-与保全) | 0 | [H10 冻结解除及判后追收](#h10-冻结解除及判后追收) | 0 | [H11 境外冻结与资产披露](#h11-境外冻结与资产披露) | 0 |
| [I1 和解通信](#i1-和解通信) | 0 | [I2 正式要约与付款](#i2-正式要约与付款) | 5（6 题） | [I3 接受、撤回及提款](#i3-接受撤回及提款) | 5 |
| [I4 被告付款与判决](#i4-被告付款与判决) | 3 | [I5 原告要约与平局](#i5-原告要约与平局) | 0 | [I6 Calderbank 与正式制度](#i6-calderbank-与正式制度) | 1 |
| [I7 撤诉与重诉](#i7-撤诉与重诉) | 0 | [I8 连续报价计算](#i8-连续报价计算) | 2 | [J1 谁是真正胜方](#j1-谁是真正胜方) | 0 |
| [J2 中间费用词义](#j2-中间费用词义) | 3 | [J3 讼费基础及即时评定](#j3-讼费基础及即时评定) | 1 | [J4 正式评税与复核](#j4-正式评税与复核) | 2 |
| [J5 评税要约与净额](#j5-评税要约与净额) | 1 | [J6 非当事人与律师责任](#j6-非当事人与律师责任) | 0 | [J7 费用获判、评定与支付](#j7-费用获判评定与支付) | 2 |
| [L1 判后资产与问询](#l1-判后资产与问询) | 0 | [L2 扣押动产](#l2-扣押动产) | 0 | [L3 银行扣债](#l3-银行扣债) | 0 |
| [L4 押记与出售](#l4-押记与出售) | 2 | [L5 收款策略与竞合](#l5-收款策略与竞合) | 0 | [L6 境外存款与集体清偿](#l6-境外存款与集体清偿) | 2 |
| [M1 聆案官上诉](#m1-聆案官上诉) | 1 | [M2 CFI 法官与区院上诉](#m2-cfi-法官与区院上诉) | 2 | [M3 许可、事实与裁量](#m3-许可事实与裁量) | 0 |
| [M4 新证据与新论点](#m4-新证据与新论点) | 2 | [M5 Stay 与逾期](#m5-stay-与逾期) | 1 | [M6 被上诉人与终审法院](#m6-被上诉人与终审法院) | 1 |
| [M7 上诉讼费担保](#m7-上诉讼费担保) | 2 | [M8 宣判后未盖印](#m8-宣判后未盖印) | 1 | [M9 许可之后的上诉程序](#m9-许可之后的上诉程序) | 0 |

<!-- END:past-freq -->

<!-- BEGIN:cite-legend -->
> [!info]- 引注图例
>
> | 码 | 文件 | 层级 | 学年 |
> | --- | --- | --- | --- |
> | CAP-C13A | 8010_LG13_PT_15166f19.md | 本届官方 | 2026-27 |
> | CL11M | 1. LG11 LECTURE OUTLINE (2026-2027).md | 本届讲义 | 2026-27 |
> | CL12 | LG12 - Witness Statements and Expert Reports.md | 本届官方 | 2026-27 |
> | CL13 | LG13 - Interlocutory Injunctions, Marevas, APs.md | 本届讲义 | 2026-27 |
> | CL15 | LG15 - Trial Preparation Trial Procedure.md | 本届讲义 | 2026-27 |
> | CL17 | LG17 - Costs (Substantive).pdf | 本届讲义 | 2026-27 |
> | CL18 | LG18 - Enforcement.md | 本届讲义 | 2026-27 |
> | CL19 | LG19 - Appeals.pdf | 本届讲义 | 2026-27 |
> | CL8 | LG8 Discovery Lecture Outline.md | 本届讲义 | 2026-27 |
> | CL9 | LG9 - Summary Judgment Interim Payment.md | 本届讲义 | 2026-27 |
> | CO01 | CO01 Taking Instructions, Pre-Action Conduct & Drafting LBA.md | 凝结层 | 2026-27 |
> | CO03 | CO03 Service and AOS.md | 凝结层 | 2026-27 |
> | CO04 | CO04-05-10 Pleadings, Defence, Counterclaims and Third Party Proceedings.md | 凝结层 | 2026-27 |
> | CO06 | CO06-09 Pre-Trial Judgments, Admissions and Interim Payment.md | 凝结层 | 2026-27 |
> | CO07 | CO07 Drafting Summonses, Interlocutory Applications, Orders & Security for Costs.md | 凝结层 | 2026-27 |
> | CO08 | CO08 Evidence Preparation System - Discovery Witnesses and Experts.md | 凝结层 | 2026-27 |
> | CO11 | CO11 Case Management and Trial Organisation System.md | 凝结层 | 2026-27 |
> | CO13 | CO13 Interim Relief and Risk Protection System.md | 凝结层 | 2026-27 |
> | CO14 | CO14 Settlement, Sanctioned Offers and Discontinuance.md | 凝结层 | 2026-27 |
> | CO17 | CO17 Costs, Assessment and Taxation.md | 凝结层 | 2026-27 |
> | CO18 | CO18 Judgment Enforcement and Asset Recovery.md | 凝结层 | 2026-27 |
> | CO19 | CO19 Civil Appeals, Leave and Stay.md | 凝结层 | 2026-27 |
> | D02 | 02 Document - Affidavit and Affirmation (Common Standard).md | 凝结层 | 2026-27 |
> | D04 | 04 Document - Affidavit for Substituted Service.md | 凝结层 | 2026-27 |
> | D05 | 05 Document - Affidavit for Leave to Serve out of Jurisdiction (O.11).md | 凝结层 | 2026-27 |
> | D07 | 07 Document - Affidavit to Set Aside Default Judgment.md | 凝结层 | 2026-27 |
> | D08 | 08 Document - Affirmation for Garnishee Order.md | 凝结层 | 2026-27 |
> | D09 | 09 Document - Affirmation for Charging Order.md | 凝结层 | 2026-27 |
> | DC58 | RDC O58.md | 库外法源 | 2026-27 |
> | G81 | 01 Exercise 1 - Mareva Knowledge Questions.md | 本层自拟 | 2026-27 |
> | G93 | 03 Question 3 - Six Month Timeline and Singapore Attendance.md | 本层自拟 | 2026-27 |
> | INTRO1 | 2025-2025 Civil Litigation LG Outline - Introductory Video Lecture 1.md | 本届讲义 | 2026-27 |
> | INTRO2 | 2025-2026 Civil Litigation LG Outline - Introductory Video Lecture 2.md | 本届讲义 | 2026-27 |
> | INTRO3 | 2025-2026 Civil Litigation LG Outline - Introductory Video Lecture 3.md | 本届讲义 | 2026-27 |
> | J1 | 01 Question 1 - Jocelyn Deadlines Discovery and Extension.md | 本层自拟 | 2026-27 |
> | J2 | 02 Question 2 - Kabubu Interim Injunction and Undertaking.md | 本层自拟 | 2026-27 |
> | J3 | 03 Question 3 - Mandy Third Parties Experts and Ronald.md | 本层自拟 | 2026-27 |
> | J4 | 04 Question 4 - ServerX Settlement Offers and Costs.md | 本层自拟 | 2026-27 |
> | K1 | Civil Litigation Revision Lecture - Model Answers (Final).md | 本届讲义 | 2026-27 |
> | K2 | Knowledge Review.md | 本届讲义 | 2026-27 |
> | KR | 8010_Knowledge_Review_fe53f45e.md | 本届讲义 | 2026-27 |
> | L5 | LG5 - Drafting SOC.md | 本届讲义 | 2026-27 |
> | LG1V | LG1 LECTURE OUTLINE (PT) (2026-2027).md | 本届讲义 | 2026-27 |
> | LG20 | LG20 Exam Q&A (2026-27) - 幻灯片文字提取.md | 本届讲义 | 2026-27 |
> | LG3V | LG3 - Service and Acknowledgement of Service (REV).md | 本届讲义 | 2026-27 |
> | LG6V | LG6 - Default Judgments Under O13 and O13A.md | 本届讲义 | 2026-27 |
> | LG7V | LG7 - Drafting Summonses. Interlocutory Applications, Security for Costs.md | 本届讲义 | 2026-27 |
> | M0 | 00 Master Overview & Flowcharts.md | 凝结层 | 2026-27 |
> | M1 | 01 Master Deadlines & Case Matrix.md | 凝结层 | 2026-27 |
> | O10 | RHC O10.md | 库外法源 | 2026-27 |
> | O11 | RHC O11.md | 库外法源 | 2026-27 |
> | O12 | RHC O12.md | 库外法源 | 2026-27 |
> | O14 | RHC O14.md | 库外法源 | 2026-27 |
> | O15 | RHC O15.md | 库外法源 | 2026-27 |
> | O16 | RHC O16.md | 库外法源 | 2026-27 |
> | O18 | RHC O18.md | 库外法源 | 2026-27 |
> | O19 | RHC O19.md | 库外法源 | 2026-27 |
> | O20 | RHC O20.md | 库外法源 | 2026-27 |
> | O21 | RHC O21.md | 库外法源 | 2026-27 |
> | O22 | RHC O22.md | 库外法源 | 2026-27 |
> | O23 | RHC O23.md | 库外法源 | 2026-27 |
> | O24 | RHC O24.md | 库外法源 | 2026-27 |
> | O25 | RHC O25.md | 库外法源 | 2026-27 |
> | O26 | RHC O26.md | 库外法源 | 2026-27 |
> | O27 | RHC O27.md | 库外法源 | 2026-27 |
> | O29 | RHC O29.md | 库外法源 | 2026-27 |
> | O3 | RHC O3.md | 库外法源 | 2026-27 |
> | O32 | RHC O32.md | 库外法源 | 2026-27 |
> | O38 | RHC O38.md | 库外法源 | 2026-27 |
> | O42 | RHC O42.md | 库外法源 | 2026-27 |
> | O46 | RHC O46.md | 库外法源 | 2026-27 |
> | O47 | RHC O47.md | 库外法源 | 2026-27 |
> | O48 | RHC O48.md | 库外法源 | 2026-27 |
> | O49 | RHC O49.md | 库外法源 | 2026-27 |
> | O49B | RHC O49B.md | 库外法源 | 2026-27 |
> | O50 | RHC O50.md | 库外法源 | 2026-27 |
> | O58 | RHC O58.md | 库外法源 | 2026-27 |
> | O59 | RHC O59.md | 库外法源 | 2026-27 |
> | O62 | RHC O62.md | 库外法源 | 2026-27 |
> | O62A | RHC O62A.md | 库外法源 | 2026-27 |
> | O65 | RHC O65.md | 库外法源 | 2026-27 |
> | O80 | RHC O80.md | 库外法源 | 2026-27 |
> | OLD-BANK | Question Bank.md | 往届学生稿 | 往届 |
> | OLD-INTRO | 2025-2026 Civil Litigation LG Outline - Introductory Video Lecture 2.md | 往届官方 | 2025-26 |
> | OLD-K22 | 8010_LECTURE_FT_05bd19ac.md | 往届官方 | 2021-22 |
> | OLD-K24J | 8010_LECTURE_PT_afad3813.md | 往届官方 | 2023-24 |
> | OLD-K25 | 1. Knowledge Paper (Aug 2025).pdf | 往届官方 | 2024-25 |
> | OLD-K25C | 8010_LECTURE_PT_2813cb4f.md | 往届官方 | 2024-25 |
> | OLD-L13 | LG13 Interlocutory Injunctions_ Ex parte Injunctions, Marevas and Anton Pillar Orders.md | 往届学生稿 | 往届 |
> | OLD-M23-01 | 3. Knowledge Exam Mark Sheet (Jan 2023).pdf | 往届官方 | 2022-23 |
> | OLD-M23-07 | 5. Knowledge Exam Mark Sheet (July 2023).pdf | 往届官方 | 2022-23 |
> | OLD-M24-01 | 7. Knowledge Exam Mark Sheet (Jan 2024).pdf | 往届官方 | 2023-24 |
> | OLD-M24-07 | 5. 2024 JULY - Review PPT.pdf | 往届官方 | 2023-24 |
> | OLD-M25-01 | 12. PCLL Civil Litigation - Knowledge Examination Scoresheets - Jan 2025 (final).pdf | 往届官方 | 2024-25 |
> | OLD-R25 | 14.1 Aug 2025 Answer Scoresheet_01.md | 往届官方 | 2024-25 |
> | P2 | Civil Litigation Revision Lecture - Practice Questions (Set 2).md | 本届官方 | 2026-27 |
> | PP22CAP | 8010_LECTURE_FT_05bd19ac.md（2022-01 Knowledge Exam Review 字幕） | 往届官方 | 2021-22 |
> | R6 | LG6 - Reference Material.md | 本届讲义 | 2026-27 |
> | REV24 | 8010_LECTURE_PT_7c9eb07f.md（2024-01 Knowledge Exam Review 字幕） | 往届官方 | 2023-24 |
> | SBO11 | LG16 Basic Structure of O11 Affidavit (Jules Ostin).pdf | 本届讲义 | 2026-27 |
> | WAK | EX02-K Knowledge - Written Answers.md | 凝结层 | 2026-27 |
> | OLD-JAN | 13. PCLL Civil Litigation - Knowledge Examination (with amendments made at exam).pdf | 往届官方 | 2024-25 |
> | OLD-K23 | 8010_LECTURE_PT_e1f31eec.md | 往届官方 | 2022-23 |
> | OLD-K24 | 8010_LECTURE_PT_7c9eb07f.md | 往届官方 | 2023-24 |
> | TLG13 | CL LG13 2026-2027 2-4.md | 本届官方 | 2026-27 |
> | TLG11 | 1. LG11 LECTURE OUTLINE (2026-2027).md.md) | 本届官方 | 2026-27 |
> | RDC58 | RDC O58.md | 库外法源 | 2026-27 |
> | PPC | Past Papers - Coverage and Checks.md | 凝结层 | 2026-27 |
> | CL13S1 | 本届课堂幻灯·CL LG13 1-4（O.29 interlocutory injunction 程序） | 本届讲义 | 2026-27 |
> | OLD-SET3L13 | 往届学生稿·Set 3「LG13 Interlocutory Injunctions: Ex parte Injunctions, Marevas and Anton Pillar Orders」（877 行·非官方） | 往届学生稿 | 2025-26 |
> | CL13AX | 本届 LG13 AP Annex 1.pdf（《Commercial Litigation in Hong Kong: A Practical Guide》第 4 章 Anton Piller Orders, Delivery Up of Goods & Search Orders，Norman Hui & Philips Wong 撰，59 页；引注按 PDF 页序 p.N＋章节号 4.0xx） | 本届讲义 | 2026-27 |
> | CAP-C13B | 8010_LG13_PT_52dc6e2a.md/8010_LG13_PT_52dc6e2a.md) | 本届讲义 | 2026-27 |
> | CAP-C13C | 8010_LG13_PT_f10c1a36.md/8010_LG13_PT_f10c1a36.md) | 本届讲义 | 2026-27 |
> | CL13S3 | 本届课堂幻灯·CL LG13 3-4（PD 11.2 与 Mareva） | 本届讲义 | 2026-27 |
> | CAP-C13D | 8010_LG13_PT_296f2068.md/8010_LG13_PT_296f2068.md) | 本届讲义 | 2026-27 |
> | CL13AX2 | AP Annex 2 update（8页更新表）.pdf) | 本届讲义 | 2026-27 |
> | R3 | RHC O3.md | 库外法源 | 2026-27 |
> | R10 | RDC O10 | 库外法源 | 2026-27 | 区院规则一手文本再刊；整合2025-03-28 |
> | R18 | RHC O18.md | 库外法源 | 2026-27 |
> | R20 | RHC O20再刊本（整合日期2025-10-01） | 库外法源 | 2026-27 |
> | R19 | RHC O19.md | 库外法源 | 2026-27 |
> | R32 | RHC O32再刊本 | 库外法源 | 2026-27 |
> | R27 | RHC O27.md | 库外法源 | 2026-27 |
> | R24 | RHC O24.md | 库外法源 | 2026-27 |
> | R25 | RHC O25.md | 库外法源 | 2026-27 |
> | R21 | RHC O21.md | 库外法源 | 2026-27 | 高院规则第 21 目：撤回与终止诉讼时限、许可与费用 |
> | R62 | RHC O62.md | 库外法源 | 2026-27 | 高院规则第 62 目：费用裁量权、基准、简易评定、浪费费用令及评税时钟 |
> | R58 | RHC O58.md | 库外法源 | 2026-27 |
> | R59 | RHC O59.md | 库外法源 | 2026-27 |
> | TINT2 | 2025-2026 Civil Litigation LG Outline - Introductory Video Lecture 2.md | 本届官方 | 2026-27 |
> | R11 | RHC O11.md | 库外法源 | 2026-27 |
> | CL14 | 1. LG14 - O22, Settlement and Discontinuance etc.docx | 本届讲义 | 2026-27 | 本届主讲义（2026-27新编）；docx 无页码，按段落顺序编号引“第N段”（文字抽取计数） |
> | CV14-OSL | 02 Or Siu Lung v Fu Hong Home for the Elderly.md（判词核读笔记） | 库外法源 | 2026-27 | 判例框事实、裁判、理由 |
> | R22 | RHC O22.md | 库外法源 | 2026-27 | 高院规则第 22 目：制裁性要约与入庭付款完整条文与后果 |
> | CV-HY | 09 Ho King-yim v Lau King-mo.md（判词核读笔记） | 库外法源 | 2026-27 |
> | MS24 | 7. Knowledge Exam Mark Sheet (Jan 2024).pdf.pdf) | 往届官方 | 2024-01 |
> | CV-CT | 10 Chan Ting Wai William v Lam Sai Pak.md（判词核读笔记） | 库外法源 | 2026-27 |
> | CAP-C7 | PCLL8010 LG7 PT | 本届讲义 | 2026-27 |
> | LG7B2 | 本届课堂幻灯·CL LG7 B 2-2（s.905、Akai 上诉庭、担保金额与 stifling·177 行） | 本届讲义 | 2026-27 |
> | LG7B1 | 本届课堂幻灯·CL LG7 B 1-2（O.23：Henrik Andersen、Vianini、Tronic 等·179 行） | 本届讲义 | 2026-27 |
> | OLD-MK | 往届 Civ Lit MARKING | 往届官方 | 2024-25 |
> | R15 | RHC O15.md | 库外法源 | 2026-27 |
> | AN10 | ＊NEW LG10 Additional Notes.md（本届补充讲义；docx 转本；标题误写“for LG6”） | 本届讲义 | 2026-27 |
> | PAN25K | 2025-01 Knowledge review captions | 往届官方 | 2024-25 |
> | CL10 | LG10 抗辩反申索及第三方（99 镜像；本届 2026 授课日期、内页仍写 2025-2026；2026-10-10 自 Supplement 图例并入） | 本届讲义 | 2026-27 |
> | R16 | RHC O16.md | 库外法源 | 2026-27 |
> | CAP-C6 | PCLL8010 LG6 PT | 本届讲义 | 2026-27 |
> | LG6R | LG6 - Reference Material（本届官方·RHC O.13／O.13A／O.19 原文＋Appendix A 表格·916 行） | 本届官方 | 2026-27 |
> | R26 | RHC O26.md | 库外法源 | 2026-27 |
> | R38 | RHC O38.md | 库外法源 | 2026-27 |
> | CAP-C18 | 8010_PT_625fb424.md（LG18 PT字幕，2026-11-16，ASR未人工校对） | 本届讲义 | 2026-27 |
> | SG9REC | 8010_SG09_Otter_Transcript_Combined.md（SG09 课堂转录） | 本届讲义 | 2026-27 |
> | LG4V | LG4 - Pleadings（本届讲义·699 行·L16 自署 2026-2027） | 本届讲义 | 2026-27 |
> | CL12R | LG12 Reference Material（RHC O.38 条文附载，Version date 1.10.2025，455 行） | 本届讲义 | 2026-27 |
> | CV14-CEP | 05 CEP v Wuxi Jiacheng Solar Energy.md（判词核读笔记） | 库外法源 | 2026-27 | 判例框事实、裁判、理由 |
> | PP24MS | 2024-01 Knowledge Exam Mark Sheet | 往届官方 | 2024-01 | Q5(c) 逾期接受的日期与常见错误 |
> | SG10Q4 | SG10 Question 4 学习稿（含已审计黄色块） | 本届官方 | 2026-27 | 金钱要约须付款入庭、判后致函、非金钱条款 |
> | CAP-C14 | LG14 PT 2026-10-30 实录字幕 | 本届讲义 | 2026-27 | 本届 PT 实录字幕（1296 条），课堂口径、评税尺度警告与判词结论 |
> | PP23MS | 2023-01 Knowledge Exam Mark Sheet | 往届官方 | 2023-01 | Q2(a) 两条备选与常见错误 |
> | PPT14 | LG14- PPT.pptx | 本届讲义 | 2026-27 | 本届 PPT 49 张；按 Slide 引 |
> | PP23CAP | 2023-01 知识卷讲评字幕 | 往届官方 | 2023-01 | 不肯付讼费时改用 Calderbank |
> | CV14-CTM | 03 Choi Tak Man v Chan Yuk Lan Didi.md（判词核读笔记） | 库外法源 | 2026-27 | 判例框事实、裁判、理由 |
> | CAP-C17 | LG17 PT 2026-11-09 实录字幕 | 本届讲义 | 2026-27 | 1049 条本届实录字幕，五参数分解、非随胜负例外、Certificate for counsel 口径及 Wasted Costs 案例 |
> | R12 | RHC O12.md | 库外法源 | 2026-27 |
> | LG6S | LG6- Admissions DJ（本届课堂幻灯 md 转本·413 行·55 张） | 本届讲义 | 2026-27 |
> | MKNOTE | Civ Lit MARKING 往届评分模板 | 往届官方 | 2025-26 |
> | SG6Q2 | SG06 Q2 Sam（黄色块为已审计录音补充；同文件英文答案稿只作冲突登记） | 本届讲义 | 2026-27 |
> | CO16 | CO16 | 凝结层 | 2026-27 |
> | MKG | Civ Lit MARKING.md（往届评分模板） | 往届学生稿 | 往届 |
> | MS23 | 3. Knowledge Exam Mark Sheet (Jan 2023).pdf | 往届官方 | 2023-01 |
> | PP2301S | 3. Knowledge Exam Mark Sheet (Jan 2023).pdf（按 PDF 页引） | 往届官方 | 2022-23 |
> | CV19-KN | 03 KNM v HTF.md（判词核读笔记） | 库外法源 | 2026-27 |
> | LG6QA2 | (NEW!) LG6 - Additional Notes（本届讲义文件夹副本，与 Moodle 镜像版略有差异）%20LG6%20-%20Additional%20Notes.md) | 本届官方 | 2026-27 |
> | CL9S1 | 本届课堂幻灯·CL LG9 1-2（O.14 上半：范围、步骤、迟延） | 本届讲义 | 2026-27 |
> | LG11U | 1. Updated LG11 LECTURE OUTLINE (2026-2027)（md 转本）.md) | 本届讲义 | 2026-27 |
> | LG14MD | 1. LG14 - O22, Settlement and Discontinuance etc（本届 Word 讲义 md 转本·pandoc·653 行） | 本届讲义 | 2026-27 |
> | LG19MD | LG19 - Appeals（本届 Word 讲义 md 转本·pandoc·1021 行） | 本届讲义 | 2026-27 |
> | CL12B | LG12 - Witness Statements and Expert Reports（本届讲义文件夹副本，246 行；与 CL12 镜像版行号相差约 2 行） | 本届讲义 | 2026-27 |
> | LG3A | LG3 Additional Information after Lecture（本届课后补充 Matter 1—5） | 本届官方 | 2026-27 |
> | TLG4 | LG4 Lecture Outline .md | 本届官方 | 2026-27 |
> | SG5LG10 | LG10 - Drafting DCC and Third Party Procedure.md | 本届讲义 | 2026-27 |
> | LG17MD | LG17 - Costs (Substantive)（本届 Word 讲义 md 转本·pandoc·1136 行）/LG17%20-%20Costs%20(Substantive)（md%20转本）.md) | 本届讲义 | 2026-27 |
> | CFR | Civil Litigation 口径冲突核查记录（2026-12-16·判例与法例原文摘录） | 库外法源 | 2026-27 |
> | RO12 | RHC O12.md | 库外法源 | 2026-27 |
> | REV47 | 8010_LECTURE_PT_afad3813.md（2024-07 知识卷讲评字幕） | 往届官方 | 2024-07 |
> | LG3R | LG3 Reference Material（RHC O.3/O.10/O.11/O.12/O.65/O.80/O.81 与 Cap.1 s.8、s.71、HCO s.31、CO s.827 原文） | 本届官方 | 2026-27 |
> | DCOJ | District Court Ordinance ss.32–44 摘录（2024-08-18） | 库外法源 | 2026-27 |
> | INTRO1P | Intro1 PPTX原件（Slide 5、7 已核） | 本届官方 | 2026-27 |
> | SCTO | Small Claims Tribunal Ordinance s.5、s.19、Schedule 摘录（2025-03-28） | 库外法源 | 2026-27 |
> | INTRO2C | Intro2 字幕 8010_LECTURE_PT_ce49ee55.md（ASR） | 本届讲义 | 2026-27 |
> | LAO | Legal Aid Ordinance (Cap. 91) 摘录（HKLII 整合版 2026-12-04） | 库外法源 | 2026-27 |
> | R52 | RHC O52.md | 库外法源 | 2026-27 |
> | R51 | RHC O51.md | 库外法源 | 2026-27 |
> | R45 | RHC O45.md | 库外法源 | 2026-27 |
> | OPV | 遗漏知识点核验记录 README（判例核验表） | 本层自拟 | 2026-27 |
<!-- END:cite-legend -->
