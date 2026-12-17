# React + Go · 独立 API 服务

适合运维控制台、工具服务及希望单独编译后端的项目。示例只用 Go 标准库。

标有 `[+]` 的文件或整棵子目录按需添加，其余为生成器提供的主要文件。

```text
project/
├── compose.yaml                      # web + api
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf                    # 静态页面和 /api/ 代理
│   ├── package.json
│   ├── vite.config.ts
│   ├── index.html
│   └── src/
│       ├── main.ts                   # 挂载应用
│       ├── App.tsx                   # 根组件
│       ├── health.ts                 # 连通检查
│       ├── pages/OrdersPage.tsx [+]  # 路由页面
│       └── features/orders/ [+]
│           ├── OrderList.tsx         # 订单列表
│           └── api.ts                # 列表查询
└── backend/
    ├── Dockerfile
    ├── go.mod
    ├── go.sum [+]                    # 新增外部依赖后生成
    ├── cmd/api/main.go               # 路由、装配、启动
    ├── internal/ [+]
    │   ├── orders/
    │   │   ├── handler.go            # HTTP 编解码
    │   │   ├── service.go            # 查询规则和所需接口
    │   │   ├── service_test.go       # 业务单测
    │   │   └── handler_test.go       # HTTP 测试
    │   └── postgres/orders.go        # 按需实现存储接口
    └── migrations/ [+]
```

## 增加“查询订单”

1. 列表通过 `api.ts` 请求 `GET /api/orders`。在 `main.go` 注册处理器并注入依赖。
2. 处理器解析分页参数，服务校验访问范围并调用存储接口。存储实现接收请求上下文，避免把业务逻辑堆进启动文件。
3. 添加 `internal/` 后，在 Dockerfile 的编译步骤前增加 `COPY internal ./internal`。有外部依赖后同时复制 `go.sum`。在 `backend/` 下用 `go test ./...` 覆盖分页越界和空列表，再重建镜像。

## 本机试跑

从模板仓库根目录执行，目标目录必须尚不存在。

```sh
python docs/project-structures/init.py react-go demo-react-go
cd demo-react-go
docker compose up --build --wait
```

检查 [首页](http://127.0.0.1:8080/) 和 [API](http://127.0.0.1:8080/api/health)。停止用 `docker compose down`。详见[部署与排错](DOCKER.md)。
