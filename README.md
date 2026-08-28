# Work Prompts & Skills

[![Validate](https://github.com/LICHENGYAN0316/work-prompts-and-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/LICHENGYAN0316/work-prompts-and-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2563eb.svg)](LICENSE)

一套面向产品、数据、研究与工程协作的中文 Prompt 与 Agent Skill 工具集。

它不是聊天记录合集，而是把真实工作中反复出现的做法整理成可复用流程：先明确输入与边界，再约束输出结构，最后用证据、质量门槛和交付检查闭环。

## 内容概览

| 模块 | 数量 | 解决的问题 |
|---|---:|---|
| `prompts/` | 14 | 适合复制后单次使用的结构化任务模板 |
| `skills/` | 9 | 适合 Agent 重复执行的多步骤工作流 |
| `docs/` | 4 | 使用方法、能力目录、整理方法与公开边界 |
| `tools/` | 1 | 本地结构、隐私与敏感信息检查 |

覆盖的工作场景包括：

- 产品立项、需求澄清与 PRD
- 数据质量、Notebook 复现与模型实验治理
- 来源驱动的研究、写作与技术文档
- UI 交互审查、渲染验证与交付 QA
- 项目状态、变更控制与团队交接
- 知识入库审批与证据型公司研究

完整索引见 [能力目录](docs/CATALOG.md)。

## 设计原则

1. **输入契约**：先说明目标、受众、材料、限制与成功标准。
2. **证据优先**：区分事实、计算、推断、建议和待确认项。
3. **过程可复现**：记录版本、数据切分、实验配置、产物和验证结果。
4. **边界明确**：不补写未经支持的事实，不把启发式结果当作证明。
5. **交付可检查**：每个模板都包含输出结构、质量检查和使用边界。
6. **公开安全**：示例均为合成内容，不含课程答案、真实业务数据或私人记忆。

## 快速开始

### 使用 Prompt

1. 在 `prompts/` 中选择场景。
2. 复制文件里的“可复制 Prompt”。
3. 用自己的信息替换 `{{变量}}`。
4. 保留输出结构和质量检查，删除不适用的可选项。

示例：从一个模糊问题开始产品设计，可使用 [从问题到 PRD](prompts/product/prd-from-problem.md)。

### 使用 Skill

每个 Skill 是一个独立目录，入口为 `SKILL.md`。将目标目录放入支持该格式的 Agent 工作区，然后用其 `description` 中的场景触发。不同工具的安装位置和调用方式可能不同，请以当前工具文档为准。

示例：需要严格隔离训练、验证和测试流程时，可使用 [reproducible-experiment-runner](skills/reproducible-experiment-runner/SKILL.md)。

### 运行公开检查

```bash
python3 tools/validate_repo.py
```

检查项包括目录结构、Prompt 必备章节、Skill frontmatter、绝对路径、常见密钥模式、个人信息风险、软链接和大文件。

## 推荐入口

- 产品：[`project-kickoff-brief`](prompts/product/project-kickoff-brief.md) → [`prd-from-problem`](prompts/product/prd-from-problem.md)
- 数据与 AI：[`data-quality-audit`](prompts/data-ai/data-quality-audit.md) → [`experiment-design-and-freeze`](prompts/data-ai/experiment-design-and-freeze.md)
- 研究：[`evidence-based-research-brief`](prompts/research/evidence-based-research-brief.md) → [`source-grounded-document-review`](prompts/research/source-grounded-document-review.md)
- 工程交付：[`technical-deliverable-qa`](prompts/engineering/technical-deliverable-qa.md) → [`change-controlled-project-handoff`](skills/change-controlled-project-handoff/SKILL.md)

## 公开与来源说明

本仓库是对个人长期实践中重复工作模式的原创抽象与重新编写。没有复制私人知识库、课程题目或答案、教师材料、团队专属内容、第三方 Prompt 仓库、真实业务数据和本地路径。详见 [来源说明](docs/PROVENANCE.md) 与 [隐私边界](docs/PRIVACY.md)。

## License

[MIT License](LICENSE)。使用者仍需自行确认输入材料的授权、行业规范与所在组织的数据政策。
