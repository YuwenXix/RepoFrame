# React + NestJS · 按业务模块组织

适合 TypeScript 团队维护多功能工作台。前后端分别构建，以 API 契约衔接。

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
│       ├── features/orders/ [+]
│       │   ├── OrderForm.tsx         # 订单专属交互
│       │   ├── api.ts                # HTTP 请求
│       │   └── types.ts              # 浏览器使用的契约类型
│       └── shared/http.ts [+]        # 通用请求与错误处理
└── backend/
    ├── Dockerfile
    ├── package.json
    ├── tsconfig.json
    ├── src/
    │   ├── main.ts                   # 启动和全局 api 前缀
    │   ├── app.module.ts [+]         # 从 main.ts 移出根模块
    │   └── orders/ [+]
    │       ├── orders.module.ts      # 注册依赖和导出接口
    │       ├── orders.controller.ts  # HTTP 入口
    │       ├── dto/create-order.ts   # 传输对象
    │       ├── orders.service.ts     # 业务操作
    │       └── orders.repository.ts  # 订单读写
    └── test/orders.e2e-spec.ts [+]
```

## 增加“创建订单”

1. 页面引用订单表单，表单经同模块的 `api.ts` 请求 `POST /api/orders`。不要从前端导入后端实体。
2. 根模块导入订单模块。控制器用 `@Controller('orders')`，全局已添加 `api`。显式校验输入，TypeScript 类型本身无法校验网络请求。
3. 控制器调用服务，服务调用仓储。其他模块通过导出的服务访问订单。验证正常创建、无效输入拒绝和失败时没有写入。

## 本机试跑

从模板仓库根目录执行，目标目录必须尚不存在。

```sh
python docs/project-structures/init.py react-nest demo-react-nest
cd demo-react-nest
docker compose up --build --wait
```

检查 [首页](http://127.0.0.1:8080/) 和 [API](http://127.0.0.1:8080/api/health)。停止用 `docker compose down`。详见[部署与排错](DOCKER.md)。
