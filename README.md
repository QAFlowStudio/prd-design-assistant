# 需求文档设计助手

**面向 AI 产研协作的产品/业务需求文档 Skill。**

根据需求文档、调研资料、会议纪要、访谈记录、草稿或明确的口头需求，独立判断需求复杂度与调研深度，选择最小充分模板，输出 Markdown 或飞书文档适配稿。

核心原则：**小需求小文档，大需求才展开；资料多不等于需求复杂；AI 能理解业务，人能快速审核，但不把 PRD 写成 SDD。**

## 能力概览

- 输入识别：已有文档、调研材料、草稿、口头需求、需求变更。
- 双轴决策：需求复杂度 L0–L3 与调研深度 R0–R2 独立判断。
- 模板路由：按业务复杂度选择四套内置模板。
- 来源与事实管理：区分 CONFIRMED、UNKNOWN、CONFLICT、PROPOSED、OUT_OF_SCOPE。
- AI 产研协作：提供前端、后端、测试 Agent 所需的业务理解线索。
- 双格式输出：Markdown 原生稿、飞书文档适配稿。
- 质量门禁：检查正确性、完整性、一致性、可验证性、模板适配和格式一致性。

## 一、需求复杂度决策（L0–L3）

六个维度各 0–2 分：范围与功能、用户与角色、流程与状态、规则与数据、依赖与协作、业务风险。

| 级别 | 分数 | 适用范围 | 模板 |
|---|---:|---|---|
| L0 微小 | 0–2 | 单点、低风险、无新增业务规则 | [micro-change.md](templates/micro-change.md) |
| L1 小型 | 3–5 | 单一功能/模块，少量规则和场景 | [small-feature.md](templates/small-feature.md) |
| L2 中型 | 6–8 | 多场景、多规则或明显跨模块影响 | [standard-requirement.md](templates/standard-requirement.md) |
| L3 大型 | 9–12 | 多模块/系统、复杂流程、多角色或广泛影响 | [complex-initiative.md](templates/complex-initiative.md) |

**风险优先于分数。** 资金、计费、结算、库存关键结果，权限/隐私/安全/合规，核心状态/不可逆操作/数据一致性，外部系统或多团队关键依赖，重大规则冲突，至少升到 L2；多个高风险因素或影响广泛时升到 L3。

资料多、文字长、参会人数多、前后端测试共同参与、输出双格式，本身不构成升级理由。

## 二、调研深度决策（R0–R2）

调研深度独立于需求级别：

| 深度 | 适用条件 | 调研范围 |
|---|---|---|
| R0 轻量核对 | 目标清楚、低风险、材料充分 | 目标、变更点、影响对象、验收 |
| R1 定向补充 | 少量关键缺口或歧义 | 仅补充缺失规则、角色、流程或数据语义 |
| R2 跨域调研 | 多模块/系统、高风险或关键依赖 | 上下游、权限、状态、异常、外部依赖和冲突 |

L0/L1 也可能需要 R1/R2，但不因此自动写成大型 PRD；高风险内容用精简方式明确呈现。不会机械要求每个需求做竞品分析、用户画像或技术调研。

## 三、内置模板

| 模板 | 主要内容 |
|---|---|
| [微小需求](templates/micro-change.md) | 变更内容、影响范围、验收、必要待确认 |
| [小型需求](templates/small-feature.md) | 目标、功能行为、规则边界、验收 |
| [标准需求](templates/standard-requirement.md) | 范围、场景、功能规则、数据/权限/异常、验收 |
| [大型需求](templates/complex-initiative.md) | 多模块流程、角色、规则、数据、风险、依赖、下游理解 |

[完整需求文档模板](templates/requirements-document-template.md) 仅为历史兼容模板，不再作为默认模板。每次只选一个主模板，并删除无实际价值的章节，不拼接模板。

## 四、输出格式

### Markdown
默认格式，适合 Git 版本管理、差异比较和 AI Agent 读取。

### 飞书文档
提供可复制到飞书文档的结构化适配稿，使用清晰标题、短段落和适度表格。当前仓库**不包含飞书云文档自动创建/API 写入**；没有连接器、授权和目标文档权限时，不得声称已同步到飞书。

用户同时需要两种格式时，先生成一份内容主稿，再做排版适配，确保事实、编号、规则、验收和待确认项一致。

详见 [输出格式规范](references/output-formats.md)。

## 五、AI 产研融合边界

需求文档按需表达：
- 前端/交互：入口、用户操作、展示、交互状态和反馈。
- 后端/业务：业务规则、权限、状态、数据语义和外部依赖。
- 测试/质量：前置条件、场景、操作、预期结果、边界和异常。

这些是下游 Agent 的业务理解线索，不是技术任务单。不得擅自推导未经确认的 API、数据库物理结构、架构、类图、代码或技术选型。

## 六、执行流程

1. 识别输入类型并确认材料可读取性。
2. 提取事实、来源、冲突和待确认项。
3. 判断复杂度 L0–L3 与调研深度 R0–R2。
4. 选择最小充分模板并按需裁剪。
5. 输出 Markdown 或飞书适配稿。
6. 执行质量检查，给出 PASS / PARTIAL_PASS / BLOCKED。

已有文档评审必须先成功读取正文；基于调研资料起草和从零梳理不要求先有 PRD。

## 七、质量验证

分级回归案例见 [tests/decision-routing-cases.md](tests/decision-routing-cases.md)，覆盖：
- 单点文案修改；
- 资料多但变更很小；
- 单一功能有少量规则；
- 简短描述但涉及资金/权限等高风险；
- 跨模块、多角色、多系统需求；
- 用户指定模板与风险冲突；
- Markdown 与飞书双格式一致性。

## 仓库结构

```text
.
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── references/
│   ├── decision-routing.md
│   ├── output-formats.md
│   ├── analysis-and-traceability.md
│   ├── requirement-writing.md
│   └── quality-review.md
├── templates/
│   ├── micro-change.md
│   ├── small-feature.md
│   ├── standard-requirement.md
│   ├── complex-initiative.md
│   └── requirements-document-template.md
├── tests/
│   └── decision-routing-cases.md
└── examples/
    └── example-requirements.md
```

## 安装与使用

将仓库放入 Codex Skills 目录，保留完整目录结构：

- 项目级：`.agents/skills/requirements-document-design-assistant/`
- 个人级：`~/.agents/skills/requirements-document-design-assistant/`

使用示例：
- “根据会议纪要和草稿判断需求级别与调研深度，选最精简模板。”
- “这是文案调整，按 L0 输出，不要写完整 PRD。”
- “调研材料有很多，但只改一个字段，请判断是否可以用微小模板。”
- “一句话描述涉及计费，请识别风险并决定需要补充哪些规则。”
- “输出 Markdown 和飞书适配稿，保持内容一致。”

## 质量原则

- 不编造、不静默消解冲突、不把建议写成已确认事实。
- 需求规模与调研深度分开判断。
- 小需求不套大模板，大需求不遗漏关键业务边界。
- 只保留有用章节，不以篇幅和完整性制造形式工作。
- 保持产品/业务表达，不把需求文档写成技术设计。
