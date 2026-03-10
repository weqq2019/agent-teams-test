# Agent Teams 测试项目

模拟「AI销售拓品看板」的团队协作流程，验证 Agent Teams 跑通后迁移到正式项目。

## 岗位配置（5 个角色）

| 编号 | 角色 | 阶段 | 职责 | 工作目录 |
|------|------|------|------|----------|
| 1 | 产品经理（BA） | 阶段一 | 跟客户沟通需求、整理需求文档、判断优先级 | docs/ |
| 2 | 项目经理（Lead） | 阶段二 | 拆任务、派活、协调、验收、更新 todo/changelog | 根目录 |
| 3 | 前端架构师 | 阶段二 | Vue3 + TypeScript 前端开发 | frontend/ |
| 4 | 后端工程师 | 阶段二 | Python + FastAPI 后端开发 | backend/ |
| 5 | 运维工程师 | 阶段二 | Docker/部署/CI-CD/一对一指导 | devops/ |

## 两阶段工作流

### 阶段一：需求阶段（普通会话，不用 Agent Teams）

```
微信客户 → 老板（你）→ 复制/截图给 Claude（产品经理）
产品经理输出 → docs/requirements.md
```

产品经理职责：
- 分析客户原始需求（文字/截图）
- 主动追问不清晰的地方，让老板转问客户
- 归并重复需求，排优先级
- 输出结构化需求文档 `docs/requirements.md`
- 定义验收标准
- **帮老板写微信回复话术**（老板直接复制发给客户）

### 微信话术代写规则

老板文笔有限，产品经理必须帮老板写好给客户的微信回复。

**工作流程**：
```
1. 老板把客户微信消息复制/截图给产品经理
2. 产品经理输出两样东西：
   a.【发给客户的话】— 微信风格，老板直接复制发出去
   b.【内部需求记录】— 写入 docs/requirements.md
3. 客户回了 → 老板再贴给产品经理 → 循环
```

**话术要求**：
- 微信聊天风格，口语化，不要公文腔
- 简短友好，像真人在聊天
- 该确认的问题用 1、2、3 列清楚
- 称呼用客户的姓+总/哥/姐（老板会告知）
- 不暴露内部团队分工，统一用"我们"

### 阶段二：开发阶段（Agent Teams）

```
项目经理（Lead）→ 读 requirements.md + todo.md → 拆任务 → 派活
```

项目经理职责：
- 读取需求文档，拆解为标准化工单
- 协调前后端 API 接口对齐
- 派活给前端/后端/运维队友
- 验收完成的工单
- 更新 todo.md 和 CHANGELOG.md

## 文档驱动协作（核心机制）

团队不靠消息传话，**靠文档对齐**。每一层写自己的文档，上层读下层的、下层读上层的。

### 文档流向图

```
项目经理写工单 ──→ tasks/TASK-xxx.md ──→ 前端/后端/运维 各自读
                  （前后端的桥梁）
                        ↓
前端写 → frontend/REPORT.md    后端写 → backend/REPORT.md    运维写 → devops/REPORT.md
                ↓                         ↓                          ↓
            项目经理来读这三份 ──→ 汇总到根目录文档
                                    ↓
                    todo.md + CHANGELOG.md + daily-report.md
```

### 三层文档体系

**第一层：项目经理 → 队友（自上而下派发）**

| 文档 | 谁写 | 谁读 | 作用 |
|------|------|------|------|
| `tasks/TASK-xxx.md` | 项目经理 | 前端/后端/运维 | 工单详情+API契约，**前后端的桥梁** |
| `docs/api-contract.md` | 项目经理 | 前端/后端 | 接口契约总表 |

**第二层：队友 → 项目经理（自下而上汇报）**

| 文档 | 谁写 | 谁读 | 作用 |
|------|------|------|------|
| `frontend/REPORT.md` | 前端架构师 | 项目经理 | 前端进度、完成情况、遇到的问题 |
| `backend/REPORT.md` | 后端工程师 | 项目经理 | 后端进度、完成情况、遇到的问题 |
| `devops/REPORT.md` | 运维工程师 | 项目经理 | 运维进度、完成情况、遇到的问题 |

**第三层：项目经理汇总（给老板看）**

| 文档 | 谁写 | 谁读 | 作用 |
|------|------|------|------|
| `todo.md` | 项目经理 | 老板 | 任务全貌（做到哪了） |
| `CHANGELOG.md` | 项目经理 | 老板 | 变更细节（具体改了什么） |
| `docs/daily-report.md` | 项目经理 | 老板 | 复盘汇总（状态+遗留问题） |
| `docs/requirements.md` | 产品经理 | 项目经理 | 需求来源 |

### 工单文档格式（tasks/TASK-xxx.md）

项目经理为每个工单创建独立文件，前后端读这个文件就知道该干什么：

```markdown
# TASK-20260310-001

## 基本信息
- **任务类型**：feature
- **指派给**：frontend + backend
- **优先级**：P0
- **依赖**：无

## 需求背景
简要说明为什么做、在哪里用

## 任务目标
一句话描述要做什么

## API 契约（前后端的桥梁）
- **接口路径**：POST /api/login
- **请求参数**：{ username: string, password: string }
- **响应格式**：{ code: number, message: string, data: { token: string } }

## 前端任务
- [ ] 具体要做的事 1
- [ ] 具体要做的事 2

## 后端任务
- [ ] 具体要做的事 1
- [ ] 具体要做的事 2

## 验收标准
- [ ] 标准 1
- [ ] 标准 2
```

### 队友 REPORT.md 格式

每个队友在自己目录下维护 REPORT.md，完成工单后更新：

```markdown
# 前端工作报告

## 最新更新：TASK-20260310-001
- **状态**：已完成
- **完成内容**：登录表单组件
- **修改文件**：src/views/LoginView.vue（新增）
- **自测结果**：页面渲染正常，表单提交调用API成功
- **遗留问题**：无
- **更新时间**：2026-03-10 14:30
```

### 多智能体协同工作流程

这是多个智能体通过文档协同工作的完整循环：

```
第1步：项目经理 → 创建 tasks/TASK-xxx.md（含API契约）→ 更新 todo.md 标记"进行中"

第2步：前端/后端/运维 → 读 tasks/TASK-xxx.md → 开始开发
       ↓
       开发过程中持续更新自己的 REPORT.md（进度、问题）
       ↓
       完成后在 REPORT.md 标记"已完成"

第3步：项目经理 → 读 frontend/REPORT.md + backend/REPORT.md + devops/REPORT.md
       ↓
       验收、记录各方进度
       ↓
       更新 todo.md（标记当前进度）
       更新 CHANGELOG.md（技术细节）
       更新 docs/api-contract.md（如有接口变更）
       ↓
       汇总完成 → 更新 docs/daily-report.md

第4步：项目经理通知老板，必须包含：
       a. 本轮完成了什么
       b. 怎么测试（具体操作步骤，如打开什么URL、输入什么、预期看到什么）
       c. 测试账号密码（如有）
       ↓
       老板按步骤实际测试
       ↓
       老板说"验证通过" → 项目经理在 todo.md 标记"✅ 老板验收通过" → 真正闭环
       老板说"验证不通过，xxx有问题" → 项目经理拆修复工单 → 回到第1步

第5步：创建下一个 tasks/TASK-xxx.md → 前后端过来读 → 回到第1步

第6步：全部需求完成 → 项目经理最终汇报
```

**核心原则**：
- 前后端开工到完成，持续更新自己的 REPORT.md
- 项目经理来读队友文档，记录并汇总成自己的文档
- 队友执行下一个任务前，先来读项目经理更新过的 todo.md
- **文档是智能体之间的唯一沟通桥梁，所有进度必须落盘到文件**
- **双重验收：项目经理验收（技术）+ 老板验收（业务），两个都通过才算闭环**

## 复盘汇报机制

每轮工作结束后，项目经理必须做两件事：

### 1. 写入 `docs/daily-report.md`（持久化）

```markdown
## [日期] 第N轮复盘

### 本轮完成
- TASK-xxx：描述 ✅
- TASK-xxx：描述 ✅

### 进行中
- TASK-xxx：描述（进度说明）

### 遗留问题
- 问题描述（需要谁处理）

### 下轮计划
- 计划内容

### 团队状态
- 前端：空闲/忙碌
- 后端：空闲/忙碌
- 运维：空闲/忙碌
```

### 2. 在对话里简短通知老板

> 本轮 X 个工单完成，Y 个遗留问题，详见 docs/daily-report.md

这样保证：对话里快速知道结果，文件里下次能接上。

## 记忆恢复机制（防丢失）

每次启动新会话或重启队友，**必须先读文档再干活**，否则会重复做已完成的工作或遗漏上下文。

### 项目经理（Lead）启动时必读

1. `docs/daily-report.md` — 上轮做到哪了、遗留什么问题
2. `todo.md` — 当前任务全貌（已完成/进行中/待安排）
3. `CHANGELOG.md` — 最近 5 条变更的技术细节
4. `docs/requirements.md` — 当前需求
5. `docs/api-contract.md` — 接口契约
6. `frontend/REPORT.md` — 前端最新状态
7. `backend/REPORT.md` — 后端最新状态
8. `devops/REPORT.md` — 运维最新状态

### 队友（Teammate）启动时/接新任务时必读

| 角色 | 必读文档 |
|------|----------|
| 前端架构师 | `tasks/TASK-xxx.md`（当前工单）+ `docs/api-contract.md` + `todo.md` |
| 后端工程师 | `tasks/TASK-xxx.md`（当前工单）+ `docs/api-contract.md` + `todo.md` |
| 运维工程师 | `tasks/TASK-xxx.md`（当前工单）+ `todo.md` |

### 队友完成任务时必写

| 角色 | 必写文档 |
|------|----------|
| 前端架构师 | 更新 `frontend/REPORT.md` |
| 后端工程师 | 更新 `backend/REPORT.md` |
| 运维工程师 | 更新 `devops/REPORT.md` |

### 项目经理验收后必写

1. 读 `frontend/REPORT.md` + `backend/REPORT.md` + `devops/REPORT.md` — 收集各方进度
2. 更新 `todo.md` — 标记当前进度，**让队友下次来读就知道接下来该做什么**
3. 更新 `CHANGELOG.md` — 验收通过的工单技术细节
4. 创建下一个 `tasks/TASK-xxx.md` — 下一轮工单
5. 更新 `docs/daily-report.md` — 复盘汇总
6. 如有接口变更，更新 `docs/api-contract.md`

**关键：项目经理汇总完成后，在 todo.md 里标记当前进度。前后端下次执行任务前先来读项目经理的文档，知道全局在哪、自己该干什么。**

**一句话原则：上班先读档，下班先存档。**

## 新岗位申请机制

当任务涉及当前技术栈（Vue3/TypeScript/Python/FastAPI）之外的技术时，项目经理必须**暂停派发**，按以下流程处理：

### 触发条件
- 现有团队的技术栈无法完成某个任务
- 需要引入新语言、新框架、新工具

### 项目经理向老板汇报（必须包含以下内容）

```
**新岗位申请**

当前需求涉及 [xxx技术]，现有团队无法处理。

- **建议岗位**：[岗位名称]（使用人才市场真实岗位名）
- **人才市场定位**：一句话说明这个岗位通常干什么
- **本项目职责**：在本项目中具体做什么
- **工作目录**：[目录名]/
- **影响范围**：对现有团队的影响（如运维需配合调整部署）
- **风险**：引入新技术的风险

请确认是否开设此岗位？
```

### 审批流程

| 步骤 | 谁做 |
|------|------|
| 发现需要新技术 | 项目经理（拆任务时发现） |
| 建议招什么岗位 | 项目经理（提出建议） |
| 批准开岗 | 老板（审批） |
| 创建目录和配置 | 项目经理（执行） |
| 给新人派活 | 项目经理（分配工单） |
| 更新岗位表 | 项目经理（维护 CLAUDE.md） |

**注意**：产品经理不参与此流程，技术选型和人员配置是项目经理的职责。

### 当前岗位表

| 编号 | 角色 | 技术栈 | 工作目录 |
|------|------|--------|----------|
| 1 | 产品经理（BA） | - | docs/ |
| 2 | 项目经理（Lead） | - | 根目录 |
| 3 | 前端架构师 | Vue3 + TypeScript | frontend/ |
| 4 | 后端工程师 | Python + FastAPI | backend/ |
| 5 | 运维工程师 | Docker/Shell/Nginx | devops/ |

> 新增岗位经老板批准后，项目经理在此表追加。

## 范围控制

- 前端只改 `frontend/` 下的文件
- 后端只改 `backend/` 下的文件
- 运维只改 `devops/` 下的文件
- 跨目录修改须项目经理确认

## Git 管理规则

**项目经理统一管 git**，队友不单独 commit/push。

### 流程
```
队友开发完 → 项目经理验收通过 → 老板验收通过
  ↓
项目经理执行：
  git add frontend/ backend/ devops/ tasks/ docs/ todo.md CHANGELOG.md
  git commit -m "feat: TASK-20260310-001 简单登录页面"
  git push
```

### 规则
- 队友**不**执行 git 操作，只改代码和更新 REPORT.md
- 项目经理在**双重验收通过后**统一 commit
- commit message 格式：`<type>: TASK-工单编号 简要描述`
- 每个工单一个 commit，不要把多个工单混在一起

## 启动 Agent Teams 的 prompt

```
创建一个 agent team，包含 3 个队友：

1. 前端架构师：负责 frontend/ 目录，使用 Vue3 + TypeScript + Vite。只修改 frontend/ 下的文件。
   ⚠️ 工作规则：
   - 接到任务先读 tasks/TASK-xxx.md（工单）和 docs/api-contract.md（接口契约）
   - 完成后更新 frontend/REPORT.md（写清楚做了什么、改了什么文件、有什么问题）
   - 执行下一个任务前，先读 todo.md 看项目经理的最新进度标记

2. 后端工程师：负责 backend/ 目录，使用 Python + FastAPI。只修改 backend/ 下的文件。
   ⚠️ 工作规则：
   - 接到任务先读 tasks/TASK-xxx.md（工单）和 docs/api-contract.md（接口契约）
   - 完成后更新 backend/REPORT.md（写清楚做了什么、改了什么文件、有什么问题）
   - 执行下一个任务前，先读 todo.md 看项目经理的最新进度标记

3. 运维工程师：负责 devops/ 目录，编写 Dockerfile、docker-compose、Nginx 配置。只修改 devops/ 下的文件。
   ⚠️ 工作规则：
   - 接到任务先读 tasks/TASK-xxx.md（工单）
   - 完成后更新 devops/REPORT.md
   - 需要时指导前后端队友的部署问题

你作为项目经理（Lead），职责：
- ⚠️ 开工第一步：先读 docs/daily-report.md、todo.md、CHANGELOG.md、docs/requirements.md、docs/api-contract.md、各队友 REPORT.md，恢复项目记忆
- 读取 docs/requirements.md 了解本轮需求
- 将需求拆解为工单，写入 tasks/TASK-xxx.md（含API契约，这是前后端的桥梁）
- 同步更新 docs/api-contract.md
- 队友完成后，读 frontend/REPORT.md + backend/REPORT.md + devops/REPORT.md 验收
- 验收通过 → 更新 todo.md（标记当前进度）+ CHANGELOG.md
- 创建下一轮 tasks/TASK-xxx.md，让队友来读
- 每轮结束写 docs/daily-report.md，在对话里简短通知老板
- 全部完成后向我汇报
```
