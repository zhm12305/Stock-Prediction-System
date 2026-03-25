# 架构说明

## 1. 总体架构

项目采用前后端分离，但后端不是常见的 Flask/FastAPI，而是一个自定义 Python Socket HTTP 服务。

```text
Vue 2 前端
  -> Axios GET 请求
  -> http://localhost/com.xxxController!method?param=value
  -> Python Socket Server
  -> 动态导入控制器
  -> MySQL / 算法模块 / 东方财富行情接口
```

## 2. 前端结构

- `frontend/src/main.js`
  - 注册 `axios`
  - 挂载 `router` 和 `store`
- `frontend/src/App.vue`
  - 页面总框架
  - 顶部导航栏 + 左侧菜单 + 路由视图
- `frontend/src/router/index.js`
  - 所有页面路由入口
- `frontend/src/router/routerSupport.js`
  - 动态路由跳转辅助函数
- `frontend/src/store/index.js`
  - 保存基础菜单和股票菜单

## 3. 后端结构

### 3.1 启动入口

- `backend/org/cat.py`
  - 监听 `127.0.0.1:80`
  - 手动解析 HTTP 请求
  - 处理跨域响应
  - 将 URL 映射到控制器方法

### 3.2 动态执行器

- `backend/org/excuter.py`
  - 根据 `com.stoksController!getmenus` 这种格式动态导入模块
  - 自动把 `stoksController` 映射为类 `StoksController`
  - 调用对应静态方法并返回 JSON

### 3.3 MySQL 封装

- `backend/org/mysqlSupport.py`
  - 读取 `application.properties`
  - 提供 `getmysql`、`updatemysql`、`insertmysql`

### 3.4 控制器

- `backend/com/stoksController.py`
  - 股票菜单和行情读取
  - 预测入口
- `backend/com/myrequests.py`
  - 从东方财富抓取历史行情
  - 写入 MySQL 动态股票表
- `backend/com/mysklearn.py`
  - 简单线性回归预测下一日 OHLC
- `backend/com/technicalIndicatorsController.py`
  - 技术指标计算
- `backend/com/tradingSignalsController.py`
  - 策略信号生成
- `backend/com/modelLabController.py`
  - 机器学习模型训练和比较
- `backend/com/dbHelper.py`
  - DataFrame 读取和 JSON 安全转换辅助

## 4. 请求流转

以 `http://localhost/com.stoksController!getStocks2?stokcode=300750` 为例：

1. 前端发起 GET 请求。
2. `cat.py` 解析 URL，得到模块名 `com.stoksController`、方法名 `getStocks2`、参数 `{stokcode: 300750}`。
3. `excuter.py` 动态导入 `backend/com/stoksController.py`。
4. 找到类 `StoksController` 的 `getStocks2` 方法。
5. 控制器查询 MySQL。
6. 若 `t_stoks2300750` 不存在，则先调用 `loadstock(300750)` 抓数建表。
7. 查询结果转成 JSON 返回前端。

## 5. 真实运行依赖

- 前端默认请求 `localhost` 的 `80` 端口
- 数据库默认是 `test`
- 多处控制器写死了 `root/123456/test`
- 自定义 HTTP 服务器只能处理当前项目定义的 GET 风格接口

## 6. 架构风险

- 没有标准 Web 框架中间件
- 端口写死为 `80`
- SQL 注入防护不完整
- 配置没有完全外置
- 部分页面存在真实功能和模拟数据混用

