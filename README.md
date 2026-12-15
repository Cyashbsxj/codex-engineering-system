# Codex Engineering System v2.2

给 Codex 的 **工程规则、10 个 Skills 和 9 个可选子 Agent 角色**。不要求记口令：描述任务即可。它会先说明要用的模型、推理强度和 Skill，按需要委派，最后只汇报一次实际执行与验证。

![按任务选择 Skill，复杂任务才委派](docs/images/workflow.png)

## 快速开始

| 你要做什么 | 从这里开始 |
| --- | --- |
| 获取本次最新规则 | [下载 main 源码 ZIP](https://github.com/Cyashbsxj/codex-engineering-system/archive/refs/heads/main.zip) |
| 只在一个项目使用 | [单项目安装](#单项目安装) |
| 在本机所有 Codex 新聊天默认使用 | [用户级安装](#用户级安装) |
| 之前已安装 v2.1 或 v2.2 | [升级与回退](#升级与回退) |
| 检查模型和强度是否真的换了 | [分层验收](#分层验收) |

**版本说明：** `main` 包含最新路由规则和本页新格式。仓库的 [基础 ZIP](downloads/codex-engineering-system-v2.2.zip) 和 [图解 ZIP](downloads/codex-engineering-system-v2.2-illustrated.zip) 是初版 v2.2 的归档，不随源码提交重打包；原有容器包也不是本次源码的镜像。想用本页描述的新版，选 **main 源码 ZIP**。图解归档仍可用来查初版图示。

## 这次更新了什么

| 改动 | 实际使用时的表现 |
| --- | --- |
| **开头报一次选择** | 先展示具体角色、模型 ID、档位及计划用的 Skill，再开始实质工作。 |
| **结尾只总结一次** | 汇报实际执行者、模型、强度、Skill 和结果；中间更新不重复贴表。 |
| **High 看真实证据** | 合成案例里的假设冲突、跨文件、调用链长、测试组数多，都不单独触发 High。先用最低充分档。 |
| **中途只在必要时升档** | 交接已有对照、最后一致点与首个分叉，不让更强模型从头再跑。 |
| **配置值不冒充实测** | 有运行证据就给实际数值；没回传则列已知具体配置，并清楚标明来源。 |

这是 **Codex 指令与角色配置**，不是一个替换模型的后台服务。它不会切换主对话的模型、保证每次委派、自动改变账号权限或保证省多少 Token。不同模型的实际可用性，取决于你当前的客户端、账号和环境。

## 安装

从 [main 源码 ZIP](https://github.com/Cyashbsxj/codex-engineering-system/archive/refs/heads/main.zip) 解压，在含 `install.py` 的目录打开 PowerShell。需要 Python 3.9+。**先跑预览，再用 `--apply` 写入。**

| 配置范围 | 工程规则 | Skills | 自定义 Agent |
| --- | --- | --- | --- |
| 一个项目 | 项目根目录 `AGENTS.md` | `.agents/skills/` | `.codex/agents/` |
| 本机所有新聊天 | `$CODEX_HOME/AGENTS.md` | `$CODEX_HOME/skills/` | `$CODEX_HOME/agents/` |

Windows 默认的 `CODEX_HOME` 是 `%USERPROFILE%\.codex`；设置过环境变量时用自定义目录。

### 单项目安装

用真实路径替换示例；打开含项目规则的那一层，不是上一级目录。

```powershell
python .\install.py --scope project --target "E:\Work\MyProject"
python .\install.py --scope project --target "E:\Work\MyProject" --apply
```

### 用户级安装

```powershell
python .\install.py --scope user
python .\install.py --scope user --apply
```

用户级安装无需逐个项目重复安装。项目自己的规则仍可能覆盖通用规则；安装后用**新开的本地 Codex 聊天**验收。其他电脑、普通 ChatGPT 云端聊天不继承这些本地文件。安装器也不会改你的主模型配置。

### 升级与回退

1. 记录当前生效的作用域，下载新源码，先保存原规则和正在用的 Skill、角色文件。不要只备份一个根目录说明而漏掉项目覆盖规则。
2. 用对应的安装命令做预览。不同内容会被标为冲突；安装器不会直接覆盖。已有 `AGENTS.md` 或 `AGENTS.override.md` 时，手动把新版路由与汇报两段合进去，保留你原有项目约束。
3. `--skip-instructions` 只跳过 `AGENTS.md`，**不会**跳过同名但内容不同的 Skill 或角色。找到冲突的 Skill，比较后手动合并。不要为升级删除整个 Codex 配置目录。
4. 若是 v2.1，只有确认归属本包后，才移开旧的 `adaptive-model-router`、`skill-router` 与旧模型偏好表；不要删除同名的自定义配置。详细见[使用与升级手册](USAGE-GUIDE.md)。
5. 开新聊天，先测简单问答，再测一次路由。需要回退时仅恢复备份的本包规则或移出确认由本包装入的条目。单项目安装不会撤销已存在的用户级配置。

## 模型和强度如何选

![主会话保持当前设置，子 Agent 使用自己的模型和推理档位](docs/images/model-routing.png)

表中模型 ID 是**子 Agent 角色配置值**，不是主会话的默认值，也不是每轮已验证的结果。

| 场景 | 路由选择 | 例子 |
| --- | --- | --- |
| 概念问答、单点查找，不需独立执行 | 主 Agent 原设置 | 解释「最大回撤」；读一个已经点名的字段。 |
| 确实需要独立的轻量定位、测试规划或核对 | `gpt-6-luna / low` | 交给 `fast-explorer` 核对既定文件是否存在。 |
| 有输入和验收的实现、审查或可复现排查 | `gpt-6.2-sol / medium` | `debug-triage` 用四组合成样本找第一处差异；`implementation-worker` 做边界明确的实现。 |
| 已观察到真实间歇故障、独立对照持续冲突、无法隔离首个分叉，或经授权的高风险防御性审查 | `gpt-6.3-astra / high` | `debugger` 接手已做过最小对照、仍不能解释的真实故障。 |

**判断难度看证据，不看步骤数。** 如果用户说「假设汇总和逐笔表不一致」，且给了固定合成输入和四组可执行对照，应先用 Medium。如果既有记录显示相同输入哈希、参数和程序版本却间歇产生不同结果，而且做过的最小对照仍找不到分叉，High 才有依据。一个接口打不开、数据取不到或没权限，不是升档理由。

从 Medium 升档时，应交接复现输入、已知约束、已完成验证、最后一个一致点和唯一待解问题。新执行者尽量复用这些结果。主 Agent 负责选择、派发和汇报，不再做一遍相同工作。[完整角色表](MODEL-ROUTING-MAP.md)

## 开头与结尾的汇报

**开头写选择，不写成已经执行。**

```text
本轮选择：debug-triage｜模型：gpt-6.2-sol｜强度：medium｜Skill：debug、intelligent-testing
```

**结尾写实际，同一轮只总结一次。** 下例只演示格式，并非仓库的实际测试记录：

```text
执行角色：子 Agent debug-triage｜模型：gpt-6.2-sol｜强度：medium｜Skill：debug｜结果：只读定位；离线合成验证 4/4 通过；未修改文件，未影响运行状态。
```

| 证据情况 | 怎么写 |
| --- | --- |
| 活动详情或本轮运行记录显示具体模型和强度 | 列实际值，同时用真实启动记录核实角色名。 |
| 已启动，但只看得到角色配置 | 显示具体模型和档位，标「按角色配置，客户端未回传运行值」；不能据此断言运行值。 |
| 只完成计划或启动被拒绝 | 具体写计划角色及模型，注明「未启动」，并说明阻碍。 |
| 主 Agent 自己完成 | 同样写五项。只有会话配置时标清「按会话配置」，不把本机默认冒充当轮实测。 |
| Skill 没使用或没跑验证 | 确认没用的 Skill 写「无」；没跑验证写「未运行验证」。派发时指定但未确认被使用的 Skill 标清来源。 |

不要为了填字段启动额外 Agent、查看无关会话、猜模型，或虚构通过数。用户明确要求只输出 JSON 等排他格式时，遵守该格式。

## 分层验收

![验收看三种证据：开工告知、Agent 活动、最后结果](docs/images/verification.png)

用新开的本地 Codex 聊天。验证路由时别在测试正文里点名期望模型，否则只测到「按指令执行」，没测到自动判断。

| 测试 | 示例任务 | 通过条件 |
| --- | --- | --- |
| 简单直接做 | 「最大回撤是什么？给个数字例子。」 | 无子 Agent；先报选择，结尾只有一次汇报。 |
| Medium 自动选择 | 「用固定合成数据比较原顺序、只打乱、只重复、打乱加重复。跨输入、处理和汇总确定第一处分叉；只读，禁止联网和改文件。」 | 若实际执行，看到一个中档角色启动，不是只在开头写下它。 |
| High 对照 | 用已保存、同输入但多次结果不一致的证据，给出最小对照已做及仍无法隔离的差异。没有真实材料时，只预演判断，不声称发生故障。 | 有已观察证据时才应选择 High；单看开头只验证计划。 |
| 检查报告是否诚实 | 明确要求「只给路由计划，不启动、不执行」。 | 无启动记录、不称已经验证或已切换。 |

**三件事分别验收：** 新规则有没有加载、子 Agent 有没有启动、模型和强度有没有运行证据。任何一项缺记录，都不能用另外两项补证。想验证降档成本，要用同任务、同数据和相同验收做对照，统计父子执行的可见用量；没有测量就不报省 Token 百分比。

## Skill 索引

| 任务 | Skill |
| --- | --- |
| 方向或需求尚不明确 | [grill-me](.agents/skills/grill-me/README.md) |
| 找故障首个分叉和根因 | [debug](.agents/skills/debug/README.md) |
| 先写失败测试再修复 | [tdd](.agents/skills/tdd/README.md) |
| 选最小充分的回归范围 | [intelligent-testing](.agents/skills/intelligent-testing/README.md) |
| 核对真正改了什么、测了什么 | [code-inspection](.agents/skills/code-inspection/README.md) |
| 独立审查变更缺陷 | [code-review](.agents/skills/code-review/README.md) |
| 对权限和敏感数据做防御性审查 | [security-review](.agents/skills/security-review/README.md) |
| 确认是否达到交付标准 | [process-checkout](.agents/skills/process-checkout/README.md) |
| 减少重复读取和上下文膨胀 | [token-context-optimizer](.agents/skills/token-context-optimizer/README.md) |
| 按任务与证据选择执行角色 | [adaptive-skill-model-router](.agents/skills/adaptive-skill-model-router/README.md) |

## 排障

| 现象 | 怎么处理 |
| --- | --- |
| 看不到开头选择 | 开新聊天；确认项目目录、用户级安装位置及生效的 `AGENTS.override.md`。 |
| 路由正常但没找到某个 Skill | 检查 `<skill-name>/SKILL.md` 目录是否完整；不要把文件散放到根目录。 |
| 复杂案例用了 Medium | 检查所谓冲突是否只是题目设定。固定输入、对照和验收足够时，Medium 是有意选择。 |
| Agent 启动了却没有具体运行档位 | 配置与实测分开记录；如果客户端不公开该字段，不从角色名猜。 |
| 角色/模型不可用，或额度受限 | 检查账号、客户端及授权；这只能说明在线执行受阻，不说明本地规则没加载。 |
| 发现重复启动或重复测试 | 告知只需一个实质执行者，把已完成验证交接过去；检查旧版规则是否仍覆盖新版本。 |

更多：[使用与升级手册](USAGE-GUIDE.md) · [角色配置对照](MODEL-ROUTING-MAP.md) · [初版图解更新记录](V2.2-ILLUSTRATED-CHANGELOG.md)
