# <a name="strategy-is-criteria"></a>![Strategy Is Criteria](docs/images/logo.svg)

[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh-CN.md) | [Español](README.es.md) | [Français](README.fr.md)

把业务问题和数据交给 Strategy Is Criteria，就能得到**给主管的 1 页报告**或**给管理层的 5 页 PowerPoint（PPT）**，不用自己选分析框架。

![同一个广告预算问题可以写成一页报告，也可以做成五页幻灯片。两种格式都建议先核实 10 笔待确认的付款，再决定是否增加预算。](docs/images/report-or-slides.zh-CN.svg)

**营销团队的提问（虚构案例）**　[设置好智能体](#支持的智能体)后，新建对话，粘贴下面的问题。

```text
请用 Strategy Is Criteria 分析。
我们营销团队下个月要不要
增加广告预算？

本次广告支出为 300 万韩元。
只有每位新增付费客户的广告成本
不超过 5 万韩元，才增加预算。
已确认这次广告带来了
50 位首次付费的客户，
另有 10 位还需核实。
我们最迟周五会核对付款记录。

请现在写一份给主管的 1 页报告。
```

**报告节选**

![报告截图：已确认 50 位首次付费客户，人均广告成本 6 万韩元；若达到 60 位，则为 5 万韩元。](docs/images/outputs/report.zh-CN.png)

<details>
<summary>阅读报告文字版</summary>

> **暂缓增加预算，核实首次付费人数后再决定**

按已确认的 50 人计算，人均广告成本为 300 万 ÷ 50 = **6 万韩元**。只有另外 10 人全部核实为首次付费客户，才能达到预算标准：300 万 ÷ 60 = **5 万韩元**。

**下一步**：最迟周五逐一核对这 10 人的付款记录。

</details>

**管理层 PPT，第 4 页（共 5 页）**

在同一段对话中继续提问：

```text
请把报告改成给管理层的 5 页 PPT。
保留结论和数据，先给我看每页标题。
```

![第 4 页：若 10 人中只有 9 人首次付费，人均成本约为 50,847 韩元，超过 5 万韩元的上限。](docs/images/outputs/slide-4.zh-CN.png)

<details>
<summary>查看全部 5 页标题</summary>

1. **暂缓增加预算，核实首次付费人数后再决定**
2. 增加预算的条件：每位新增付费客户的广告成本不超过 5 万韩元
3. 目前确认 50 人首次付费，人均广告成本为 6 万韩元
4. 只要有一人不是首次付费，人均广告成本就会超标
5. 最迟周五核对这 10 人的付款记录

</details>

只想要 PPT？把第一段提问的最后一句改成“请现在写出给管理层的 5 页完整 PPT”。

默认情况下，智能体先提供 5–7 页的提纲，等你确认后再写出每页的标题、要点和来源。如果工具支持生成 PowerPoint 文件，你会收到 `.pptx` 文件；否则会收到逐页文稿。 具体版式因工具而异。

[安装技能](docs/installation.md) · [试用示例](#快速开始) · [看看建议为何改变](#为什么暂缓进入新市场) · [更多示例](#更多示例) · [查找你的智能体](#支持的智能体) · [关于本书](#关于本书)

安装指南、完整案例和参考文档均为英文。

## 开始之前

先按[你所用智能体的说明](#支持的智能体)完成设置，再告诉它你要在哪些方案中做选择、最迟何时决定，以及已经核实了哪些事实。

**提交审批时，** 先说明谁来读，把硬性条件和择优标准分开。例如：“给采购经理写三行。在能于 10 个自然日内送达的供应商中，选择含运费总价最低的一家。”列出两家的报价和交货时间，注明哪些已确认、哪些只是预估。

**如果只给了结论，** 可以在同一对话中追问：“为什么排除报价更低的那家？什么条件改变后可以重新考虑它？请指出一份需要核对的资料。”

## 技能如何选择分析框架？

先看**哪些信息会改变决定**。技能从 100 个框架中挑出适合当前问题、现有资料足以支持的方法。如果两种方法得出的信息相同，只用一种。

![用假设树检验合作伙伴能否按时启动销售。用户要求确认能在 28 天内启动。A 需要 45 天，B 预计需要 30 天，因此建议暂缓试点。](docs/images/framework-choice.zh-CN.svg)

**为什么用假设树？** 只知道哪家更快还不够，关键是有没有一家能在期限内启动销售。

图中是三种可选的方法，不是必须依次完成的步骤。每次回复最多使用三个框架。判断标准不明确或证据不足时，先说明需要核实什么，不给方案打分。

## 快速开始

新建对话，试试下面这个虚构案例。在 Codex 中，可以在问题前输入 `$strategy-is-criteria`。

> 请用 Strategy Is Criteria 帮我分析。四家客户签了采购意向书，但还没有一家承诺付费。我们有六周时间验证新市场的需求，得通过合作伙伴销售。现在就该全面上市吗？请根据现有信息先给个判断。

![6 月 30 日，四家客户签了采购意向书，承诺付费的客户为零。建议暂缓全面上市，先请合作伙伴确认最早什么时候能开始小范围试点。](docs/images/decision-flow.zh-CN.svg)

加上“请根据现有信息先给个判断”，你会先得到初步建议。省略这句话，智能体可能会先追问缺少的信息。

## 为什么暂缓进入新市场

两周后，在同一段对话里补充新情况。

> 今天是 7 月 14 日，两家客户撤回了意向书。只有合作伙伴确认能在 28 天内启动销售，我们才能继续。合作伙伴 A 需要 45 天，B 预计需要 30 天。还要做试点吗？请根据现有信息先给个判断。

![7 月 14 日，建议暂缓试点。合作伙伴 A 比期限晚 17 天，合作伙伴 B 即使按预计时间启动，也要晚 2 天。](docs/images/harborlight.zh-CN.svg)

只有合作伙伴确认能在期限内启动销售，才值得重新考虑试点。[查看完整的 Harborlight 案例](docs/use-case-market-entry.md)

## 如何接着用

有了新消息，就在原对话里说明哪些情况变了、消息从哪里来，再问原来的建议是否还适用。如果只是要给同事汇报，可以直接把上次的回答转成幻灯片，保留原有结论、数据和方案排序。

## 选择书面报告或幻灯片

![一页报告和一张幻灯片展示相同的柱状图和判断标准线。](docs/images/report-and-slides.webp)

没指定格式时，智能体只会询问一次，并推荐书面报告。如果你只说“请现在回答”，智能体会直接写一页书面报告。要转换格式，可以说：“请把报告改成幻灯片，保留原来的数字、来源和建议。”

建议分为**推进、暂缓、停止**。未核实的数字会标为“[待核实]”。缺少数据不代表方案不可行。

[输出格式说明](references/output-formats.md)

## 更多示例

以下案例均为虚构。点击问题查看示例。

<details>
<summary>投资前调研：公司营收增长了 20%，扣除第一大客户的销售额后还有增长吗？</summary>

> 投资前，我想先看看海岬科技这家上市公司是否值得进一步研究。请对比 2024 年和 2025 年的公开年报。合并营收从 1000 亿韩元增至 1200 亿韩元，对同一家第一大客户的销售额从 200 亿韩元增至 400 亿韩元。只有其他客户的销售额合计也增长，我才会继续研究。请注明年报披露日期和数据所在的表格，无法核实的地方请标明。

**示例回答：暂不满足继续研究的条件。** 按你提供的数据，其他客户的销售额两年都是 800 亿韩元。新增的 200 亿韩元全部来自第一大客户。这项判断只涉及是否继续研究，不构成买卖建议。

| 营收（亿韩元） | 2024 年 | 2025 年 | 增减额 |
|---|---:|---:|---:|
| 合计 | 1000 | 1200 | +200 |
| 第一大客户 | 200 | 400 | +200 |
| 其他客户 | 800 | 800 | 0 |

目前没有年报原文，无法核实披露日期和表格。请先对照两份年报中有关主要客户的附注，确认第一大客户是同一家，且两年的统计口径一致。

**分析方法** · 议题树（F089）把营收分成第一大客户和其他客户两部分，分别看增长来自哪里。

**还没有具体数据？** 附上两年的公开年报或链接，试试这样问：

> 请从[公司名称]的两份年报中找出合并营收和对第一大客户的销售额，按年份对比。如果无法确认两年的第一大客户是同一家，请说明还缺哪些信息，不要假定是同一家。

</details>

<details>
<summary>第二家咖啡店每天卖 90 杯，每月还差多少钱才能保本？</summary>

> 我想开第二家咖啡店，预计每天卖 90 杯，每月营业 25 天。每杯售价 5000 韩元，供应商确认每杯原料和包装合计 2500 韩元。每月固定成本为 600 万韩元。每月还差多少钱才能保本？请直接回答。

**每月还差 37.5 万韩元。** 扣除原料和包装费后，每杯还剩 2500 韩元。每天卖 90 杯，每月营业 25 天，就有 562.5 万韩元可以用来支付每月 600 万韩元的固定成本。

**分析方法** · 按供应商确认的价格，用盈亏平衡分析（F077）算出每天要卖 96 杯才能保本。每天少卖 6 杯，所以每月还差 6 × 2500 × 25 = 375000 韩元。

</details>

<details>
<summary>报价低的供应商交货慢，该选哪家？</summary>

> 两家供应商的供货范围相同，都给出了正式报价。A 总价 900 万韩元，14 天交货。B 总价 1000 万韩元，8 天交货。我们要求 10 个自然日内交货，在满足交期的供应商里选总价最低的。该选哪家？

**示例回答：选 B。** 只有 B 能在 10 个自然日内交货。A 虽然便宜 100 万韩元，但比规定的交货期限晚了 4 天。

请向 A 确认能否维持原价并在 10 个自然日内交货。如果能，再考虑改选 A。

**分析方法** · 决策矩阵（F097）先用同一交货期限筛选供应商，再比较符合要求的报价。

</details>

## 支持的智能体

[下载 ZIP 压缩包](https://github.com/strategycriteria-ai/strategy_criteria/archive/refs/heads/main.zip)，无需登录 GitHub。解压后，将文件夹 `strategy_criteria-main` 重命名为 `strategy-is-criteria`。

**按你用的工具选一种安装方式**

- [Claude](docs/installation.md#claude-hosted) · 将改名后的文件夹重新压缩为 ZIP，通过 **Plugins → Add → Upload plugin** 上传。
- [Cursor](docs/installation.md#cursor) · 将 `strategy-is-criteria` 文件夹放入项目的 `.cursor/skills/` 目录。
- [ChatGPT](docs/installation.md#chatgpt) · 如果已启用技能上传功能，依次选择 **Plugins → Skills → Add → Upload**。

**使用 Grok Bot 或 Muse（Meta）？** 无需在本地安装，直接在对话中上传 `strategy-is-criteria.txt` 即可。如果你手头只有 ZIP 压缩包，先解压，再用解压后的文件夹[制作附件](docs/installation.md#chat-file)。

> 请用附件中的 Strategy Is Criteria 回答这个问题：[你的问题]。如果无法读取相关框架，请告诉我缺少哪些内容。

**已有 ZIP 压缩包？** 请先查看[如何从 ZIP 安装](docs/installation.md#install-from-a-zip)，再按[对应智能体的安装指南](docs/installation.md#platform-setup)操作。

<details>
<summary>在 macOS 或 Linux 上用 Git 安装</summary>

运行一次以下命令即可。Windows 用户请参阅 [PowerShell 安装指南](docs/installation.md#shared-checkout)。

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/strategycriteria-ai/strategy_criteria.git ~/.agents/skills/strategy-is-criteria
test -f ~/.agents/skills/strategy-is-criteria/SKILL.md
```

</details>

**请勿在提问中透露敏感信息。** 先对个人信息做匿名处理，敏感数字可用区间表示。请勿输入商业秘密、未公开的财务信息或合同原文。

| 智能体 | [如何开始使用](docs/installation.md) |
|---|---|
| Claude Code | [`/strategy-is-criteria`](docs/installation.md#claude-code) |
| Claude hosted | 启用[已上传的技能](docs/installation.md#claude-hosted)，然后提问。 |
| ChatGPT | 如果工作区允许，请在[技能页面上传](docs/installation.md#chatgpt)。 |
| Codex | [`$strategy-is-criteria`](docs/installation.md#codex) |
| Cursor | 请 Agent 使用 [`strategy-is-criteria`](docs/installation.md#cursor)。 |
| Gemini CLI | 先运行 [`/skills list`](docs/installation.md#gemini-cli)，再按名称调用。 |
| OpenClaw | [`/skill strategy-is-criteria`](docs/installation.md#openclaw) |
| OpenCode | 请使用 [`strategy-is-criteria`](docs/installation.md#opencode)。 |
| Hermes Agent | [`/strategy-is-criteria`](docs/installation.md#hermes-agent) |
| Grok Bot | [在对话中上传附件](docs/installation.md#grok-bot)。试用后，可以让 Grok Bot 把这套流程保存为名为 `strategy-is-criteria` 的私有技能。 |
| Muse | [在对话中上传附件](docs/installation.md#muse)，直接提问。无需安装技能。 |

OpenClaw · `openclaw skills check` · [自定义 `OPENCLAW_STATE_DIR`](docs/installation.md#openclaw)

## 关于本书

Strategy Is Criteria 采用的 100 种分析方法来自 Joonmo Park 和 Eungang Choi 合著的韩文书《CRITERIA: 비즈니스 판단의 기준》（书名意为“商业判断的标准”）。无需购买本书即可使用这项技能。

以[广告预算案例](#strategy-is-criteria)为例，把问题换个问法：要让每位新增付费客户的广告成本不超过 5 万韩元，至少得有多少人首次付费？答案是 60 人。已确认 50 人，所以剩下 10 人中哪怕有 1 人不符合条件，也达不到标准。

## 六个决策阶段与六类分析框架

你可以只处理一个具体步骤，例如比较两家供应商，也可以分几轮对话完成整个决策过程。如果想稍后继续，请先让智能体生成一份简短的决策记录 `strategy_state`。下次把它和新资料一起发给智能体即可。

<details>
<summary>技能如何使用 100 个框架</summary>

决策过程分为六步。先明确问题、核实证据、找出限制条件，再比较方案、核算数字，最后确定批准条件。

[100 个框架](references/tool-index.md)按主题分为六类。每个框架都有一张说明卡，介绍适用场景和用法。每次回复最多使用三个框架。

| 类别 | 卡片编号 |
|---|---|
| 外部环境与行业 | [F001–F015](references/domain-1-external-industry.md) |
| 客户与市场 | [F016–F035](references/domain-2-customer-market.md) |
| 能力与运营 | [F036–F055](references/domain-3-capability-operations.md) |
| 组织与变革 | [F056–F070](references/domain-4-organization-change.md) |
| 财务与投资 | [F071–F085](references/domain-5-finance-investment.md) |
| 问题解决与决策 | [F086–F100](references/domain-6-problem-decision.md) |

</details>

## 延伸阅读

- [信息不全时如何分析](references/lay-path.md) · [完整运行说明及决策记录的篇幅限制（有界状态约定）](SKILL.md)
- [维护与测试](docs/maintaining.md)

<details>
<summary>资料来源、署名与案例原文</summary>

分析框架来自 `criteria-business-judgment-frameworks-100-v2.55.pdf`。仓库中不含原版 PDF。

- Page count: 288
- `PDF viewer page = printed footer + 2`
- SHA-256 `ed3d001b685b1fb05f2c7878b0ea83f15ea0aaf8fb6f08fd494a33908289eb59`

评估使用了 NVIDIA 的 [Nemotron-Personas-Korea](https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea) 和 [Nemotron-Personas-USA](https://huggingface.co/datasets/nvidia/Nemotron-Personas-USA) 中的虚构人物资料，遵循 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可协议。数据由 NVIDIA 单独提供。

以下两行摘自 Harborlight 首次评估的英文示例，分别列出了首选方案和改为暂缓的条件。

```text
Preferred: bounded pilot within the approved limit.
Reversal threshold: prefer hold if no confirmed activation path fits the six-week limit.
```

</details>

## 许可证

Copyright (c) 2026 Joonmo Park, Eungang Choi

本项目的原创技能文件、分析框架指南、代码、文档和图表采用 [MIT](LICENSE) 许可证。你可以将这些内容用于商业用途，也可以修改、再分发或出售。所有副本或实质性部分都必须保留版权声明和许可声明。

本书（包括书稿、PDF、封面和版式设计）不适用 MIT 许可证，版权所有者保留对本书的一切权利。详见[图书版权与第三方致谢](NOTICE)。
