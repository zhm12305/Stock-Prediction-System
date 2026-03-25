# 股票预测系统

基于 `Vue 2 + Python + MySQL` 的股票分析与预测项目，包含股票菜单管理、行情抓取入库、K 线可视化、简单价格预测、技术指标分析、交易信号生成和模型实验室。

## 项目概览

- 前端：`Vue 2`、`Vue Router 3`、`Vuex 3`、`Axios`、`ECharts 6`、`Vue CLI 5`
- 后端：`Python 3.10+`、`PyMySQL`、`Pandas`、`NumPy`、`scikit-learn`、`requests`、`SQLAlchemy`
- 数据库：`MySQL 8`
- 通信方式：前端通过 `http://localhost/com.xxxController!method?param=value` 调用后端
- 后端服务：不是 Flask/FastAPI，而是项目自带的 Python `socket` HTTP 服务

## 当前功能状态

### 已可运行的核心功能

- 股票菜单管理：新增、查询、删除自选股票
- 股票数据更新：从东方财富接口抓取历史行情并写入 MySQL
- 股票基础分析：K 线展示、成交量、基础统计信息
- 简单价格预测：基于线性回归预测下一交易日开盘/收盘/最高/最低价
- 技术指标后端：SMA、EMA、MACD、RSI、布林带、KDJ
- 交易信号后端：趋势跟踪、均值回归、动量、突破、多因子
- 模型实验后端：线性回归、Ridge、Lasso、随机森林、梯度提升、SVR

### 部分完成 / 含模拟数据的功能

- 高级图表：主体行情图使用真实数据，但 RSI 仪表盘、热力图等部分图表使用随机数据
- 模型实验室：模型训练接口真实可用，但部分训练时长、历史记录、图表和回退结果为模拟数据
- 技术指标页面：调用了真实指标接口，但页面里的部分扩展指标配置和分析文案仍为前端本地逻辑
- 交易信号页面：可调用真实信号接口，但历史信号、实时监控、回测图表大量依赖模拟数据

### 仅为原型/占位的页面

- 风险分析
- 组合优化
- 回测中心
- 预警系统
- AI 分析师
- 市场情绪分析

详见 [docs/FEATURE_STATUS.md](docs/FEATURE_STATUS.md)。

## 目录结构

```text
.
├─ backend/                  Python 后端
│  ├─ com/                   控制器、算法、数据抓取
│  ├─ org/                   启动器、动态执行器、MySQL 封装
│  ├─ requirements.txt       后端依赖
│  └─ test.sql               旧实验数据导出
├─ frontend/                 Vue 2 前端
├─ database/                 数据库初始化脚本
└─ docs/                     GitHub 文档
```

## 本地运行

### 1. 准备数据库

1. 安装 MySQL 8。
2. 创建数据库并执行初始化脚本：

```sql
source database/init.sql;
```

3. 复制配置模板并填写本地数据库账号：

```powershell
Copy-Item backend\org\application.example.properties backend\org\application.properties
```

注意：

- 当前代码里除了 `application.properties` 以外，还有多处 `root/123456/test` 的硬编码数据库连接。
- 如果你改了数据库名、用户名或密码，需要同步修改 `backend/com/*.py` 中的硬编码。

### 2. 启动后端

```powershell
cd backend
python -m pip install -r requirements.txt
python org\cat.py
```

默认监听 `127.0.0.1:80`。

注意：

- 前端接口地址写死为 `http://localhost/...`，所以后端默认必须跑在 `80` 端口。
- Windows 上监听 `80` 端口通常需要管理员权限运行终端。

### 3. 启动前端

```powershell
cd frontend
npm install
npm run serve
```

默认访问：`http://localhost:8080`

### 4. 构建前端

```powershell
cd frontend
npm run build
```

我已在当前仓库环境执行过一次 `npm run build`，构建成功，但存在一个较大的 `ECharts` 打包体积告警。

## 关键接口

- `com.stoksController!getmenus`
- `com.stoksController!addmenu`
- `com.stoksController!deletemenu`
- `com.stoksController!getStocks2`
- `com.stoksController!yuce`
- `com.myrequests!loadstock`
- `com.technicalIndicatorsController!calculateMultipleIndicators`
- `com.tradingSignalsController!generateSignal`
- `com.modelLabController!trainModel`

完整接口说明见 [docs/API.md](docs/API.md)。

## 数据库说明

- 固定表：`t_stokmenu`
- 动态表：`t_stoks2<股票代码>`，如 `t_stoks2300750`
- `backend/test.sql` 是历史导出，包含若干课程实验表和样例股票表，不等于生产初始化脚本
- 项目运行真正必须的固定表只有 `t_stokmenu`

详见 [docs/DATABASE.md](docs/DATABASE.md)。

## 架构与运行原理

后端启动 `backend/org/cat.py` 后，会创建一个自定义 HTTP Socket 服务，解析类似 `/com.stoksController!getStocks2?stokcode=300750` 的 URL，然后交给 `backend/org/excuter.py` 动态导入控制器类并执行目标方法。控制器内部再访问 MySQL 或调用算法模块返回 JSON。

详见 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)。

## 已知问题

- `backend/com/userController.py` 依赖缺失的 `staticdata.datas`，当前未接入实际系统
- 多处数据库连接写死为 `root/123456/test`
- 后端删除菜单接口使用字符串拼接 SQL，存在注入风险
- 前端多个高级页面仍混合真实数据与模拟数据
- `backend/test.sql` 中没有 `t_stokmenu` 建表语句，需要使用新的初始化脚本

## GitHub 上传建议

上传前请先阅读：

- [docs/GITHUB_UPLOAD_CHECKLIST.md](docs/GITHUB_UPLOAD_CHECKLIST.md)
- [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
- [CONTRIBUTING.md](CONTRIBUTING.md)

## 许可证

本仓库默认附带 [MIT License](LICENSE)。

