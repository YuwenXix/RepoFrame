# 前后端分离项目结构库

**先选一行，只读这一套和[部署说明](DOCKER.md)。** 这些是参考结构。盘点目标仓库时排除本目录的模板文件，不把它们当作真实技术栈或运行入口。

| 已知条件 | 结构树 | 生成参数 |
| --- | --- | --- |
| Python 团队、数据处理、内部工具 | [Vue 3 + FastAPI](vue-fastapi.md) | `vue-fastapi` |
| 前后端使用 TypeScript、按功能拆模块 | [React + NestJS](react-nest.md) | `react-nest` |
| 已有 Java 体系、事务型业务、管理后台 | [Vue 3 + Spring Boot](vue-spring.md) | `vue-spring` |
| Go 服务、独立编译的 API、运维控制台 | [React + Go](react-go.md) | `react-go` |

## Agent 执行顺序

1. 先确认首个可验收行为。优先匹配现有技术栈和用户约束。新项目没有偏好时，给出一个建议并说明理由。需要服务端渲染、多端客户端或独立仓库时，重新评估部署边界。
2. 读选中结构树。区分最小工程和后续扩展。先说清首个页面、API、业务规则、数据访问和测试分别放哪里。把“订单”换成实际业务名。
3. **新项目**获准实施后在新目录生成最小工程，先验证连通，再逐步添加业务文件。若项目根目录已建好，在临时目录生成后逐项合并，避免把演示项目嵌进正式项目。**旧项目**沿用原入口，列出“当前路径 → 目标职责 → 如何验证”，按[整理指南](../agent-guide/LEGACY.md)逐步改造。不要覆盖原项目或为了对齐树形图改名。
4. 完成后把实际路径写入[仓库地图](../dev-rules/repo-map.md)，把验证过的部署命令写入[工程规则](../dev-rules/engineering-conventions.md)。不要把计划中的目录登记成现状。

## 试跑一套

从含有本模板的仓库根目录执行。只需 Python 3.9+、可运行 Linux 容器的 Docker 和支持 `--wait` 的 Compose。首次构建需要联网。

```sh
python docs/project-structures/init.py vue-fastapi demo-orders
cd demo-orders
docker compose up --build --wait
```

打开 [本机首页](http://127.0.0.1:8080/)，应看到“前后端已连通”。结束后在同一目录执行 `docker compose down`。换组合时替换生成参数和目录名。端口冲突、数据库扩展及排查方法见[部署说明](DOCKER.md)。

[生成器](init.py)只复制共享模板与选中组合，去掉文件的 `.tpl` 后缀。它拒绝已有目录，不安装依赖、不执行 Docker、不复制本套规则。正式新建仓库时，按[接入指南](../agent-guide/BOOTSTRAP.md)另行合并根规则和文档。
