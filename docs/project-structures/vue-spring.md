# Vue 3 + Spring Boot · 事务型后台

适合已有 Java 体系和多业务域的管理系统。后端使用 Java 21 与 Maven，按业务划包，再按职责拆分。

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
│       ├── modules/orders/ [+]
│       │   ├── OrderEditor.vue       # 订单编辑交互
│       │   └── api.ts                # 订单 API
│       └── components/ [+]           # 跨业务可复用组件
└── backend/
    ├── Dockerfile
    ├── pom.xml
    └── src/
        ├── main/
        │   ├── java/com/example/api/
        │   │   ├── Application.java  # 引导类和示例健康接口
        │   │   └── order/ [+]
        │   │       ├── web/OrderController.java
        │   │       ├── web/CreateOrderRequest.java
        │   │       ├── application/OrderService.java
        │   │       ├── domain/Order.java
        │   │       ├── domain/OrderRepository.java
        │   │       └── persistence/JdbcOrderRepository.java
        │   └── resources/
        │       ├── application.properties
        │       └── db/migration/ [+]
        └── test/java/com/example/api/order/OrderServiceTest.java [+]
```

## 增加“创建订单”

1. 订单编辑器通过本模块的 `api.ts` 请求 `POST /api/orders`，控制器把请求对象转换为业务输入。
2. 应用服务协调事务，订单对象维护业务约束，仓储接口由持久化层实现。控制器不直接写表，其他模块通过服务调用。
3. 示例只带 Web 依赖。需要持久化时再选择数据访问库、驱动与迁移工具，配置事务并验证部分写入失败可回滚。修改 Maven 产物名时同步 Dockerfile 的 `api.jar`。

## 本机试跑

从模板仓库根目录执行，目标目录必须尚不存在。

```sh
python docs/project-structures/init.py vue-spring demo-vue-spring
cd demo-vue-spring
docker compose up --build --wait
```

检查 [首页](http://127.0.0.1:8080/) 和 [API](http://127.0.0.1:8080/api/health)。停止用 `docker compose down`。详见[部署与排错](DOCKER.md)。
