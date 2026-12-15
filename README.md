# Codex Engineering System v2.2 图解版

一套可放进项目里的 Codex 工作流：简单任务直接处理，复杂任务才委派，开工先报选了哪些 Skill，结束由主 Agent 汇总真实的验证结果。包含 10 个 Skill、8 个 Custom Agent 和 12 张图。

![工程任务从分类到验证的工作流](docs/images/workflow.png)

## Windows 桌面端：从解压到试跑

![三个步骤：解压、打开根目录、启动试跑](docs/images/quickstart.png)

1. 将 ZIP 解压到新目录，例如 `E:/Work/codex-engineering`。打开后应在同一层看到 `AGENTS.md`、`.agents/skills/` 和 `.codex/agents/`；如果解压工具多套了一层，打开真正含有 `AGENTS.md` 的那层。
2. 在 Codex 桌面端打开该目录，新建聊天。只有确认路径是你刚解压的目录，并且信任其中内容时，才在提示里信任该项目。不要把测试设置应用到已有项目。
3. 粘贴「用一句话说明这个项目的用途，不改文件。」预期先收到简短的开工说明，且没有启动子 Agent。再按 [试跑与升级指南](USAGE-GUIDE.md) 验证委派。

本包无需安装脚本或全局配置。若要合并到已有项目，先备份再合并原有规则；从 v2.1 升级时，还要移出旧路由文件，不能只解压覆盖。细节见 [试跑与升级指南](USAGE-GUIDE.md)。

## Skill 图解索引

| 用途 | Skill | 何时使用 |
| --- | --- | --- |
| [子 Agent 路由](.agents/skills/adaptive-skill-model-router/README.md) | `adaptive-skill-model-router` | 复杂任务中，有可独立验证的子任务，或者需要独立审查以避免主会话塞满细节。 |
| [代码变更检查](.agents/skills/code-inspection/README.md) | `code-inspection` | 代码已改完，需要列清变更、实际运行过的命令和验证结果。 |
| [代码审查](.agents/skills/code-review/README.md) | `code-review` | 改动复杂、风险较高，或明确需要一轮缺陷导向的独立检查。 |
| [故障定位](.agents/skills/debug/README.md) | `debug` | 有实际报错、行为异常或回归，需要解释为什么发生。 |
| [需求澄清](.agents/skills/grill-me/README.md) | `grill-me` | 想法比较大或不清楚，目标、使用者、边界和验收条件还没定。 |
| [按风险选测试](.agents/skills/intelligent-testing/README.md) | `intelligent-testing` | 完成修改后，需要决定先跑哪组测试、什么时候扩大范围。 |
| [阶段验收](.agents/skills/process-checkout/README.md) | `process-checkout` | 准备交付或结束一个阶段，需要核对验收项和遗留问题。 |
| [防御性安全审查](.agents/skills/security-review/README.md) | `security-review` | 改动涉及认证、权限、敏感数据或信任边界，需要定向审查。 |
| [测试驱动开发](.agents/skills/tdd/README.md) | `tdd` | 实现可测的新行为，或修复已有的可复现缺陷。 |
| [上下文与用量优化](.agents/skills/token-context-optimizer/README.md) | `token-context-optimizer` | 仓库很大、上下文膨胀，或多个环节重复读文件、跑测试。 |

每个 Skill 都有自己的目录、`SKILL.md`、专属 `README.md`，以及本地流程图。图片保留在对应目录，不依赖图床。

## 目录与配置边界

```text
项目根目录/
├── AGENTS.md
├── README.md
├── USAGE-GUIDE.md
├── MODEL-ROUTING-MAP.md
├── docs/images/                 # 总 README 的两张图
├── .agents/skills/<skill-name>/
│   ├── SKILL.md                 # Codex 读取的技能定义
│   ├── README.md                # 用法、示例、验收点
│   └── images/workflow.png
└── .codex/agents/               # 8 个角色的 TOML
```

子 Agent 模型与推理档位见 [路由表](MODEL-ROUTING-MAP.md)。这些设置不会切换桌面主会话的模型。原版 v2.2 的项目规则和全部 10 个 Skill 已通过 Windows 本地加载检查，实际在线委派仍须在你的账号下试跑确认。本图解版不改变运行配置。

[版本记录](V2.2-ILLUSTRATED-CHANGELOG.md)
