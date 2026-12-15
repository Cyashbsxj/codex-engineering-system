---
name: code-review
description: 以缺陷为中心审查代码变更，识别正确性、安全性、回归和可维护性问题。
---
# Code Review — 代码审查

先理解变更目的，检查完整 diff、调用关系、数据流、异常处理和测试。以证据为基础，不以个人风格偏好制造问题。

## 检查维度
- 正确性、边界条件和状态一致性。
- 回归、接口和数据兼容性。
- 异常处理、资源释放、重试和超时。
- 并发、竞态、重复执行和幂等性。
- 明显性能问题。
- 可维护性和不必要复杂度。
- 输入验证、授权和敏感数据处理。
- 测试是否覆盖关键行为。

## 严重级别
- P0 Critical：重大安全、数据丢失或系统不可用风险。
- P1 High：核心功能错误或高影响风险。
- P2 Medium：局部缺陷或显著维护风险。
- P3 Low：低影响问题或建议。

## 输出
按严重程度列出问题，每项包括级别、文件/行号、触发条件、影响和修复建议；再列审查范围、未执行检查及原因。没有发现时明确说明“未发现可确认的问题”及审查局限。除非用户要求，不直接修改代码。

## Avoiding duplicate review
- Compare the current diff with the last reviewed diff or recorded review notes.
- Focus findings on newly introduced or changed behavior; do not repeat unchanged findings.
- Carry forward unresolved findings by reference and status rather than rewriting them as new discoveries.
- Re-review a previously reviewed area only if its code, dependencies, callers, configuration, or risk context changed, or if new evidence invalidates the earlier conclusion.
- Expand review scope when shared contracts, authentication/authorization, data migrations, payment/trading flows, or other high-impact paths are affected.
