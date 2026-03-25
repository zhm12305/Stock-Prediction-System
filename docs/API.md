# API 说明

## 1. 调用风格

本项目后端接口不是 RESTful 路由，而是以下格式：

```text
http://localhost/com.<controller>!<method>?key=value
```

示例：

```text
http://localhost/com.stoksController!getmenus
http://localhost/com.stoksController!getStocks2?stokcode=300750
```

## 2. 股票菜单与行情

### `com.stoksController!getmenus`

用途：获取股票菜单。

参数：无

返回示例：

```json
[
  {
    "stokcode": "300750",
    "stokname": "宁德时代",
    "id": 1
  }
]
```

### `com.stoksController!addmenu`

用途：新增股票到菜单。

参数：

- `stokcode`
- `stokname`

示例：

```text
http://localhost/com.stoksController!addmenu?stokcode=300750&stokname=宁德时代
```

### `com.stoksController!deletemenu`

用途：删除菜单中的股票。

参数：

- `stokcode`

### `com.stoksController!getStocks2`

用途：读取股票历史行情；若不存在则自动抓取并建表。

参数：

- `stokcode`

### `com.stoksController!yuce`

用途：基于线性回归预测下一交易日开盘、收盘、最低、最高价。

参数：

- `stokcode`

返回示例：

```json
["28.11", "28.53", "27.84", "28.90"]
```

## 3. 数据抓取

### `com.myrequests!loadstock`

用途：从东方财富接口抓取股票历史行情并写入 MySQL。

参数：

- `stokcode`

## 4. 技术指标

### `com.technicalIndicatorsController!getAvailableIndicators`

用途：返回后端已支持的技术指标列表。

### `com.technicalIndicatorsController!calculateIndicator`

用途：计算单个技术指标。

参数：

- `stokcode`
- `indicator_id`

### `com.technicalIndicatorsController!calculateMultipleIndicators`

用途：批量计算默认技术指标组合。

参数：

- `stokcode`

当前后端真实支持：

- `sma`
- `ema`
- `macd`
- `rsi`
- `bollinger_bands`
- `kdj`

## 5. 交易信号

### `com.tradingSignalsController!getAvailableStrategies`

用途：返回后端支持的策略列表。

### `com.tradingSignalsController!generateSignal`

用途：为单只股票生成交易信号。

参数：

- `stokcode`
- `strategy_id`

后端策略 ID：

- `trend_following`
- `mean_reversion`
- `momentum`
- `breakout`
- `multi_factor`

### `com.tradingSignalsController!batchGenerateSignals`

用途：为多只股票批量生成信号。

参数：

- `stock_codes`
- `strategy_id`

## 6. 模型实验室

### `com.modelLabController!getAvailableModels`

用途：返回可训练模型列表。

### `com.modelLabController!trainModel`

用途：训练单个模型并返回评估指标。

参数：

- `stokcode`
- `model_id`
- `target`

支持目标字段：

- `openprice`
- `closeprice`
- `hiprice`
- `lowprice`

### `com.modelLabController!compareModels`

用途：比较多个模型的指标。

### `com.modelLabController!getModelMetrics`

用途：返回 MSE、MAE、R²、RMSE 的解释信息。

## 7. 风险说明

- 所有接口基本都使用 GET
- 参数没有统一校验层
- 删除股票接口存在字符串拼接 SQL
- 前端页面中部分展示数据不完全来自这些接口

