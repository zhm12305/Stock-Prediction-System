from org.mysqlSupport import *
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split, GridSearchCV
import pymysql
import json
from datetime import datetime
from com.dbHelper import DatabaseHelper

class ModelLabController:
    
    @staticmethod
    def getAvailableModels(param):
        """获取可用的机器学习模型列表"""
        models = [
            {
                "id": "linear_regression",
                "name": "线性回归",
                "description": "经典的线性回归模型，适用于线性关系数据",
                "type": "regression",
                "complexity": "低"
            },
            {
                "id": "ridge_regression", 
                "name": "岭回归",
                "description": "带L2正则化的线性回归，防止过拟合",
                "type": "regression",
                "complexity": "低"
            },
            {
                "id": "lasso_regression",
                "name": "Lasso回归",
                "description": "带L1正则化的线性回归，具有特征选择能力", 
                "type": "regression",
                "complexity": "中"
            },
            {
                "id": "random_forest",
                "name": "随机森林",
                "description": "集成学习模型，抗过拟合能力强",
                "type": "regression", 
                "complexity": "高"
            },
            {
                "id": "gradient_boosting",
                "name": "梯度提升树",
                "description": "强大的集成学习模型，预测准确性高",
                "type": "regression",
                "complexity": "高"
            },
            {
                "id": "svr",
                "name": "支持向量回归",
                "description": "基于支持向量机的回归模型",
                "type": "regression", 
                "complexity": "中"
            }
        ]
        return {"success": True, "data": models}
    
    @staticmethod
    def trainModel(param):
        """训练指定的机器学习模型"""
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            model_id = param.get('model_id', 'linear_regression')
            target = param.get('target', 'closeprice')  # 预测目标：openrice, closeprice, hiprice, lowprice
            
            if not stokcode:
                return {"error": "股票代码不能为空"}
            
            # 使用DatabaseHelper获取股票数据并抑制警告
            DatabaseHelper.suppress_sklearn_warnings()
            df = DatabaseHelper.get_stock_dataframe(stokcode)
            
            if len(df) < 30:
                return {"error": "数据量不足，至少需要30条记录"}
            
            # 数据预处理
            feature_cols = ['openprice', 'closeprice', 'hiprice', 'lowprice', 'chengjiaoliang', 'chengjiaoe']
            target_col = f'next{target}'
            
            if target_col not in df.columns:
                return {"error": f"目标列 {target_col} 不存在"}
            
            X = df[feature_cols].astype(float)
            y = df[target_col].astype(float)
            
            # 划分训练集和测试集
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # 根据model_id创建模型
            model = ModelLabController._create_model(model_id)
            
            # 训练模型
            model.fit(X_train, y_train)
            
            # 预测
            y_pred = model.predict(X_test)
            
            # 计算评估指标
            mse = mean_squared_error(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            # 使用最新数据进行预测
            latest_data = X.iloc[-1:].values
            next_prediction = model.predict(latest_data)[0]
            
            result = {
                "success": True,
                "model_info": {
                    "model_id": model_id,
                    "model_name": ModelLabController._get_model_name(model_id),
                    "target": target,
                    "stock_code": stokcode
                },
                "metrics": {
                    "mse": float(mse),
                    "mae": float(mae), 
                    "r2_score": float(r2),
                    "rmse": float(np.sqrt(mse))
                },
                "prediction": {
                    "next_value": float(next_prediction),
                    "target": target,
                    "confidence": "高" if r2 > 0.7 else "中" if r2 > 0.4 else "低"
                },
                "data_info": {
                    "total_samples": len(df),
                    "train_samples": len(X_train),
                    "test_samples": len(X_test),
                    "features": feature_cols
                },
                "training_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            return result
            
        except Exception as e:
            return {"error": f"模型训练失败: {str(e)}"}
    
    @staticmethod
    def compareModels(param):
        """对比多个模型的性能"""
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            target = param.get('target', 'closeprice')
            model_ids = param.get('model_ids', ['linear_regression', 'random_forest', 'gradient_boosting'])
            
            if not stokcode:
                return {"error": "股票代码不能为空"}
            
            # 获取股票数据
            conn = pymysql.connect(host='127.0.0.1', user='root', password='123456', database='test', charset='utf8')
            df = pd.read_sql(f"select * from t_stoks2{stokcode}", con=conn)
            conn.close()
            
            if len(df) < 30:
                return {"error": "数据量不足，至少需要30条记录"}
            
            # 数据预处理
            df = df.dropna()
            feature_cols = ['openprice', 'closeprice', 'hiprice', 'lowprice', 'chengjiaoliang', 'chengjiaoe']
            target_col = f'next{target}'
            
            X = df[feature_cols].astype(float)
            y = df[target_col].astype(float)
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            results = []
            
            # 对每个模型进行训练和评估
            for model_id in model_ids:
                try:
                    model = ModelLabController._create_model(model_id)
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)
                    
                    mse = mean_squared_error(y_test, y_pred)
                    mae = mean_absolute_error(y_test, y_pred)
                    r2 = r2_score(y_test, y_pred)
                    
                    latest_prediction = model.predict(X.iloc[-1:].values)[0]
                    
                    results.append({
                        "model_id": model_id,
                        "model_name": ModelLabController._get_model_name(model_id),
                        "metrics": {
                            "mse": float(mse),
                            "mae": float(mae),
                            "r2_score": float(r2),
                            "rmse": float(np.sqrt(mse))
                        },
                        "prediction": float(latest_prediction),
                        "rank": 0  # 稍后计算排名
                    })
                except Exception as e:
                    results.append({
                        "model_id": model_id,
                        "model_name": ModelLabController._get_model_name(model_id),
                        "error": f"模型训练失败: {str(e)}"
                    })
            
            # 按R2分数排序
            successful_results = [r for r in results if 'error' not in r]
            successful_results.sort(key=lambda x: x['metrics']['r2_score'], reverse=True)
            
            # 添加排名
            for i, result in enumerate(successful_results):
                result['rank'] = i + 1
            
            return {
                "success": True,
                "stock_code": stokcode,
                "target": target,
                "comparison_results": results,
                "best_model": successful_results[0] if successful_results else None,
                "comparison_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            return {"error": f"模型对比失败: {str(e)}"}
    
    @staticmethod
    def _create_model(model_id):
        """根据model_id创建模型实例"""
        if model_id == 'linear_regression':
            return LinearRegression()
        elif model_id == 'ridge_regression':
            return Ridge(alpha=1.0)
        elif model_id == 'lasso_regression':
            return Lasso(alpha=0.1)
        elif model_id == 'random_forest':
            return RandomForestRegressor(n_estimators=100, random_state=42)
        elif model_id == 'gradient_boosting':
            return GradientBoostingRegressor(n_estimators=100, random_state=42)
        elif model_id == 'svr':
            return SVR(kernel='rbf', C=1.0, gamma='scale')
        else:
            return LinearRegression()  # 默认模型
    
    @staticmethod
    def _get_model_name(model_id):
        """根据model_id获取模型名称"""
        model_names = {
            'linear_regression': '线性回归',
            'ridge_regression': '岭回归', 
            'lasso_regression': 'Lasso回归',
            'random_forest': '随机森林',
            'gradient_boosting': '梯度提升树',
            'svr': '支持向量回归'
        }
        return model_names.get(model_id, '未知模型')
    
    @staticmethod
    def getModelMetrics(param):
        """获取模型评估指标的详细说明"""
        metrics_info = [
            {
                "metric": "MSE",
                "name": "均方误差",
                "description": "预测值与真实值差值的平方的平均值，越小越好",
                "range": "≥0",
                "interpretation": "MSE = 0 表示完美预测"
            },
            {
                "metric": "MAE", 
                "name": "平均绝对误差",
                "description": "预测值与真实值差值绝对值的平均值，越小越好",
                "range": "≥0",
                "interpretation": "MAE比MSE对异常值更不敏感"
            },
            {
                "metric": "R²",
                "name": "决定系数",
                "description": "模型解释的方差比例，衡量模型拟合程度",
                "range": "(-∞, 1]",
                "interpretation": "1表示完美拟合，0表示模型无效，负值表示模型表现极差"
            },
            {
                "metric": "RMSE",
                "name": "均方根误差", 
                "description": "MSE的平方根，与目标变量单位一致",
                "range": "≥0",
                "interpretation": "RMSE越小预测越准确"
            }
        ]
        
        return {"success": True, "data": metrics_info}
