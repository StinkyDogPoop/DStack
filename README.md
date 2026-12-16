# DStack

DStack 是一套面向 Codex 的跨项目开发工作流。给出目标和验收条件后，主智能体选择任务路径，按需委派子任务，并在最终版本上验证结果。

例如，用户反馈“提醒延迟设成 0 分钟后，系统仍然等了 15 分钟”。DStack 会先通过公开入口复现问题，写一个能捕获零值错误的测试，确认失败后再修改实现。交付时还要验证未设置延迟时仍使用原来的默认值。

## 安装

将仓库克隆到 Codex 的用户技能目录。下面的命令使用默认的 Codex 主目录。

```sh
git clone https://github.com/StinkyDogPoop/DStack.git "$HOME/.codex/skills/dstack"
```

如果设置了 `CODEX_HOME`，请将目标改为该目录下的 `skills/dstack`。已有同名技能时先核对来源和本地改动，避免覆盖。

**行为开发与缺陷修复依赖独立的 `tdd` 技能。** 本仓库只提供 DStack。使用前请确认 Codex 能找到 `tdd`，其他[专项技能](references/skills.md)按需配置。

## 使用

在 Codex 的项目会话中，可以先调研，再单独要求修复。

```text
$dstack 只读分析重复请求为什么会生成两条记录，给出证据。
$dstack 修复这个问题。相同请求只能生成一条记录，不同请求仍可分别提交。
```

若希望开发任务默认使用 DStack，可将以下片段追加到用户级或项目级 `AGENTS.md`，保留原有约定。

```markdown
## DStack 跨项目开发

软件项目的调研、设计、实现、审查和交付默认使用 $dstack。只读问题保持只读。
新增或修改行为、修复缺陷时使用 tdd，每轮一个行为，先确认预期失败，再做最小实现并复验。
纯重构先锁定正确行为。为罕见风险增加防护前，说明触发条件、概率与依据并取得确认。
适合并行或独立复核时，按 DStack 的模型表和当前可用能力选择子模型与推理强度。
每个行为由同一负责人完成红绿循环，主智能体负责最终集成验收。
```

## 工作流索引

| 入口 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 按目标选择任务路径和专项技能 |
| [工程原则](principles/engineering.md) | 20 条原则，覆盖实现、建模、可靠性和验证 |
| [任务路径](playbooks/workflows.md) | 10 类任务，区分行为变更、纯重构、只读审查和交付 |
| [协作协议](orchestration/protocol.md) | 划分写入范围、同步公共契约、交接和独立验收 |
| [模型调度](orchestration/model-routing.md) | 按难度、风险和可用能力选择模型与推理强度 |
| [提交检查](verification/commits.md) | 按项目明文规范检查提交，无专门格式时使用 Conventional Commits。默认标题检查器使用 Python 3，无需安装 Git 钩子 |
| [质量门禁](verification/quality.md) | 检查范围、设计、实现、验证证据和交付权限 |
| [持续改进](evolution/feedback.md) | 用实际场景检验规则是否改变了开发行为 |

[模型表](orchestration/model-profiles.yaml) 供主智能体委派时读取。实际模型、推理档位和并行能力取决于当前环境。没有合适的子智能体时，主智能体可以直接执行并说明验证限制。

部分设计思路参考了 Lauren Tan 的 [PStack](https://github.com/cursor/plugins/tree/main/pstack)。
