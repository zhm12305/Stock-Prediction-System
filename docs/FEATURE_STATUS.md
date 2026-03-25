# 功能实现状态

## 页面级状态

| 页面 | 路由 | 状态 | 说明 |
|---|---|---|---|
| 首页 | `/` `/Home` | 已实现 | 加载股票菜单、跳转各功能页 |
| 股票基础分析 | `/showstoks` | 已实现 | 真实读取 `getStocks2` 行情并绘制 K 线 |
| 股票预测 | `/yuce` | 已实现 | 调用后端线性回归预测下一日 OHLC |
| 添加股票 | `/addMenu` | 已实现 | 写入 `t_stokmenu` |
| 数据更新 | `/gengxin` | 已实现 | 调用 `loadstock` 抓取并更新动态股票表 |
| 高级图表 | `/AdvancedCharts` | 部分实现 | 主数据真实，部分图表为随机或演示值 |
| 模型实验室 | `/ModelLab` | 部分实现 | 模型训练真实，图表/历史/回退结果部分模拟 |
| 技术指标分析 | `/TechnicalIndicators` | 部分实现 | 后端核心指标真实，部分扩展配置未落地 |
| 交易信号生成 | `/TradingSignals` | 部分实现 | 后端信号真实，历史/监控/回测大量模拟 |
| 风险分析 | `/RiskAnalysis` | 原型页 | 开发中页面 |
| 组合优化 | `/PortfolioOptimizer` | 原型页 | 开发中页面 |
| 回测中心 | `/BacktestCenter` | 原型页 | 开发中页面 |
| 预警系统 | `/AlertSystem` | 原型页 | 开发中页面 |
| AI 分析师 | `/AIAnalyst` | 原型页 | 开发中页面 |
| 市场情绪分析 | `/SentimentAnalysis` | 原型页 | 开发中页面 |

## 后端真实可用能力

### 股票与数据

- `getmenus`
- `addmenu`
- `deletemenu`
- `getStocks2`
- `loadstock`
- `yuce`

### 技术指标

- SMA
- EMA
- MACD
- RSI
- 布林带
- KDJ

### 交易信号

- 趋势跟踪
- 均值回归
- 动量
- 突破
- 多因子

### 模型训练

- 线性回归
- Ridge 回归
- Lasso 回归
- 随机森林
- 梯度提升
- SVR

## 前后端不一致点

- 前端 `ModelLab.vue` 默认还保留了 `xgboost` 选项，但后端并未实现
- 前端 `TradingSignals.vue` 的策略标签名和后端策略 ID 通过映射转换，不是直接同名
- 前端技术指标页面配置了更多指标项，但后端真实实现仅覆盖部分
- 多个页面为了演示体验混用了真实接口结果和 `Math.random()` 生成数据

