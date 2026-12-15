# Codex Engineering System v2.2

一套给 **Codex 项目**用的开发规则。它让 Codex 先告诉你这次会用哪些 Skill，再按任务大小决定是否找子 Agent，最后把改了什么、测过什么、还有什么没测说清楚。

**适合谁：** 已经在用 Codex 写代码、修 Bug 或做代码审查，想让不同项目采用一致的做法。无需安装扩展、运行安装脚本或更改全局配置。

![按任务选择 Skill，复杂任务才委派](docs/images/workflow.png)

## 1. 先下载哪个？

| 下载 | 适合 |
| --- | --- |
| [图解版 ZIP](downloads/codex-engineering-system-v2.2-illustrated.zip) **推荐** | 第一次用。保留完整项目结构，每个 Skill 都有专属 README 和流程图。 |
| [基础版 ZIP](downloads/codex-engineering-system-v2.2.zip) | 已经熟悉目录，只需要工程规则、Skill 和 Agent 配置。 |

两份 ZIP 的运行规则相同。仓库首页的说明会继续更新；两份 ZIP 是已发布的原版文件。

## 2. Windows 桌面端怎么用？

![Windows 上解压、打开项目根目录、创建新聊天](docs/images/quickstart.png)

1. 把 ZIP 解压到新目录，例如 `E:\Work\codex-engineering`。展开该目录，应在**同一层**看到 `AGENTS.md`、`.agents` 和 `.codex`。如果解压工具多套了一层，把里面那一层当作项目根目录。
2. 在 Codex 桌面端打开这个目录，**新建一条 Codex 聊天**，不要在旧项目聊天里只粘贴目录地址。如果出现信任提示，只信任刚解压、内容已确认的项目目录。
3. 先用下一节的只读指令试跑，通过后再合并到你的正式项目。**不要**用这个包覆盖项目原有的 `AGENTS.md`；需要把双方规则合并。已经装过 v2.1 的话，旧路由文件不会因解压自动消失，按[升级步骤](USAGE-GUIDE.md)处理。

![正确的项目根目录：三个配置入口放在同一层](docs/images/project-layout.png)

| 放在哪里 | 控制什么 | 日常要改吗？ |
| --- | --- | --- |
| [`AGENTS.md`](AGENTS.md) | 开工告知、任务分级、Skill 选择、汇报要求 | 合并项目自己的规则时改这里 |
| [`.agents/skills/`](.agents/skills/) | 10 个 Skill；每个目录里都有 `SKILL.md`、用法和流程图 | 只有要调整某个任务流程时才改 |
| [`.codex/agents/`](.codex/agents/) | 8 个子 Agent 的职责、模型 ID 和推理档位 | 模型不可用或需要换角色时再改 |
| [`MODEL-ROUTING-MAP.md`](MODEL-ROUTING-MAP.md) | 给人看的模型对照表 | 改了角色配置再更新；单改这张表不生效 |

## 3. 怎么确认真的生效？

### 第一轮：简单任务不启动子 Agent

在测试项目的新聊天里粘贴：

```text
用一句话说明这个项目的用途，不改任何文件。
```

预期先看到类似「简单任务｜Skill：无｜主 Agent 直接处理」，接着收到一句话答案。**检查这次没有启动子 Agent**，不要只看它说自己没启动。

### 第二轮：明确指定一个独立子任务

```text
做一次只读验收。请用项目的 fast-explorer 子 Agent 确认 README.md 是否存在；
主 Agent 只检查 AGENTS.md 的开工告知规则。不要改文件，不要让两边重复检查。
```

预期先看到计划调用的角色、模型和档位，再在 Agent 活动里看到 `fast-explorer` 实际启动。界面或日志若显示运行配置，应是 **`gpt-6-luna` / `low`**；如果只显示角色名，就只能确认已启动，不能确认实际模型。

![验收看三种证据：开工告知、Agent 活动、最后结果](docs/images/verification.png)

### 第三轮：拿真实的 Bug 用法当模板

```text
页面刷新后筛选条件丢失。先用 debug 找最小复现，确认根因再做最小修复。
然后用 intelligent-testing 选择回归用例。告诉我实际跑了哪些命令、结果是什么，
哪些没跑以及原因。任务能在同一处完成就不委派。
```

这样能看出它是否真的按任务选 Skill、有没有跳过验证，而不只是复述一份流程清单。没有适合跑的测试时，应说明替代验证方法，不能写成「测试通过」。

## 4. 模型是怎么分配的？

![主会话保持当前设置，子 Agent 使用自己的模型和推理档位](docs/images/model-routing.png)

| 子任务类型 | 配置里的模型 ID | 推理档位 | 代表角色 |
| --- | --- | --- | --- |
| 轻量只读定位、测试规划、验收 | `gpt-6-luna` | `low` | `fast-explorer`、`test-planner` |
| 需求拆解、实现、常规代码审查 | `gpt-6.2-sol` | `medium` | `implementation-worker`、`code-reviewer` |
| 疑难故障与防御性安全审查 | `gpt-6.3-astra` | `high` | `debugger`、`security-auditor` |

**主会话模型不会因为选了 Skill 自动切换。** 简单任务继续用你现在的主会话设置。只有真正启动对应子 Agent，才会尝试用它配置的模型与推理档位。账户、客户端或项目权限不支持时，应报告限制，不把计划中的模型写成已经切换。见 [8 个角色的完整对照](MODEL-ROUTING-MAP.md)。

## 5. 按任务找 Skill

| 我现在要做什么 | 看哪份说明 |
| --- | --- |
| 大需求还没说清楚 | [grill-me：澄清需求与验收标准](.agents/skills/grill-me/README.md) |
| 找 Bug 根因 | [debug：定位故障](.agents/skills/debug/README.md) |
| 想先写失败测试，再修复 | [tdd：测试驱动开发](.agents/skills/tdd/README.md) |
| 判断哪些回归测试需要跑 | [intelligent-testing：按风险选测试](.agents/skills/intelligent-testing/README.md) |
| 看改了什么、验证了什么 | [code-inspection：核对改动与证据](.agents/skills/code-inspection/README.md) |
| 独立查找可能引起回归的缺陷 | [code-review：代码审查](.agents/skills/code-review/README.md) |
| 变更涉及认证、权限或敏感数据 | [security-review：防御性审查](.agents/skills/security-review/README.md) |
| 检查是否达到交付标准 | [process-checkout：阶段验收](.agents/skills/process-checkout/README.md) |
| 反复读同样的文件或重复检查 | [token-context-optimizer：减少重复工作](.agents/skills/token-context-optimizer/README.md) |
| 有可独立委派的复杂子任务 | [adaptive-skill-model-router：选择子 Agent](.agents/skills/adaptive-skill-model-router/README.md) |

## 6. 常见问题

| 遇到什么 | 先查什么 |
| --- | --- |
| 没有看到开工告知 | 确认新聊天打开的是含 `AGENTS.md` 的那一层，并检查已有项目规则是否覆盖了它。 |
| 找不到某个 Skill | 先确认目录为 `.agents/skills/<skill-name>/SKILL.md`，不是把 Markdown 散放在项目根目录；重开一次新聊天再试。 |
| 有 Skill，但没启动自定义 Agent | 简单任务不启动是预期行为。用第二轮测试明确指定角色，检查当前项目的信任状态及客户端是否支持这个自定义 Agent。 |
| 看到了 Agent，但不知道用的什么模型 | 以 Agent 活动或运行日志为准。若未显示模型或档位，就记录为「未验证」，不要单靠回复判断。 |
| 出现额度、网络或模型不可用提示 | 分开记录「本地规则已加载」与「在线任务未运行」。先排除账号或服务限制，再复测，不用因此重装整个包。 |

**验证范围：** 原版 v2.2 已在 Windows 本地验证 `AGENTS.md` 可加载、10 个 Skill 被识别。当时在线测试未完成，因此实际委派和运行模型仍应在你的账号下按上面步骤复验。

更多：[使用与升级手册](USAGE-GUIDE.md) · [图解版更新记录](V2.2-ILLUSTRATED-CHANGELOG.md)


## 7. 省 Token 模式：一个 Agent 执行，主 Agent 只调度和汇报

1. **能直接选对模型时，不委派。** 例如常规代码审查，在新会话选 GPT-6.2 Sol / Medium，按需用 `code-review`。由它完成任务和汇报，不产生额外的子 Agent 调度轮。
2. **需要自动路由时，只委派给一个执行 Agent。** 主 Agent 只判断任务类型、选择角色，并交代目标、必要文件和验收标准。例如由 `code-reviewer`（`gpt-6.2-sol` / `medium`）加载 `code-review`，完成检查和最小验证。主 Agent 不重读文件、不复做分析、不重跑测试，只转报结果。默认不并行、不重复尝试；确实遇到轻量角色解决不了的阻碍，再考虑升级。
3. **一行汇报实际执行。** `执行角色：code-reviewer｜模型：gpt-6.2-sol｜强度：medium｜Skill：code-review｜结果：完成只读审查`。运行时看不到模型或档位就标注「未验证」，不把配置当成运行证据。未加载 Skill 就写「无」。

主会话不会因 Skill 自动换模型。自动委派仍会消耗少量主会话用量来分派和汇报；与原方式相比是否节省，用同一任务、同一代码和同一验收标准对照，统计主 Agent 加全部子 Agent 的总 Token。此节是推荐用法，不会修改现有项目配置或已发布的 ZIP。

**可复制的提示词：**

```text
按省 Token 模式执行：主模型已适合就直接做，否则只委派给一个匹配的 Agent。
执行 Agent 只加载本任务需要的 Skill，完成任务和最小验证。
主 Agent 不重复读文件、分析或验证，只汇报执行角色、实际模型、推理强度、Skill 和结果。
看不到运行时模型或档位就写未验证；不要为了汇报再启动 Agent。
```
