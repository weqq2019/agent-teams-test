# 变更日志

记录每次迭代的变更内容，由项目经理在验收通过后更新。

---

## 2026-03-10 — TASK-20260310-002 仪表盘+产品列表+用户信息页+路由系统

### 新增
- **前端**：引入 vue-router@4，添加路由系统和3个新页面
  - `frontend/src/router/index.ts` — 路由配置（/login, /dashboard, /products, /profile）+ 登录守卫
  - `frontend/src/components/MainLayout.vue` — 主布局（深色侧边栏 + 顶部栏 + 内容区）
  - `frontend/src/views/DashboardView.vue` — 仪表盘页（4个统计卡片）
  - `frontend/src/views/ProductsView.vue` — 产品列表页（表格展示）
  - `frontend/src/views/ProfileView.vue` — 用户信息页
  - 登录成功后 router.push('/dashboard')，token 存入 localStorage
  - 未登录访问其他页面自动跳转 /login
- **后端**：新增3个 GET 接口（硬编码假数据）
  - `GET /api/dashboard` — 看板统计数据
  - `GET /api/products` — 产品列表（支持 page/size/keyword 分页过滤）
  - `GET /api/user/profile` — 用户信息

---

## 2026-03-10 — TASK-20260310-001 简单登录页面

### 新增
- **前端**：Vue3 + TypeScript + Vite 登录页面
  - `frontend/src/components/LoginView.vue` — 登录表单组件（用户名/密码/登录按钮）
  - 登录成功欢迎页、失败提示、网络错误处理、loading 状态、空输入校验
  - Vite 开发代理 /api → localhost:8000
- **后端**：FastAPI 登录接口
  - `backend/main.py` — POST /api/login，硬编码测试账号 admin/123456
  - CORS 全开，响应格式按 API 契约（code/message/data）
  - `backend/requirements.txt` — fastapi, uvicorn, pydantic
- **运维**：Docker 容器化部署
  - `devops/frontend.Dockerfile` — 多阶段构建（Node 20 + Nginx）
  - `devops/backend.Dockerfile` — Python 3.11 + uvicorn
  - `devops/docker-compose.yml` — 一键启动前后端
  - `devops/nginx.conf` — 反向代理 /api/ → backend:8000，SPA fallback
