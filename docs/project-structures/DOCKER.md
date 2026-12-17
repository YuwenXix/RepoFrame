# Docker 快速部署

四套工程共用同一条访问路径。生成的内容只验证前后端通信，默认无数据库、账号系统和业务数据。适合本机试跑与单机集成验证。

```text
浏览器 → 127.0.0.1:8080 → web:80（Nginx）
                           ├── /           → Vite 生成的静态文件
                           ├── /orders/42  → index.html，交给前端路由
                           └── /api/*      → api:8000/api/*，保留原路径
```

前端只请求相对路径 `/api/...`。容器间使用服务名 `api`，后端监听所有容器网卡的 8000 端口。主机只发布 Web 回环端口。修改 API 前缀时同步修改浏览器请求、[代理配置](templates/shared/frontend/nginx.conf.tpl)、后端路由和 [Compose 健康检查](templates/shared/compose.yaml.tpl)。

## 启动、验收、停止

按[选型表](README.md)生成工程，以下命令全部在生成目录执行。

```sh
docker compose config --quiet
docker compose up --build --wait
docker compose ps
```

1. 打开 [首页](http://127.0.0.1:8080/)，检查页面由“正在连接…”变为“前后端已连通”。
2. 打开 [健康接口](http://127.0.0.1:8080/api/health)，应返回 `{"status":"ok"}`。再刷新 [深层路径](http://127.0.0.1:8080/orders/42)，应返回前端页面。示例未实现订单业务。
3. 变更后重复构建启动。停止并移除本项目容器和网络用 `docker compose down`。不附加删除卷参数。

[Compose 的等待选项](https://docs.docker.com/reference/cli/docker/compose/up/)结合 Web 健康检查验证代理与 API。静态文件及浏览器脚本仍需单独验收。

| 现象 | 先检查 |
| --- | --- |
| 8080 被占用 | 在生成目录的 `.env` 中设置 `WEB_PORT=18080`，重新启动并访问新端口。 |
| 构建依赖失败 | 执行 `docker compose build web` 或 `docker compose build api`，定位镜像、包仓库或编译错误。 |
| 启动超时或 502 | 执行 `docker compose logs --tail=100 api web`，检查 API 是否启动、端口是否一致。 |
| API 返回 HTML 或 404 | 对照 [Nginx 代理规则](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_pass)，检查路径前缀是否漏掉或重复。 |

## 接入真实项目时

- 已有项目先核实构建上下文、包管理器、锁文件、静态输出目录和监听端口。样例选择性复制源码，增加构建所需路径时同步调整 Dockerfile。前端镜像只包含静态产物，不含开发服务器。
- 首次试跑使用示例依赖。正式使用时按项目策略更新版本，生成并提交锁文件，固定基础镜像并跑测试。Node 构建检测到 `package-lock.json` 后使用 `npm ci`。Vite 构建未执行类型检查。
- 需要持久化时再引入数据库。给数据库使用独立命名卷，仅在内部网络提供服务，凭证由运行环境注入。按[启动依赖说明](https://docs.docker.com/compose/how-tos/startup-order/)等待数据库健康，完成迁移后再启动 API。验证重启后数据仍在，并检查备份恢复。
- 部署到外网前单独落实域名、TLS、认证授权、日志、资源限制和回滚。不要把凭证编进前端包或镜像。
