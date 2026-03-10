# API 接口契约

由项目经理定义，前后端严格按此实现。

---

## POST /api/login

### 请求

```json
{
  "username": "string",
  "password": "string"
}
```

### 响应 - 成功 (200)

```json
{
  "code": 0,
  "message": "登录成功",
  "data": {
    "token": "string",
    "username": "string"
  }
}
```

### 响应 - 失败 (401)

```json
{
  "code": 401,
  "message": "用户名或密码错误",
  "data": null
}
```
