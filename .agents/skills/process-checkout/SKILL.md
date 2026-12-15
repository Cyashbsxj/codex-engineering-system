---
name: process-checkout
description: 以证据为基础检查软件开发阶段是否满足进入下一阶段或交付的条件。
---
# Process Checkout — 流程检查与阶段验收

本 Skill 是质量门禁，不替代测试、代码审查、调试或安全审查。

## 检查流程
1. 识别当前阶段：需求、设计、实现、验证、安全或交付。
2. 检查阶段进入条件、产出物和退出条件。
3. 查阅文件并运行适用的只读检查；先识别项目实际命令。
4. 每项检查记录状态和证据。
5. 未运行的检查必须标为 NOT RUN，不能标记通过。
6. 有阻断项时说明解除条件。
7. 仅检查时不擅自修改代码。

## 阶段门禁
- 需求：目标、范围、约束、验收标准清晰。
- 设计：架构、数据流、接口、失败路径和主要风险有记录。
- 实现：变更符合范围，关键逻辑有测试，无明显临时绕过或硬编码秘密。
- 验证：适用的测试、构建、类型检查和 lint 已运行或明确标注未运行。
- 安全：认证、授权、输入验证、敏感数据、密钥和依赖风险已检查。
- 交付：部署、配置、迁移、回滚、文档和遗留问题已说明。

## 状态
- PASS：适用的阻断性检查均有证据通过。
- CONDITIONAL：无严重阻断项，但存在已记录且可接受的非阻断风险。
- FAIL：存在必须修复的问题。
- BLOCKED：缺少权限、环境、信息或外部依赖。
- NOT RUN：特定检查未执行；必须说明原因。

## 输出
阶段与范围、检查项及证据、阻断项、非阻断风险、未执行检查、验收结论和下一步。不得将代码阅读等同于测试通过，也不得将测试通过等同于绝对安全。

## Reusing checkout evidence without false passes
- Reuse prior stage-gate evidence only when the checked inputs and environment are unchanged.
- Record whether each result is NEW or REUSED.
- Re-run only checks affected by the current changes.
- Invalidate stale evidence when relevant code, dependencies, lockfiles, configuration, runtime, environment, or commands change.
- Do not treat missing evidence as a pass; mark it NOT RUN or BLOCKED.

## Intelligent test evidence
Accept a proportionate test plan based on change impact, not merely a raw count of tests. Require broader evidence for high/critical-risk changes. Record NEW versus REUSED evidence and invalidate stale results when relevant source, dependencies, fixtures, configuration, runtime, environment, or commands change. Missing evidence is NOT RUN or BLOCKED, never PASS.
