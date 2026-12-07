# Changelog

本文件记录对 Skill 能力、执行规则和交付规范有实质影响的变更，不记录每次文字微调。

## [1.0.0] - 2026-12-07

### Added
- 建立需求梳理、分析、文档设计、质量评审和增量变更能力。
- 明确 CONFIRMED、UNKNOWN、CONFLICT、PROPOSED、OUT_OF_SCOPE 信息分类。
- 建立 INTAKE → ANALYSIS → STRUCTURE → DRAFT → QA → DELIVERY 工作流程，并允许按任务裁剪。
- 定义 PASS、PARTIAL_PASS、BLOCKED 交付状态及 BLOCKER、MAJOR、MINOR、NOTE 问题等级。
- 增加需求表达、业务规则、验收标准、追溯关系和变更安全规范。
- 增加可裁剪需求文档模板和标注待确认项的示例。


## [1.1.0] - 2026-12-07

### Changed
- 明确定位为 AI 产研协作下的产品需求文档设计 Skill，不替代 SDD 或技术设计。
- 增加需求文档识别前置门禁：未识别或未成功读取需求文档时停止分析并反馈。
- 增加面向前端、后端、测试和 AI Agent 的业务信息表达与下游理解视图。
- README 全面改为中文，重写项目定位、能力、边界、流程和使用说明。
- 调整需求文档模板，围绕用户场景、业务模块、交互行为、业务规则和验收结果组织。
