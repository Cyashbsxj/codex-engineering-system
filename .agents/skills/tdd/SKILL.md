---
name: tdd
description: 采用测试驱动开发实现功能或修复缺陷，遵循 RED、GREEN、REFACTOR 并验证回归。
---
# TDD — 测试驱动开发

## 开始前
阅读项目说明、现有测试和测试命令；沿用现有框架。重大需求歧义先澄清。

## RED
将验收标准转为正常、边界和失败场景测试；运行测试，确认因预期行为未实现而失败。环境错误不算有效 RED。

## GREEN
编写最小实现；运行目标测试及相关测试，确认真实结果。

## REFACTOR
在测试保护下改善结构和命名；重跑目标测试和回归测试。

## 规则
- 修复 Bug 时优先添加复现测试。
- 不删除、跳过或弱化测试来制造绿色结果。
- 不伪造测试输出。
- 不盲目追求覆盖率数字。
- 不适合自动化测试的变更须说明理由和替代验证方法。
- 测试失败必须如实报告。

## 输出
测试用例、RED 失败证据、GREEN 命令与结果、重构内容、回归结果、未覆盖场景和剩余风险。

## Intelligent test selection
Use the `intelligent-testing` policy to map changed behavior to the narrowest relevant tests first, then expand based on risk and impact. Reuse results only while all relevant inputs remain unchanged. High-risk changes require broader validation. Report exact commands and real outcomes; mark unrun checks NOT RUN.
