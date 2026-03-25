# Contributing

## 提交前建议

- 后端先执行：

```powershell
python -m py_compile backend\org\cat.py backend\org\excuter.py backend\org\mysqlSupport.py backend\com\stoksController.py backend\com\technicalIndicatorsController.py backend\com\tradingSignalsController.py backend\com\modelLabController.py backend\com\dbHelper.py backend\com\mysklearn.py backend\com\myrequests.py
```

- 前端先执行：

```powershell
cd frontend
npm run build
```

## 提交规范

- 不要提交 `frontend/node_modules`
- 不要提交 `frontend/dist`
- 不要提交 `backend/org/application.properties`
- 数据库账号、密码、主机请只写到本地配置文件

## 代码现状说明

- 这是课程设计/实验性质项目，存在历史遗留代码和原型页面
- 提交功能时请注明是：
  - `真实可运行功能`
  - `前端原型`
  - `含模拟数据`

