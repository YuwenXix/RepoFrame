# 新项目 Agent 规则套件

本套件参考 Cindy 的组织方式：根目录 `AGENTS.md` 负责通用规则和按需导航，具体工程、产品和设计文档放在 `docs/`，模块专属入口放在对应模块目录。

## 快速开始

1. 将本目录中的 `AGENTS.md`、`CLAUDE.md` 和 `docs/` 复制到新项目根目录。目标已有同名文件时先比较合并，保留原有内容。
2. 按[初始化指南](docs/agent-guide/BOOTSTRAP.md)填写项目事实、验证命令和规则索引。未知项标为“待确认”，不要猜测命令或路径。
3. 使用支持 `AGENTS.md` 的工具工作；Claude Code 可通过根 `CLAUDE.md` 引用统一入口。其他工具的加载方式以其实际支持为准。
4. 有独立边界的模块可复制[模块模板](docs/agent-guide/templates/module-AGENTS.md)到该模块，命名为 `AGENTS.md`，并登记到根入口。
5. 按需增加专题，在根入口注明触发条件与正文链接；随项目变化维护文档。

```text
项目根目录/
├── AGENTS.md                          # 通用规则与触发索引
├── CLAUDE.md                          # Claude Code 引用入口
└── docs/
    ├── dev-rules/
    │   ├── repo-map.md                # 行为、代码和测试导航
    │   └── engineering-conventions.md # 工程与交付规则
    ├── product-rules/
    │   └── product-principles.md      # 产品与行为规则
    ├── design-rules/
    │   └── DESIGN.md                  # 界面与内容规则
    └── agent-guide/
        ├── BOOTSTRAP.md               # 初始化与维护指南
        └── templates/                 # 模块入口和专题模板
```

规则是可用的起点，项目专属事实、命令与约束需要初始化后补全。已有 `docs/` 时按文件合并，避免覆盖原有文档。
