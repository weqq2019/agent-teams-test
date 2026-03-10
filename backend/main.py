import uuid
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.responses import JSONResponse

app = FastAPI(title="Agent Teams Test - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TEST_USERNAME = "admin"
TEST_PASSWORD = "123456"


class LoginRequest(BaseModel):
    username: str
    password: str


@app.post("/api/login")
async def login(req: LoginRequest):
    if req.username == TEST_USERNAME and req.password == TEST_PASSWORD:
        return {
            "code": 0,
            "message": "登录成功",
            "data": {
                "token": str(uuid.uuid4()),
                "username": req.username,
            },
        }
    return JSONResponse(
        status_code=401,
        content={
            "code": 401,
            "message": "用户名或密码错误",
            "data": None,
        },
    )


# --------------- TASK-20260310-002 新增接口 ---------------

@app.get("/api/dashboard")
async def dashboard():
    return {
        "code": 0,
        "message": "success",
        "data": {
            "total_products": 128,
            "new_today": 5,
            "pending_review": 12,
            "online_users": 3,
        },
    }


# 硬编码假数据产品列表
FAKE_PRODUCTS = [
    {"id": 1, "name": "智能手表 Pro", "category": "智能穿戴", "price": 1299.00, "status": "在售", "created_at": "2026-03-01 09:00:00"},
    {"id": 2, "name": "无线蓝牙耳机", "category": "音频设备", "price": 399.00, "status": "在售", "created_at": "2026-03-01 10:00:00"},
    {"id": 3, "name": "便携充电宝 20000mAh", "category": "配件", "price": 149.00, "status": "在售", "created_at": "2026-03-02 08:00:00"},
    {"id": 4, "name": "机械键盘 RGB", "category": "外设", "price": 599.00, "status": "在售", "created_at": "2026-03-02 11:00:00"},
    {"id": 5, "name": "4K 显示器 27寸", "category": "显示器", "price": 2499.00, "status": "待审核", "created_at": "2026-03-03 09:30:00"},
    {"id": 6, "name": "笔记本散热器", "category": "配件", "price": 89.00, "status": "在售", "created_at": "2026-03-03 14:00:00"},
    {"id": 7, "name": "智能台灯", "category": "智能家居", "price": 259.00, "status": "在售", "created_at": "2026-03-04 08:00:00"},
    {"id": 8, "name": "Type-C 扩展坞", "category": "配件", "price": 199.00, "status": "待审核", "created_at": "2026-03-04 10:00:00"},
    {"id": 9, "name": "电竞鼠标", "category": "外设", "price": 349.00, "status": "在售", "created_at": "2026-03-05 09:00:00"},
    {"id": 10, "name": "降噪耳机头戴式", "category": "音频设备", "price": 899.00, "status": "在售", "created_at": "2026-03-05 13:00:00"},
    {"id": 11, "name": "智能音箱 Mini", "category": "智能家居", "price": 199.00, "status": "在售", "created_at": "2026-03-06 08:30:00"},
    {"id": 12, "name": "无线充电板", "category": "配件", "price": 79.00, "status": "待审核", "created_at": "2026-03-06 15:00:00"},
    {"id": 13, "name": "平板电脑保护壳", "category": "配件", "price": 69.00, "status": "在售", "created_at": "2026-03-07 09:00:00"},
    {"id": 14, "name": "USB 麦克风", "category": "音频设备", "price": 299.00, "status": "在售", "created_at": "2026-03-08 10:00:00"},
    {"id": 15, "name": "智能手环", "category": "智能穿戴", "price": 249.00, "status": "在售", "created_at": "2026-03-09 08:00:00"},
]


@app.get("/api/products")
async def products(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    keyword: Optional[str] = Query(None),
):
    filtered = FAKE_PRODUCTS
    if keyword:
        filtered = [p for p in filtered if keyword.lower() in p["name"].lower()]

    total = len(filtered)
    start = (page - 1) * size
    end = start + size
    items = filtered[start:end]

    return {
        "code": 0,
        "message": "success",
        "data": {
            "total": total,
            "items": items,
        },
    }


@app.get("/api/user/profile")
async def user_profile():
    return {
        "code": 0,
        "message": "success",
        "data": {
            "username": "admin",
            "role": "管理员",
            "email": "admin@example.com",
            "last_login": "2026-03-10 10:00:00",
        },
    }
