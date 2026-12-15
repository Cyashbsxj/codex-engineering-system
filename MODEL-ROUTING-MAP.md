# v2.2 子 Agent 路由表

实际配置以生效的角色 TOML 为准：单项目在 `.codex/agents/`，用户级在 `$CODEX_HOME/agents/`。以下模型 ID 和档位已与审查时的 Windows Codex 本地模型列表比对；客户端升级、切换账户或环境后应复核。缓存记录不代表子 Agent 已运行。

| 角色 | 模型 ID | 推理强度 | 适合委派的范围 |
| --- | --- | --- | --- |
| checkout-auditor | gpt-6-luna | low | 交付验收和证据缺口 |
| requirements-analyst | gpt-6.2-sol | medium | 大型需求拆解和验收标准 |
| security-auditor | gpt-6.3-astra | high | 认证、授权或敏感数据变更的防御性审查 |
| debug-triage | gpt-6.2-sol | medium | 边界清楚或可复现的故障定位 |
| debugger | gpt-6.3-astra | high | 难以定位的跨模块故障 |
| code-reviewer | gpt-6.2-sol | medium | 针对变更的独立代码审查 |
| test-planner | gpt-6-luna | low | 独立梳理测试范围 |
| fast-explorer | gpt-6-luna | low | 独立的只读代码定位 |
| implementation-worker | gpt-6.2-sol | medium | 边界清晰且可独立交付的实现 |

主会话沿用当前模型和档位；它不受这些子 Agent 配置控制。已配置的角色不等于每次都启动。

按一次完成的把握选档，不规定中档必经。已知难复现或证据冲突可直接用 High；明确范围的多文件任务通常仍适合 Medium。实际晋档时复用前一位执行者的证据，不从头重做。
