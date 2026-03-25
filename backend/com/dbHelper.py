import pandas as pd
import pymysql
import warnings
import json
from datetime import datetime

class DatabaseHelper:
    """数据库操作辅助类，解决pandas和JSON序列化问题"""
    
    @staticmethod
    def get_stock_dataframe(stokcode, order_by_date=False):
        """
        获取股票数据DataFrame，自动处理pandas警告和JSON序列化问题
        """
        conn = None
        try:
            # 建立数据库连接
            conn = pymysql.connect(
                host='127.0.0.1', 
                user='root', 
                password='123456', 
                database='test', 
                charset='utf8'
            )
            
            # 构建SQL查询
            sql = f"select * from t_stoks2{stokcode}"
            if order_by_date:
                sql += " order by yyyymmdd"
            
            # 尝试使用SQLAlchemy连接避免警告
            connection_string = "mysql+pymysql://root:123456@127.0.0.1:3306/test"
            try:
                df = pd.read_sql(sql, con=connection_string)
            except Exception:
                # 如果SQLAlchemy连接失败，使用原有方式但忽略警告
                warnings.filterwarnings('ignore', message='pandas only supports SQLAlchemy')
                df = pd.read_sql(sql, con=conn)
            
            # 数据预处理
            if not df.empty:
                df = df.dropna()
                
                # 处理日期列，避免JSON序列化问题
                if 'yyyymmdd' in df.columns:
                    df['date'] = pd.to_datetime(df['yyyymmdd'].astype(str))
                    df['date_str'] = df['date'].dt.strftime('%Y-%m-%d')
                    if order_by_date:
                        df = df.sort_values('date').reset_index(drop=True)
                    df = df.drop('date', axis=1)
                
                # 确保数值列为float类型
                numeric_cols = ['openprice', 'closeprice', 'hiprice', 'lowprice', 'chengjiaoliang', 'chengjiaoe']
                for col in numeric_cols:
                    if col in df.columns:
                        df[col] = pd.to_numeric(df[col], errors='coerce')
            
            return df
            
        except Exception as e:
            print(f"Error getting stock data for {stokcode}: {str(e)}")
            return pd.DataFrame()
        finally:
            if conn:
                conn.close()
    
    @staticmethod
    def dataframe_to_json_safe(df):
        """
        将DataFrame转换为JSON安全的格式
        处理Timestamp、NaN等JSON不支持的类型
        """
        if df.empty:
            return []
        
        try:
            # 转换为字典列表
            records = df.to_dict('records')
            
            # 处理每条记录中的特殊类型
            for record in records:
                for key, value in record.items():
                    # 处理pandas Timestamp
                    if pd.isna(value):
                        record[key] = None
                    elif isinstance(value, (pd.Timestamp, datetime)):
                        record[key] = value.strftime('%Y-%m-%d %H:%M:%S') if hasattr(value, 'strftime') else str(value)
                    elif isinstance(value, (pd.Series, pd.DataFrame)):
                        record[key] = value.tolist() if hasattr(value, 'tolist') else str(value)
                    elif pd.isna(value):
                        record[key] = None
            
            return records
        except Exception as e:
            print(f"Error converting DataFrame to JSON: {str(e)}")
            return []
    
    @staticmethod
    def suppress_sklearn_warnings():
        """抑制sklearn特征名称警告"""
        warnings.filterwarnings('ignore', 
                              message='X does not have valid feature names')
        warnings.filterwarnings('ignore', 
                              category=UserWarning, 
                              module='sklearn')

