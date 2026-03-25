# 运行与部署说明

## 1. 本地最小运行条件

- Windows 或 Linux
- Python `3.10+`
- Node.js `18+`
- MySQL `8+`

我当前验证环境：

- Python `3.12.7`
- Node.js `v22.17.0`

## 2. 初始化步骤

### 2.1 数据库

执行：

```sql
source database/init.sql;
```

### 2.2 配置文件

复制模板：

```powershell
Copy-Item backend\org\application.example.properties backend\org\application.properties
```

### 2.3 安装依赖

后端：

```powershell
cd backend
python -m pip install -r requirements.txt
```

前端：

```powershell
cd frontend
npm install
```

## 3. 启动方式

### 后端

```powershell
cd backend
python org\cat.py
```

说明：

- 默认绑定 `127.0.0.1:80`
- 若端口被占用或权限不足，服务无法启动
- 因为前端地址写死为 `http://localhost/...`，所以不改代码时必须让后端可从 `80` 端口访问

### 前端

```powershell
cd frontend
npm run serve
```

访问：

```text
http://localhost:8080
```

## 4. 生产部署建议

当前仓库更适合教学、演示和本地实验，不适合直接上生产。原因：

- 后端是自定义 socket 服务，不是成熟 Web 框架
- 配置没有统一外置
- 接口风格非标准
- 安全性不足

如果要部署到服务器，建议至少做以下改造：

1. 把后端改为 Flask/FastAPI。
2. 把数据库连接改成环境变量。
3. 给所有接口加统一异常处理和参数校验。
4. 把前端中的 `http://localhost` 改为可配置 API Base URL。
5. 清理所有模拟数据页面，明确真实功能边界。

## 5. 已验证内容

### 已验证

- Python 源码通过 `py_compile`
- 前端 `npm run build` 成功

### 未验证

- 未在当前环境实际启动 MySQL 并跑通前后端联调
- 未验证端口 `80` 的监听权限
- 未验证东方财富接口在目标网络环境下的连通性

