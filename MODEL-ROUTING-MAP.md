# v2.2 子 Agent 路由表

实际配置以生效的角色 TOML 为准：单项目在 `.codex/agents/`，用户级在 `$CODEX_HOME/agents/`。以下模型 ID 和档位已与审查时的 Windows Codex 本地模型列表比对；客户端升级、切换账户或环境后应复核。缓存记录不代表子 Agent 已运行。

| 角色 | 模型 ID | 推理强度 | 适合委派的范围 |
| --- | --- | --- | --- |
| checkout-auditor | gpt-6-luna | low | 交付验收和证据缺口 |
| requirements-analyst | gpt-6.2-sol | medium | 大型需求拆解和验收标准 |
| security-auditor | gpt-6.3-astra | high | 认证、授权或敏感数据变更的防御性审查 |
| debug-triage | gpt-6.2-sol | medium | 边界清楚或可复现的故障定位 |
| debugger | gpt-6.3-astra | high | 已有实际证据的难复现故障，或最小对照后仍无法隔离因果 |
| code-reviewer | gpt-6.2-sol | medium | 针对变更的独立代码审查 |
| test-planner | gpt-6-luna | low | 独立梳理测试范围 |
| fast-explorer | gpt-6-luna | low | 独立的只读代码定位 |
| implementation-worker | gpt-6.2-sol | medium | 边界清晰且可独立交付的实现 |

主会话沿用当前模型和档位；它不受这些子 Agent 配置控制。已配置的角色不等于每次都启动。

## 按任务选档：用能满足验收的最低档

- **简单问题或单点检查**：主 Agent 直接做，不为套流程启动子 Agent。明确需要独立的轻量定位、测试规划或验收时，选一个 Luna / Low 角色。
- **边界清楚的工程任务**：跨组件排查且要执行验证、有明确验收的实现，或需要独立评审，先委派一名 Sol / Medium 执行者，即使主会话已经是 Medium。可复现的故障、有固定合成输入和可执行对照的排查都在此档。文件多、测试多、调用链长，或题目假设输出互相矛盾，都不足以升 High。
- **有实际证据的困难任务**：真实故障间歇出现；固定输入下独立验证的结果仍冲突；或已做最小对照却不能隔离第一处分叉，才考虑直接委派 Astra / High。经授权的高风险防御性审查可依实际风险直接选 High。连具体证据都说不出，就选 Medium；缺权限、数据或工具时说明缺口，而不是换更贵的模型。
- **执行中升档**：只为仍然存在的具体推理难点改派。把已有对照、最后一致点、首个分叉和唯一待解问题交给新执行者，避免重跑成功验证。不要求从 Low 逐级试。

初选写配置，最后按本轮运行证据说明实际值；只有配置时标清来源。角色 TOML 与账号可用性分别核对。详见 [README 的分层验收](README.md#分层验收)。
