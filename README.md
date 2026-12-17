# 新旧项目通用的 Agent 协作模板

沿用 Cindy 的规则组织方式。根目录 `AGENTS.md` 负责按任务导航，工程、产品和设计规则各自维护，模块只补充自己的约束。

## 快速开始

1. 把 `AGENTS.md`、`CLAUDE.md` 和 `docs/` 引入目标项目。目标已有同名文件时逐项比较合并，保留原有约束和有用的链接。也可以把模板路径交给有权访问两个目录的 Agent，请它完成合并。
2. 在目标项目打开会话，确认工具能读取根入口。支持 `AGENTS.md` 的工具从这里开始，`CLAUDE.md` 默认通过 `@AGENTS.md` 引用它。无法自动加载时，在首条消息中明确要求阅读。
3. 选一句开场，把方括号内容换成你的目标。Agent 根据项目证据选择流程，你无需先填完所有表格。只有在工具读取规则并开始任务后，接入流程才会执行。

### 从想法开始

> 先读 AGENTS.md。我想让 [哪类用户] 能 [做一件事]。先和我确定第一版做到哪里、哪些不做、如何验收。给出你的建议，等我确认范围后再开始实现。

### 接管已有项目

> 先读 AGENTS.md，接管这个仓库。请自行梳理结构、业务入口、依赖和验证方式，更新仓库地图与规则，整理冲突文档。把确实需要我决定的业务边界集中问我。本轮不改生产代码。

### 在难维护的模块上继续开发

> 先读 AGENTS.md。我需要在 [模块] 实现 [用户行为]。如果直接加功能会复制规则或加深耦合，请先在相关范围内建立行为基线，理清职责和依赖，迁移并验证一条真实路径，再接入需求。涉及外部契约变化或扩大迁移范围时先与我确认。

## 前后端分离与 Docker 快速部署

[项目结构库](docs/project-structures/README.md)包含 [Vue + FastAPI](docs/project-structures/vue-fastapi.md)、[React + NestJS](docs/project-structures/react-nest.md)、[Vue + Spring Boot](docs/project-structures/vue-spring.md)、[React + Go](docs/project-structures/react-go.md)。每套都有目录职责、功能落点和[部署步骤](docs/project-structures/DOCKER.md)。

> 先读 AGENTS.md。根据我的需求和现有技术栈，从结构库选一套，说明理由和第一个功能放在哪里。新项目先验证 Docker 连通，旧项目先给出现有路径和目标职责的对应关系。

## 如何判断接入有效

| 用一个真实任务检查 | 预期结果 |
| --- | --- |
| 新项目只给一句产品想法 | Agent 提出可验收的首版范围，说明取舍，和你确认关键未知项。 |
| 成熟项目首次接入 | 能从用户行为找到真实入口、其他调用方和验证方式，区分已运行与仅从配置读到的命令。 |
| 两处实现同一规则，文档说法还不同 | 能指出差异及证据，区分历史兼容与缺陷，说明新代码归属、现有调用方如何迁移和回退。 |
| 下次会话只修一个局部问题 | 复用已有结论，只核实相关范围，无需重新讨论整个项目。 |

## 文件导航

- [根入口](AGENTS.md)和[接入与共创指南](docs/agent-guide/BOOTSTRAP.md)说明何时盘点、提问和落地。
- [结构与文档整理指南](docs/agent-guide/LEGACY.md)说明如何逐步迁移、处理冲突和保留历史依据。
- [仓库地图](docs/dev-rules/repo-map.md)和[工程规则](docs/dev-rules/engineering-conventions.md)记录项目边界、真实路径和验证方式。
- [产品规则](docs/product-rules/product-principles.md)和[设计规则](docs/design-rules/DESIGN.md)记录业务约束与体验要求。
- [模块入口模板](docs/agent-guide/templates/module-AGENTS.md)和[专题模板](docs/agent-guide/templates/topic-rule.md)按需使用，在根入口登记触发条件和链接。
