# 数据库说明

## 1. 实际使用的核心表

### `t_stokmenu`

用途：保存前端自选股票菜单。

字段：

- `id`：主键
- `stokcode`：股票代码
- `stokname`：股票名称

建表脚本已提供在 [database/init.sql](../database/init.sql)。

## 2. 动态生成的行情表

项目不会只用一个固定股票表，而是按股票代码动态建表：

- 表名格式：`t_stoks2<股票代码>`
- 示例：`t_stoks2300750`

动态表由 `backend/com/myrequests.py` 在调用以下接口后自动创建：

```text
http://localhost/com.myrequests!loadstock?stokcode=300750
```

### 动态表字段

- `yyyymmdd`
- `openprice`
- `closeprice`
- `hiprice`
- `lowprice`
- `chengjiaoliang`
- `chengjiaoe`
- `zhenfu`
- `zhangdiefu`
- `zhangdieer`
- `huanshoulv`
- `nextcloseprice`
- `nextopenprice`
- `nexthiprice`
- `nextlowprice`

说明：

- 前 11 个字段是历史行情字段
- 后 4 个字段是下一交易日标签，用于监督学习预测

## 3. `backend/test.sql` 的定位

`backend/test.sql` 不是最小可运行初始化脚本，而是历史导出文件，里面混合了多类表：

- `movie`
- `qihuo`
- `qihuo_details`
- `qihuo_profit_quxian`
- `table_stoks`
- `t_stoks`
- `t_stoks2`
- `user`

其中：

- `movie`、`qihuo*`、`user` 与当前股票系统主流程无关，属于历史实验数据
- `t_stoks`、`t_stoks2` 是样例股票表
- 当前系统真正固定依赖的 `t_stokmenu` 反而不在这个导出文件里

## 4. 为什么要新增 `database/init.sql`

因为仓库原始 SQL 导出不能直接表达当前系统最低可运行依赖：

- 缺少 `t_stokmenu`
- 含大量无关历史表
- 不适合作为 GitHub 项目的标准初始化脚本

所以新补充的 `database/init.sql` 只保留当前系统必要的固定建表逻辑。

## 5. 当前数据库配置来源

### 配置文件

- `backend/org/application.properties`

### 代码硬编码

以下文件中仍存在数据库硬编码：

- `backend/com/mysklearn.py`
- `backend/com/myrequests.py`
- `backend/com/dbHelper.py`
- `backend/com/technicalIndicatorsController.py`
- `backend/com/modelLabController.py`

默认值均为：

- host: `127.0.0.1`
- user: `root`
- password: `123456`
- database: `test`

## 6. 建议

- GitHub 仓库中不要提交真实 `application.properties`
- 使用 `backend/org/application.example.properties` 作为模板
- 后续应把所有硬编码数据库连接统一改为读取配置文件或环境变量

