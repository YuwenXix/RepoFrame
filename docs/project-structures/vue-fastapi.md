# Vue 3 + FastAPI · 小型业务应用

适合 Python 内部工具、数据处理和轻量管理后台。按页面和资源组织，先让一个功能从界面跑到 API。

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
│       ├── App.vue                   # 根组件
│       ├── health.ts                 # 连通检查
│       ├── pages/OrdersPage.vue [+]  # 路由页面
│       ├── components/OrderForm.vue [+]
│       └── api/orders.ts [+]         # 封装订单 HTTP 请求
└── backend/
    ├── Dockerfile
    ├── requirements.txt
    ├── app/
    │   ├── main.py                   # 创建应用、注册路由
    │   ├── routers/orders.py [+]     # 参数校验和 HTTP 状态
    │   ├── schemas/order.py [+]      # 请求和返回模型
    │   ├── services/orders.py [+]    # 下单规则
    │   └── repositories/orders.py [+] # 数据库读写
    ├── migrations/ [+]               # 采用数据库后添加
    └── tests/test_orders.py [+]
```

## 增加“创建订单”

1. 页面组合表单，调用 `api/orders.ts` 发出 `POST /api/orders`。表单校验只负责提示。
2. 在 `main.py` 注册路由，路由解析请求后调用服务。服务判断能否下单，持久化时通过仓储写入。批量导入也调用服务。
3. 验证合法输入创建成功，数量为零时返回校验错误且未写入。测试工具和数据库驱动按需加入依赖。

模块增多后，可把同一业务的路由、模型和服务收拢到 `app/orders/`。不要在两种位置各留一份实现。

## 本机试跑

从模板仓库根目录执行，目标目录必须尚不存在。

```sh
python docs/project-structures/init.py vue-fastapi demo-vue-fastapi
cd demo-vue-fastapi
docker compose up --build --wait
```

检查 [首页](http://127.0.0.1:8080/) 和 [API](http://127.0.0.1:8080/api/health)。停止用 `docker compose down`。详见[部署与排错](DOCKER.md)。
