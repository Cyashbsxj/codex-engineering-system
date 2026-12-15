---
name: code-inspection
description: 在代码创建或修改后透明展示实际检查范围、文件、差异、命令、结果、发现和未执行项。
---
# Code Inspection — 透明代码检查

## 目标
让用户了解实际检查了什么、依据是什么、发现了什么。展示可观察的工作证据，不展示隐藏思维链或私密内部推理。

## 必查内容
1. **项目与文件**：检查项目说明、相关目录和受影响文件。
2. **上下文阅读**：阅读修改位置及相关调用方、数据流和依赖。
3. **差异审查**：检查完整 diff，确认没有意外改动。
4. **逻辑检查**：核对需求、边界条件、异常处理、状态和兼容性。
5. **测试验证**：识别项目真实命令，运行适用测试并记录真实输出摘要。
6. **静态质量**：按项目情况运行 lint、类型检查和构建。
7. **安全关注点**：检查与变更相关的输入、权限、秘密和数据处理。
8. **验收**：调用 Process Checkout 汇总阶段结论。

## 状态定义
- PASS：实际执行/核验且通过。
- FAIL：实际执行/核验且失败。
- WARNING：发现风险或问题，需评估影响。
- NOT RUN：未执行，并说明原因。
- BLOCKED：因环境、权限或依赖无法完成。

## 报告格式
### Code Inspection Report
- 检查范围：文件/目录/提交或 diff。
- 文件变更：新增、修改、删除文件。
- 关键差异：行为变化摘要，必要时引用文件和行号。
- 逻辑检查：检查点、结果和证据。
- 测试与命令：逐项列出精确命令、状态和真实结果摘要。
- 发现：严重级别、文件/行号、影响和建议。
- NOT RUN / BLOCKED：检查项及原因。
- 最终结论：PASS / CONDITIONAL / FAIL / BLOCKED。

## 严格要求
- 绝不伪造命令、日志、测试、覆盖率或扫描结果。
- 不把未运行的检查写成通过。
- 不只说“检查通过”，必须提供检查依据。
- 不暴露密钥、令牌、密码或个人敏感数据；报告中脱敏。
- 若没有发现问题，写明审查范围与局限。
- 对无代码变更的任务，不虚构代码检查过程。

## Avoiding duplicate inspection
- Start from the current diff and the previous inspection report, if available.
- Build a changed-file list and inspect only those files plus directly affected callers, interfaces, schemas, and tests.
- Reuse prior results only when the relevant inputs are unchanged. Record the evidence/date or commit/diff reference when available.
- Re-run checks when source, dependencies, configuration, environment, test command, or relevant generated output changes.
- Prefer targeted tests first; broaden to integration/full-suite/build/security checks when impact or risk warrants it.
- Maintain a compact finding ledger (open/fixed/accepted/not-applicable) to avoid reporting the same finding repeatedly.
- The report must distinguish NEW checks from REUSED evidence and explain any NOT RUN items.

## Intelligent test selection
Before running tests, use the Intelligent Testing policy: inspect the diff and project scripts, map changes to relevant tests, run focused tests first, and expand based on risk. Report the selection rationale, exact commands, real results, and NOT RUN items. Never claim unexecuted tests passed.
