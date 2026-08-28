# 使用方法

## 选择 Prompt 还是 Skill

使用 Prompt，当任务：

- 主要由一次对话完成；
- 输入和输出可以在一个模板中说清；
- 由使用者人工检查关键决策。

使用 Skill，当任务：

- 需要多步读取、执行、验证和记录；
- 有不能被打破的数据、权限或质量边界；
- 会在不同项目中反复执行；
- 需要稳定的最终汇报契约。

## 替换变量

Prompt 中的 `{{变量}}` 是待填信息。缺失信息分为两类：

- **会改变方向的缺失项**：先提问，不应擅自假设。
- **不改变方向的缺失项**：可采用保守默认值，并显式标注。

## 推荐组合

### 新产品探索

1. `project-kickoff-brief`
2. `prd-from-problem`
3. `ui-interaction-review`
4. `workflow-retrospective`

### 数据或模型项目

1. `data-quality-audit`
2. `experiment-design-and-freeze`
3. `notebook-reproducibility-review`
4. `project-status-and-handoff`

### 研究与技术写作

1. `evidence-based-research-brief`
2. `source-grounded-document-review`
3. `evidence-grounded-draft-review`
4. `technical-deliverable-qa`

## 结果验收

任何模板的输出至少应能回答：

1. 结论是什么？
2. 结论依赖哪些证据与假设？
3. 哪些部分仍不确定？
4. 已完成哪些检查？
5. 下一步由谁在什么条件下执行？
