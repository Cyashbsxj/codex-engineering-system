# Codex Engineering System v2.2

一套给 **Codex 项目**用的开发规则。它让 Codex 先告诉你这次会用哪些 Skill，再按任务大小决定是否找子 Agent，最后把改了什么、测过什么、还有什么没测说清楚。

**适合谁：** 已经在用 Codex 写代码、修 Bug 或做代码审查，想让不同项目采用一致的做法。无需安装扩展；可只配置一个项目，也可一次为本机所有 Codex 新聊天配置。

![按任务选择 Skill，复杂任务才委派](docs/images/workflow.png)

## 1. 先下载哪个？

| 下载 | 适合 |
| --- | --- |
| [图解版 ZIP](downloads/codex-engineering-system-v2.2-illustrated.zip) | 查看最初的图解发布版，每个 Skill 有专属 README 和流程图。 |
| [基础版 ZIP](downloads/codex-engineering-system-v2.2.zip) | 已经熟悉目录，只需要工程规则、Skill 和 Agent 配置。 |

两份 v2.2 ZIP 是原版归档，不含本次改进。要用下文最新的安装器、路由和五字段总结，请下载 [main 源码](https://github.com/Cyashbsxj/codex-engineering-system/archive/refs/heads/main.zip)。

## 2. 只给一个项目用，还是给这台电脑所有本地 Codex 新聊天用？

从 [GitHub main 源码](https://github.com/Cyashbsxj/codex-engineering-system/archive/refs/heads/main.zip) 解压，在包含 `install.py` 的目录打开 PowerShell。以下命令需要 Python 3.9+；**不加 `--apply` 只预览**。也可以手动复制下表的文件。

| 作用范围 | 规则 | Skill | 子 Agent |
| --- | --- | --- | --- |
| **仅一个项目** | 项目根目录 `AGENTS.md` | 项目根目录 `.agents/skills/` | 项目根目录 `.codex/agents/` |
| **所有本地 Codex 新聊天** | `$CODEX_HOME/AGENTS.md` | `$CODEX_HOME/skills/` | `$CODEX_HOME/agents/` |

Windows 默认的 `CODEX_HOME` 是 `%USERPROFILE%\.codex`，自定义了环境变量就以变量为准。

**只配置一个项目**（把路径换成你的现有项目根目录）：

```powershell
python .\install.py --scope project --target "E:\Work\MyProject"
python .\install.py --scope project --target "E:\Work\MyProject" --apply
```

只做以上这一步，不执行用户级安装。若已经装了用户级配置，单项目安装不会让其他项目自动失去全局配置；要缩回单项目，先备份并手动移出你确认属于本包的用户级条目，不动其他规则和 Skill。

**一次配置给所有本地 Codex 新聊天**：

```powershell
python .\install.py --scope user
python .\install.py --scope user --apply
```

不用再逐个项目安装。项目自己的规则仍可覆盖用户级默认；其他电脑和普通 ChatGPT 云端聊天不会自动继承。

**已有规则或旧版本？** 安装器不会覆盖任一不同的文件；预览中有冲突就不会开始写。若已有 `AGENTS.md` 或生效的 `AGENTS.override.md`，先备份，把本包规则合并进去，再加 `--skip-instructions`。同名 Skill 或角色内容不同也应先比较并手动合并，不要盲目覆盖。安装后在目标位置**新开 Codex 聊天**，无需点名 Skill。

## 3. 怎么确认真的生效？

### 第一轮：简单任务不启动子 Agent

在测试项目的新聊天里粘贴：

```text
说明这个项目的用途。不查文件，不改任何设置。
```

预期先看到类似「简单任务｜Skill：无｜主 Agent 直接处理」，结束时应有五字段总结。**检查这次没有启动子 Agent**，不要只看它说自己没启动。

### 第二轮：明确指定一个独立子任务

```text
做一次只读验收。请把检查 README.md 是否存在的任务交给一个自定义子 Agent，由你选角色；
主 Agent 只调度和汇报，不查文件。不要改文件。
```

预期先看到计划中的角色、模型和档位，再在 Agent 活动里看到适合轻量任务的角色（如 `fast-explorer`）实际启动。界面或日志若显示运行配置，应是 **`gpt-6-luna` / `low`**；如果只显示角色名，就只能确认已启动，不能确认实际模型。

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

**主会话模型不会因为选了 Skill 自动切换。** 简单任务继续用你现在的主会话设置。只有真正启动对应子 Agent，才会尝试用它配置的模型与推理档位。账户、客户端或项目权限不支持时，应报告限制，不把计划中的模型写成已经切换。见 [9 个角色的完整对照](MODEL-ROUTING-MAP.md)。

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

**验证范围：** 原版 v2.2 曾在 Windows 验证规则加载和 10 个 Skill 识别；项目外实测过未点名时选用 `grill-me`。模型可用性和各次实际运行配置以你的客户端为准。

更多：[使用与升级手册](USAGE-GUIDE.md) · [图解版更新记录](V2.2-ILLUSTRATED-CHANGELOG.md)

## 7. 省 Token 路由和五项总结

默认尽量由一个执行者一次做完。能直接做就不委派；明确任务即使跨文件也可以用 Sol / Medium；难复现、证据冲突或高风险防御性审查可以直接用 Astra / High。**不强制先跑中档。** 需要换人时交接已有证据和待解问题，不从头重跑。主 Agent 调度和汇报也有开销，没有同任务总 Token 对照就不报节省比例。

工程任务结束后单独写一行。下面是**格式示例，不是本仓库的测试结果**：

```text
执行角色：子 Agent debug-triage｜模型：gpt-6.2-sol｜强度：medium｜Skill：debug｜结果：只读排查完成；离线合成验证 8/8 通过；未修改文件，未影响运行状态。
```

「结果」说明做了什么、怎么验证、通过了几项，以及有没有改文件或影响相关运行状态。不再只写「通过」；**没跑验证就写「未运行验证」**。没用 Skill 写「无」。模型或强度看不到实际运行证据时写「未验证」，不要把配置冒充实际值。主 Agent 直接做也用同样五项；能确认本机默认值时，把它和本轮实际值分开写。
