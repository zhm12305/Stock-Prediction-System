from org.mysqlSupport import *
import pandas as pd
import numpy as np
import pymysql
from datetime import datetime
import json
from com.dbHelper import DatabaseHelper

class TradingSignalsController:
    
    @staticmethod
    def getAvailableStrategies(param):
        """获取可用的交易策略列表"""
        strategies = [
            {
                "id": "trend_following",
                "name": "趋势跟踪策略",
                "category": "趋势策略",
                "description": "基于移动平均线和MACD的趋势跟踪策略",
                "risk_level": "中",
                "suitable_market": "趋势明显的市场"
            },
            {
                "id": "mean_reversion",
                "name": "均值回归策略",
                "category": "反转策略",
                "description": "基于布林带和RSI的均值回归策略",
                "risk_level": "中",
                "suitable_market": "震荡市场"
            },
            {
                "id": "momentum",
                "name": "动量策略",
                "category": "动量策略",
                "description": "基于价格动量和成交量的策略",
                "risk_level": "高",
                "suitable_market": "强趋势市场"
            },
            {
                "id": "breakout",
                "name": "突破策略",
                "category": "突破策略",
                "description": "基于价格突破关键阻力位和支撑位的策略",
                "risk_level": "高",
                "suitable_market": "波动较大的市场"
            },
            {
                "id": "multi_factor",
                "name": "多因子综合策略",
                "category": "综合策略",
                "description": "综合多个技术指标的智能策略",
                "risk_level": "中",
                "suitable_market": "各种市场环境"
            }
        ]
        return {"success": True, "data": strategies}
    
    @staticmethod
    def generateSignal(param):
        """生成交易信号"""
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            strategy_id = param.get('strategy_id', 'multi_factor')
            
            if not stokcode:
                return {"error": "股票代码不能为空"}
            
            # 使用DatabaseHelper获取股票数据
            df = DatabaseHelper.get_stock_dataframe(stokcode, order_by_date=True)
            
            if len(df) < 50:
                return {"error": "数据量不足，至少需要50条记录"}
            
            # 根据策略生成信号
            result = TradingSignalsController._generate_strategy_signal(df, strategy_id)
            
            if result['success']:
                result.update({
                    "stock_code": stokcode,
                    "strategy_id": strategy_id,
                    "strategy_name": TradingSignalsController._get_strategy_name(strategy_id),
                    "data_points": len(df),
                    "signal_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
            
            return result
            
        except Exception as e:
            return {"error": f"交易信号生成失败: {str(e)}"}
    
    @staticmethod
    def batchGenerateSignals(param):
        """批量生成多个股票的交易信号"""
        try:
            stock_codes = param.get('stock_codes', [])
            strategy_id = param.get('strategy_id', 'multi_factor')
            
            if not stock_codes:
                # 如果没有指定股票，从菜单表获取所有股票
                menu_stocks = getmysql("select stokcode,stokname from t_stokmenu")
                stock_codes = [stock['stokcode'] for stock in menu_stocks]
            
            if not stock_codes:
                return {"error": "没有可用的股票代码"}
            
            results = []
            
            for stock_code in stock_codes:
                try:
                    # 为每个股票生成信号
                    signal_result = TradingSignalsController.generateSignal({
                        'stokcode': stock_code,
                        'strategy_id': strategy_id
                    })
                    
                    if signal_result.get('success'):
                        results.append(signal_result)
                    else:
                        results.append({
                            "stock_code": stock_code,
                            "error": signal_result.get('error', '信号生成失败')
                        })
                        
                except Exception as e:
                    results.append({
                        "stock_code": stock_code,
                        "error": f"处理失败: {str(e)}"
                    })
            
            # 统计结果
            successful_signals = [r for r in results if 'error' not in r]
            buy_signals = [r for r in successful_signals if r.get('signal', {}).get('action') == 'BUY']
            sell_signals = [r for r in successful_signals if r.get('signal', {}).get('action') == 'SELL']
            hold_signals = [r for r in successful_signals if r.get('signal', {}).get('action') == 'HOLD']
            
            return {
                "success": True,
                "strategy_id": strategy_id,
                "strategy_name": TradingSignalsController._get_strategy_name(strategy_id),
                "total_stocks": len(stock_codes),
                "successful_signals": len(successful_signals),
                "failed_signals": len(stock_codes) - len(successful_signals),
                "statistics": {
                    "buy_signals": len(buy_signals),
                    "sell_signals": len(sell_signals),
                    "hold_signals": len(hold_signals)
                },
                "signals": results,
                "generation_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            return {"error": f"批量信号生成失败: {str(e)}"}
    
    @staticmethod
    def _generate_strategy_signal(df, strategy_id):
        """根据策略ID生成具体的交易信号"""
        try:
            if strategy_id == 'trend_following':
                return TradingSignalsController._trend_following_strategy(df)
            elif strategy_id == 'mean_reversion':
                return TradingSignalsController._mean_reversion_strategy(df)
            elif strategy_id == 'momentum':
                return TradingSignalsController._momentum_strategy(df)
            elif strategy_id == 'breakout':
                return TradingSignalsController._breakout_strategy(df)
            elif strategy_id == 'multi_factor':
                return TradingSignalsController._multi_factor_strategy(df)
            else:
                return {"success": False, "error": f"不支持的策略: {strategy_id}"}
                
        except Exception as e:
            return {"success": False, "error": f"策略计算错误: {str(e)}"}
    
    @staticmethod
    def _trend_following_strategy(df):
        """趋势跟踪策略"""
        # 计算技术指标
        df['sma_20'] = df['closeprice'].rolling(window=20).mean()
        df['sma_50'] = df['closeprice'].rolling(window=50).mean()
        
        # MACD
        ema12 = df['closeprice'].ewm(span=12).mean()
        ema26 = df['closeprice'].ewm(span=26).mean()
        df['macd'] = ema12 - ema26
        df['signal_line'] = df['macd'].ewm(span=9).mean()
        df['macd_histogram'] = df['macd'] - df['signal_line']
        
        # 获取最新数据
        latest = df.iloc[-1]
        prev = df.iloc[-2] if len(df) > 1 else latest
        
        signal_strength = 0
        reasons = []
        
        # 移动平均线信号
        if latest['closeprice'] > latest['sma_20']:
            signal_strength += 1
            reasons.append("价格高于20日均线")
        else:
            signal_strength -= 1
            reasons.append("价格低于20日均线")
        
        if latest['sma_20'] > latest['sma_50']:
            signal_strength += 1
            reasons.append("短期均线在长期均线之上")
        else:
            signal_strength -= 1
            reasons.append("短期均线在长期均线之下")
        
        # MACD信号
        if latest['macd_histogram'] > 0 and prev['macd_histogram'] <= 0:
            signal_strength += 2
            reasons.append("MACD金叉")
        elif latest['macd_histogram'] < 0 and prev['macd_histogram'] >= 0:
            signal_strength -= 2
            reasons.append("MACD死叉")
        elif latest['macd_histogram'] > prev['macd_histogram']:
            signal_strength += 0.5
            reasons.append("MACD柱状线增强")
        else:
            signal_strength -= 0.5
            reasons.append("MACD柱状线减弱")
        
        # 确定信号
        if signal_strength >= 2:
            action = "BUY"
            confidence = min(signal_strength / 4 * 100, 100)
        elif signal_strength <= -2:
            action = "SELL"
            confidence = min(abs(signal_strength) / 4 * 100, 100)
        else:
            action = "HOLD"
            confidence = 50
        
        return {
            "success": True,
            "signal": {
                "action": action,
                "confidence": round(confidence, 2),
                "strength": round(signal_strength, 2),
                "reasons": reasons,
                "current_price": float(latest['closeprice']),
                "target_price": None,
                "stop_loss": None
            },
            "technical_data": {
                "sma_20": float(latest['sma_20']) if not pd.isna(latest['sma_20']) else None,
                "sma_50": float(latest['sma_50']) if not pd.isna(latest['sma_50']) else None,
                "macd": float(latest['macd']) if not pd.isna(latest['macd']) else None,
                "macd_signal": float(latest['signal_line']) if not pd.isna(latest['signal_line']) else None,
                "macd_histogram": float(latest['macd_histogram']) if not pd.isna(latest['macd_histogram']) else None
            }
        }
    
    @staticmethod
    def _mean_reversion_strategy(df):
        """均值回归策略"""
        # 计算布林带
        df['bb_middle'] = df['closeprice'].rolling(window=20).mean()
        bb_std = df['closeprice'].rolling(window=20).std()
        df['bb_upper'] = df['bb_middle'] + (bb_std * 2)
        df['bb_lower'] = df['bb_middle'] - (bb_std * 2)
        
        # 计算RSI
        delta = df['closeprice'].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        avg_gain = gain.rolling(window=14).mean()
        avg_loss = loss.rolling(window=14).mean()
        rs = avg_gain / avg_loss
        df['rsi'] = 100 - (100 / (1 + rs))
        
        latest = df.iloc[-1]
        signal_strength = 0
        reasons = []
        
        # 布林带信号
        if latest['closeprice'] <= latest['bb_lower']:
            signal_strength += 2
            reasons.append("价格触及布林带下轨")
        elif latest['closeprice'] >= latest['bb_upper']:
            signal_strength -= 2
            reasons.append("价格触及布林带上轨")
        
        # RSI信号
        if latest['rsi'] <= 30:
            signal_strength += 1.5
            reasons.append("RSI超卖")
        elif latest['rsi'] >= 70:
            signal_strength -= 1.5
            reasons.append("RSI超买")
        
        # 确定信号
        if signal_strength >= 2:
            action = "BUY"
            confidence = min(signal_strength / 3.5 * 100, 100)
        elif signal_strength <= -2:
            action = "SELL"  
            confidence = min(abs(signal_strength) / 3.5 * 100, 100)
        else:
            action = "HOLD"
            confidence = 50
        
        return {
            "success": True,
            "signal": {
                "action": action,
                "confidence": round(confidence, 2),
                "strength": round(signal_strength, 2),
                "reasons": reasons,
                "current_price": float(latest['closeprice'])
            },
            "technical_data": {
                "bb_upper": float(latest['bb_upper']) if not pd.isna(latest['bb_upper']) else None,
                "bb_middle": float(latest['bb_middle']) if not pd.isna(latest['bb_middle']) else None,
                "bb_lower": float(latest['bb_lower']) if not pd.isna(latest['bb_lower']) else None,
                "rsi": float(latest['rsi']) if not pd.isna(latest['rsi']) else None
            }
        }
    
    @staticmethod
    def _momentum_strategy(df):
        """动量策略"""
        # 计算价格变化率
        df['price_change_5'] = df['closeprice'].pct_change(5) * 100
        df['price_change_10'] = df['closeprice'].pct_change(10) * 100
        
        # 计算成交量相对强度
        df['volume_sma'] = df['chengjiaoliang'].rolling(window=20).mean()
        df['volume_ratio'] = df['chengjiaoliang'] / df['volume_sma']
        
        latest = df.iloc[-1]
        signal_strength = 0
        reasons = []
        
        # 价格动量信号
        if latest['price_change_5'] > 5:
            signal_strength += 1.5
            reasons.append("5日价格动量强劲")
        elif latest['price_change_5'] < -5:
            signal_strength -= 1.5
            reasons.append("5日价格动量疲弱")
        
        if latest['price_change_10'] > 10:
            signal_strength += 1
            reasons.append("10日价格动量良好")
        elif latest['price_change_10'] < -10:
            signal_strength -= 1
            reasons.append("10日价格动量不佳")
        
        # 成交量确认
        if latest['volume_ratio'] > 1.5:
            signal_strength += 0.5
            reasons.append("成交量放大确认")
        elif latest['volume_ratio'] < 0.8:
            signal_strength -= 0.5
            reasons.append("成交量萎缩")
        
        # 确定信号
        if signal_strength >= 2:
            action = "BUY"
            confidence = min(signal_strength / 3 * 100, 100)
        elif signal_strength <= -2:
            action = "SELL"
            confidence = min(abs(signal_strength) / 3 * 100, 100)
        else:
            action = "HOLD"
            confidence = 50
        
        return {
            "success": True,
            "signal": {
                "action": action,
                "confidence": round(confidence, 2),
                "strength": round(signal_strength, 2),
                "reasons": reasons,
                "current_price": float(latest['closeprice'])
            },
            "technical_data": {
                "price_change_5d": float(latest['price_change_5']) if not pd.isna(latest['price_change_5']) else None,
                "price_change_10d": float(latest['price_change_10']) if not pd.isna(latest['price_change_10']) else None,
                "volume_ratio": float(latest['volume_ratio']) if not pd.isna(latest['volume_ratio']) else None
            }
        }
    
    @staticmethod
    def _breakout_strategy(df):
        """突破策略"""
        # 计算高点和低点
        df['high_20'] = df['hiprice'].rolling(window=20).max()
        df['low_20'] = df['lowprice'].rolling(window=20).min()
        
        latest = df.iloc[-1]
        prev = df.iloc[-2] if len(df) > 1 else latest
        
        signal_strength = 0
        reasons = []
        
        # 突破信号
        if latest['closeprice'] > prev['high_20'] and latest['closeprice'] == latest['hiprice']:
            signal_strength += 3
            reasons.append("向上突破20日高点")
        elif latest['closeprice'] < prev['low_20'] and latest['closeprice'] == latest['lowprice']:
            signal_strength -= 3
            reasons.append("向下突破20日低点")
        
        # 成交量确认
        volume_avg = df['chengjiaoliang'].rolling(window=10).mean().iloc[-1]
        if latest['chengjiaoliang'] > volume_avg * 1.5:
            signal_strength += 1 if signal_strength > 0 else -1
            reasons.append("成交量放大确认突破")
        
        # 确定信号
        if signal_strength >= 2.5:
            action = "BUY"
            confidence = min(signal_strength / 4 * 100, 100)
        elif signal_strength <= -2.5:
            action = "SELL"
            confidence = min(abs(signal_strength) / 4 * 100, 100)
        else:
            action = "HOLD"
            confidence = 50
        
        return {
            "success": True,
            "signal": {
                "action": action,
                "confidence": round(confidence, 2),
                "strength": round(signal_strength, 2),
                "reasons": reasons,
                "current_price": float(latest['closeprice'])
            },
            "technical_data": {
                "resistance_level": float(latest['high_20']) if not pd.isna(latest['high_20']) else None,
                "support_level": float(latest['low_20']) if not pd.isna(latest['low_20']) else None,
                "volume": int(latest['chengjiaoliang']) if not pd.isna(latest['chengjiaoliang']) else None
            }
        }
    
    @staticmethod
    def _multi_factor_strategy(df):
        """多因子综合策略"""
        # 获取各个策略的信号
        trend_result = TradingSignalsController._trend_following_strategy(df)
        mean_reversion_result = TradingSignalsController._mean_reversion_strategy(df)
        momentum_result = TradingSignalsController._momentum_strategy(df)
        
        # 计算综合得分
        total_strength = 0
        total_weight = 0
        all_reasons = []
        
        # 趋势策略权重40%
        if trend_result['success']:
            weight = 0.4
            strength = trend_result['signal']['strength']
            total_strength += strength * weight
            total_weight += weight
            all_reasons.extend([f"趋势策略: {r}" for r in trend_result['signal']['reasons']])
        
        # 均值回归策略权重30%
        if mean_reversion_result['success']:
            weight = 0.3
            strength = mean_reversion_result['signal']['strength']
            total_strength += strength * weight
            total_weight += weight
            all_reasons.extend([f"均值回归: {r}" for r in mean_reversion_result['signal']['reasons']])
        
        # 动量策略权重30%
        if momentum_result['success']:
            weight = 0.3
            strength = momentum_result['signal']['strength']
            total_strength += strength * weight
            total_weight += weight
            all_reasons.extend([f"动量策略: {r}" for r in momentum_result['signal']['reasons']])
        
        # 计算最终信号
        if total_weight > 0:
            final_strength = total_strength / total_weight
        else:
            final_strength = 0
        
        # 确定最终动作
        if final_strength >= 1:
            action = "BUY"
            confidence = min(final_strength / 2 * 100, 100)
        elif final_strength <= -1:
            action = "SELL"
            confidence = min(abs(final_strength) / 2 * 100, 100)
        else:
            action = "HOLD"
            confidence = 50 + abs(final_strength) * 25
        
        latest = df.iloc[-1]
        
        return {
            "success": True,
            "signal": {
                "action": action,
                "confidence": round(confidence, 2),
                "strength": round(final_strength, 2),
                "reasons": all_reasons,
                "current_price": float(latest['closeprice']),
                "sub_strategies": {
                    "trend_following": trend_result['signal']['action'],
                    "mean_reversion": mean_reversion_result['signal']['action'],
                    "momentum": momentum_result['signal']['action']
                }
            },
            "technical_data": {
                "trend_data": trend_result['technical_data'],
                "mean_reversion_data": mean_reversion_result['technical_data'],
                "momentum_data": momentum_result['technical_data']
            }
        }
    
    @staticmethod
    def _get_strategy_name(strategy_id):
        """获取策略名称"""
        names = {
            'trend_following': '趋势跟踪策略',
            'mean_reversion': '均值回归策略',
            'momentum': '动量策略',
            'breakout': '突破策略',
            'multi_factor': '多因子综合策略'
        }
        return names.get(strategy_id, '未知策略')
