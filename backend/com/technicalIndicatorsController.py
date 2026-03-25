from org.mysqlSupport import *
import pandas as pd
import numpy as np
import pymysql
from datetime import datetime
import json
from com.dbHelper import DatabaseHelper

class TechnicalIndicatorsController:
    
    @staticmethod
    def getAvailableIndicators(param):
        """获取可用的技术指标列表"""
        indicators = [
            {
                "id": "sma",
                "name": "简单移动平均线",
                "category": "趋势指标",
                "description": "一定周期内收盘价的算术平均值",
                "parameters": ["period"],
                "default_params": {"period": 20}
            },
            {
                "id": "ema",
                "name": "指数移动平均线",
                "category": "趋势指标", 
                "description": "给予近期价格更高权重的移动平均线",
                "parameters": ["period"],
                "default_params": {"period": 20}
            },
            {
                "id": "macd",
                "name": "MACD",
                "category": "趋势指标",
                "description": "移动平均收敛发散指标",
                "parameters": ["fast", "slow", "signal"],
                "default_params": {"fast": 12, "slow": 26, "signal": 9}
            },
            {
                "id": "rsi",
                "name": "相对强弱指标",
                "category": "动量指标",
                "description": "衡量价格变动速度和幅度的动量振荡器",
                "parameters": ["period"],
                "default_params": {"period": 14}
            },
            {
                "id": "bollinger_bands",
                "name": "布林带",
                "category": "波动率指标",
                "description": "基于移动平均线和标准差的价格通道",
                "parameters": ["period", "std_dev"],
                "default_params": {"period": 20, "std_dev": 2}
            },
            {
                "id": "kdj",
                "name": "KDJ随机指标",
                "category": "动量指标",
                "description": "基于最高价、最低价和收盘价的随机振荡器",
                "parameters": ["k_period", "d_period"],
                "default_params": {"k_period": 9, "d_period": 3}
            },
            {
                "id": "cci",
                "name": "商品通道指数",
                "category": "动量指标",
                "description": "衡量价格偏离统计平均值程度的指标",
                "parameters": ["period"],
                "default_params": {"period": 20}
            },
            {
                "id": "atr",
                "name": "平均真实波幅",
                "category": "波动率指标",
                "description": "衡量市场波动性的指标",
                "parameters": ["period"],
                "default_params": {"period": 14}
            },
            {
                "id": "obv",
                "name": "能量潮指标",
                "category": "成交量指标",
                "description": "基于成交量变化的累积指标",
                "parameters": [],
                "default_params": {}
            },
            {
                "id": "adx",
                "name": "平均方向性指数",
                "category": "趋势指标",
                "description": "衡量趋势强度的指标，不考虑趋势方向",
                "parameters": ["period"],
                "default_params": {"period": 14}
            }
        ]
        return {"success": True, "data": indicators}
    
    @staticmethod
    def calculateIndicator(param):
        """计算指定的技术指标"""
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            indicator_id = param.get('indicator_id', 'sma')
            params = param.get('parameters', {})
            
            if not stokcode:
                return {"error": "股票代码不能为空"}
            
            # 获取股票数据
            conn = pymysql.connect(host='127.0.0.1', user='root', password='123456', database='test', charset='utf8')
            df = pd.read_sql(f"select * from t_stoks2{stokcode} order by yyyymmdd", con=conn)
            conn.close()
            
            if len(df) < 20:
                return {"error": "数据量不足，至少需要20条记录"}
            
            # 数据预处理
            df = df.dropna()
            df['date'] = pd.to_datetime(df['yyyymmdd'].astype(str))
            df = df.sort_values('date').reset_index(drop=True)
            
            # 确保数值列为float类型
            numeric_cols = ['openprice', 'closeprice', 'hiprice', 'lowprice', 'chengjiaoliang', 'chengjiaoe']
            for col in numeric_cols:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # 根据indicator_id计算相应指标
            result = TechnicalIndicatorsController._calculate_indicator(df, indicator_id, params)
            
            if result['success']:
                # 添加基础信息
                result.update({
                    "stock_code": stokcode,
                    "indicator_id": indicator_id,
                    "indicator_name": TechnicalIndicatorsController._get_indicator_name(indicator_id),
                    "parameters": params,
                    "data_points": len(df),
                    "calculation_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
            
            return result
            
        except Exception as e:
            return {"error": f"技术指标计算失败: {str(e)}"}
    
    @staticmethod
    def calculateMultipleIndicators(param):
        """计算多个技术指标"""
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            indicator_configs = param.get('indicators', [])
            
            if not stokcode:
                return {"error": "股票代码不能为空"}
            
            if not indicator_configs:
                # 默认计算常用指标
                indicator_configs = [
                    {"indicator_id": "sma", "parameters": {"period": 20}},
                    {"indicator_id": "ema", "parameters": {"period": 20}},
                    {"indicator_id": "rsi", "parameters": {"period": 14}},
                    {"indicator_id": "macd", "parameters": {"fast": 12, "slow": 26, "signal": 9}},
                    {"indicator_id": "bollinger_bands", "parameters": {"period": 20, "std_dev": 2}}
                ]
            
            # 获取股票数据
            conn = pymysql.connect(host='127.0.0.1', user='root', password='123456', database='test', charset='utf8')
            df = pd.read_sql(f"select * from t_stoks2{stokcode} order by yyyymmdd", con=conn)
            conn.close()
            
            if len(df) < 30:
                return {"error": "数据量不足，至少需要30条记录"}
            
            # 数据预处理
            df = df.dropna()
            df['date'] = pd.to_datetime(df['yyyymmdd'].astype(str))
            df = df.sort_values('date').reset_index(drop=True)
            
            numeric_cols = ['openprice', 'closeprice', 'hiprice', 'lowprice', 'chengjiaoliang', 'chengjiaoe']
            for col in numeric_cols:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            results = []
            
            # 计算每个指标
            for config in indicator_configs:
                indicator_id = config.get('indicator_id')
                params = config.get('parameters', {})
                
                try:
                    result = TechnicalIndicatorsController._calculate_indicator(df, indicator_id, params)
                    if result['success']:
                        result.update({
                            "indicator_id": indicator_id,
                            "indicator_name": TechnicalIndicatorsController._get_indicator_name(indicator_id),
                            "parameters": params
                        })
                        results.append(result)
                    else:
                        results.append({
                            "indicator_id": indicator_id,
                            "indicator_name": TechnicalIndicatorsController._get_indicator_name(indicator_id),
                            "error": result.get('error', '计算失败')
                        })
                except Exception as e:
                    results.append({
                        "indicator_id": indicator_id,
                        "indicator_name": TechnicalIndicatorsController._get_indicator_name(indicator_id),
                        "error": f"计算失败: {str(e)}"
                    })
            
            return {
                "success": True,
                "stock_code": stokcode,
                "indicators": results,
                "data_points": len(df),
                "calculation_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            return {"error": f"多指标计算失败: {str(e)}"}
    
    @staticmethod
    def _calculate_indicator(df, indicator_id, params):
        """计算具体的技术指标"""
        try:
            if indicator_id == 'sma':
                period = params.get('period', 20)
                df['sma'] = df['closeprice'].rolling(window=period).mean()
                values = df[['date_str', 'closeprice', 'sma']].dropna().to_dict('records')
                return {
                    "success": True,
                    "data": values,
                    "latest_value": float(df['sma'].iloc[-1]) if not pd.isna(df['sma'].iloc[-1]) else None,
                    "signal": TechnicalIndicatorsController._get_sma_signal(df, period)
                }
            
            elif indicator_id == 'ema':
                period = params.get('period', 20)
                df['ema'] = df['closeprice'].ewm(span=period).mean()
                values = df[['date_str', 'closeprice', 'ema']].dropna().to_dict('records')
                return {
                    "success": True,
                    "data": values,
                    "latest_value": float(df['ema'].iloc[-1]) if not pd.isna(df['ema'].iloc[-1]) else None,
                    "signal": TechnicalIndicatorsController._get_ema_signal(df, period)
                }
            
            elif indicator_id == 'rsi':
                period = params.get('period', 14)
                delta = df['closeprice'].diff()
                gain = delta.where(delta > 0, 0)
                loss = -delta.where(delta < 0, 0)
                avg_gain = gain.rolling(window=period).mean()
                avg_loss = loss.rolling(window=period).mean()
                rs = avg_gain / avg_loss
                df['rsi'] = 100 - (100 / (1 + rs))
                
                values = df[['date_str', 'closeprice', 'rsi']].dropna().to_dict('records')
                latest_rsi = float(df['rsi'].iloc[-1]) if not pd.isna(df['rsi'].iloc[-1]) else None
                
                return {
                    "success": True,
                    "data": values,
                    "latest_value": latest_rsi,
                    "signal": TechnicalIndicatorsController._get_rsi_signal(latest_rsi),
                    "levels": {"oversold": 30, "overbought": 70}
                }
            
            elif indicator_id == 'macd':
                fast = params.get('fast', 12)
                slow = params.get('slow', 26) 
                signal = params.get('signal', 9)
                
                ema_fast = df['closeprice'].ewm(span=fast).mean()
                ema_slow = df['closeprice'].ewm(span=slow).mean()
                df['macd'] = ema_fast - ema_slow
                df['signal_line'] = df['macd'].ewm(span=signal).mean()
                df['histogram'] = df['macd'] - df['signal_line']
                
                values = df[['date_str', 'closeprice', 'macd', 'signal_line', 'histogram']].dropna().to_dict('records')
                
                return {
                    "success": True,
                    "data": values,
                    "latest_values": {
                        "macd": float(df['macd'].iloc[-1]) if not pd.isna(df['macd'].iloc[-1]) else None,
                        "signal_line": float(df['signal_line'].iloc[-1]) if not pd.isna(df['signal_line'].iloc[-1]) else None,
                        "histogram": float(df['histogram'].iloc[-1]) if not pd.isna(df['histogram'].iloc[-1]) else None
                    },
                    "signal": TechnicalIndicatorsController._get_macd_signal(df)
                }
            
            elif indicator_id == 'bollinger_bands':
                period = params.get('period', 20)
                std_dev = params.get('std_dev', 2)
                
                df['bb_middle'] = df['closeprice'].rolling(window=period).mean()
                bb_std = df['closeprice'].rolling(window=period).std()
                df['bb_upper'] = df['bb_middle'] + (bb_std * std_dev)
                df['bb_lower'] = df['bb_middle'] - (bb_std * std_dev)
                
                values = df[['date_str', 'closeprice', 'bb_upper', 'bb_middle', 'bb_lower']].dropna().to_dict('records')
                
                return {
                    "success": True,
                    "data": values,
                    "latest_values": {
                        "upper": float(df['bb_upper'].iloc[-1]) if not pd.isna(df['bb_upper'].iloc[-1]) else None,
                        "middle": float(df['bb_middle'].iloc[-1]) if not pd.isna(df['bb_middle'].iloc[-1]) else None,
                        "lower": float(df['bb_lower'].iloc[-1]) if not pd.isna(df['bb_lower'].iloc[-1]) else None
                    },
                    "signal": TechnicalIndicatorsController._get_bollinger_signal(df)
                }
            
            elif indicator_id == 'kdj':
                k_period = params.get('k_period', 9)
                d_period = params.get('d_period', 3)
                
                low_min = df['lowprice'].rolling(window=k_period).min()
                high_max = df['hiprice'].rolling(window=k_period).max()
                
                rsv = 100 * (df['closeprice'] - low_min) / (high_max - low_min)
                df['k'] = rsv.ewm(alpha=1/3).mean()
                df['d'] = df['k'].ewm(alpha=1/3).mean()
                df['j'] = 3 * df['k'] - 2 * df['d']
                
                values = df[['date_str', 'closeprice', 'k', 'd', 'j']].dropna().to_dict('records')
                
                return {
                    "success": True,
                    "data": values,
                    "latest_values": {
                        "k": float(df['k'].iloc[-1]) if not pd.isna(df['k'].iloc[-1]) else None,
                        "d": float(df['d'].iloc[-1]) if not pd.isna(df['d'].iloc[-1]) else None,
                        "j": float(df['j'].iloc[-1]) if not pd.isna(df['j'].iloc[-1]) else None
                    },
                    "signal": TechnicalIndicatorsController._get_kdj_signal(df)
                }
            
            else:
                return {"success": False, "error": f"不支持的指标: {indicator_id}"}
            
        except Exception as e:
            return {"success": False, "error": f"指标计算错误: {str(e)}"}
    
    @staticmethod
    def _get_sma_signal(df, period):
        """获取SMA信号"""
        if len(df) < period + 1:
            return "数据不足"
        
        current_price = df['closeprice'].iloc[-1]
        current_sma = df['sma'].iloc[-1]
        
        if current_price > current_sma:
            return "看涨"
        elif current_price < current_sma:
            return "看跌"
        else:
            return "中性"
    
    @staticmethod
    def _get_ema_signal(df, period):
        """获取EMA信号"""
        if len(df) < period + 1:
            return "数据不足"
        
        current_price = df['closeprice'].iloc[-1]
        current_ema = df['ema'].iloc[-1]
        
        if current_price > current_ema:
            return "看涨"
        elif current_price < current_ema:
            return "看跌"
        else:
            return "中性"
    
    @staticmethod
    def _get_rsi_signal(rsi_value):
        """获取RSI信号"""
        if rsi_value is None:
            return "数据不足"
        
        if rsi_value > 70:
            return "超买"
        elif rsi_value < 30:
            return "超卖"
        else:
            return "中性"
    
    @staticmethod
    def _get_macd_signal(df):
        """获取MACD信号"""
        if len(df) < 2:
            return "数据不足"
        
        current_hist = df['histogram'].iloc[-1]
        prev_hist = df['histogram'].iloc[-2]
        
        if pd.isna(current_hist) or pd.isna(prev_hist):
            return "数据不足"
        
        if current_hist > 0 and prev_hist <= 0:
            return "金叉买入"
        elif current_hist < 0 and prev_hist >= 0:
            return "死叉卖出"
        elif current_hist > prev_hist:
            return "看涨"
        elif current_hist < prev_hist:
            return "看跌"
        else:
            return "中性"
    
    @staticmethod
    def _get_bollinger_signal(df):
        """获取布林带信号"""
        if len(df) < 1:
            return "数据不足"
        
        current_price = df['closeprice'].iloc[-1]
        bb_upper = df['bb_upper'].iloc[-1]
        bb_lower = df['bb_lower'].iloc[-1]
        
        if pd.isna(current_price) or pd.isna(bb_upper) or pd.isna(bb_lower):
            return "数据不足"
        
        if current_price >= bb_upper:
            return "超买"
        elif current_price <= bb_lower:
            return "超卖"
        else:
            return "中性"
    
    @staticmethod
    def _get_kdj_signal(df):
        """获取KDJ信号"""
        if len(df) < 2:
            return "数据不足"
        
        k_current = df['k'].iloc[-1]
        d_current = df['d'].iloc[-1]
        k_prev = df['k'].iloc[-2]
        d_prev = df['d'].iloc[-2]
        
        if pd.isna(k_current) or pd.isna(d_current) or pd.isna(k_prev) or pd.isna(d_prev):
            return "数据不足"
        
        if k_current > d_current and k_prev <= d_prev:
            return "金叉买入"
        elif k_current < d_current and k_prev >= d_prev:
            return "死叉卖出"
        elif k_current > 80 and d_current > 80:
            return "超买"
        elif k_current < 20 and d_current < 20:
            return "超卖"
        else:
            return "中性"
    
    @staticmethod
    def _get_indicator_name(indicator_id):
        """获取技术指标名称"""
        names = {
            'sma': '简单移动平均线',
            'ema': '指数移动平均线',
            'macd': 'MACD',
            'rsi': '相对强弱指标',
            'bollinger_bands': '布林带',
            'kdj': 'KDJ随机指标',
            'cci': '商品通道指数',
            'atr': '平均真实波幅',
            'obv': '能量潮指标',
            'adx': '平均方向性指数'
        }
        return names.get(indicator_id, '未知指标')
