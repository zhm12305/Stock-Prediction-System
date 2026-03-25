# GitHub 上传清单

## 1. 已补充到仓库的文件

- `README.md`
- `CONTRIBUTING.md`
- `LICENSE`
- `.gitignore`
- `backend/requirements.txt`
- `backend/org/application.example.properties`
- `database/init.sql`
- `docs/ARCHITECTURE.md`
- `docs/DATABASE.md`
- `docs/API.md`
- `docs/DEPLOYMENT.md`
- `docs/FEATURE_STATUS.md`

## 2. 上传前你要确认的事情

### 代码与文件

- 删除或不要提交 `frontend/node_modules`
- 不要提交 `frontend/dist`
- 不要提交 `backend/org/application.properties`
- 确认没有数据库密码、主机、账号等敏感信息残留

### 文档

- README 中的项目名称是否要改成你的最终仓库名
- LICENSE 是否继续使用 MIT
- 文档中的“课程设计”身份信息是否需要保留或脱敏

### 功能认知

- 这是“可运行的课程项目”，不是“完整商用系统”
- GitHub 描述里建议明确写出：
  - 已实现核心功能
  - 部分页面仍为原型
  - 后端为自定义 socket HTTP 服务

## 3. 推荐上传命令

如果你准备新建 Git 仓库：

```powershell
git init
git add .
git commit -m "docs: prepare project for GitHub release"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

## 4. 推荐的 GitHub 仓库简介

可以直接使用这段简述：

> 基于 Vue2、Python 和 MySQL 的股票预测与分析系统，支持行情抓取、K 线可视化、简单价格预测、技术指标分析、交易信号生成和模型实验。

## 5. 推荐的 GitHub Topics

- `vue2`
- `python`
- `mysql`
- `stock-analysis`
- `stock-prediction`
- `machine-learning`
- `echarts`
- `course-project`

