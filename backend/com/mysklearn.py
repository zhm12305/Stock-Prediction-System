# 导入必要的库
import pandas as pd
from sklearn.linear_model import LinearRegression
import pymysql  # MySQL数据库连接库
def yuce(stokcode:str):
    conn = pymysql.connect(host='127.0.0.1',
                           user='root',
                           password='123456',
                           database='test',
                           charset='utf8')
    df = pd.read_sql("select yyyymmdd,openprice,closeprice,hiprice,lowprice,chengjiaoliang,chengjiaoe,nextopenprice,nextcloseprice,nextlowprice,nexthiprice from t_stoks2"+stokcode, con=conn)
    X = df[['openprice','closeprice','hiprice','lowprice','chengjiaoliang','chengjiaoe']]
    openprice_y = df ['nextopenprice']
    closeprice_y = df['nextcloseprice']
    lowprice_y = df['nextlowprice']
    hiprice_y = df['nexthiprice']

    openprice_model = LinearRegression()
    closeprice_model = LinearRegression()
    lowprice_model = LinearRegression()
    hiprice_model = LinearRegression()

    openprice_model.fit(X, openprice_y)
    closeprice_model.fit(X, closeprice_y)
    lowprice_model.fit(X, lowprice_y)
    hiprice_model.fit(X, hiprice_y)


    # 4. 使用模型预测（示例：使用最后一行数据进行预测）
    last_day_data = X.iloc[-1:].values  # 获取最后一天的数据


    openprice_resultarr = openprice_model.predict(last_day_data)
    closeprice_resultarr = closeprice_model.predict(last_day_data)
    lowprice_resultarr = lowprice_model.predict(last_day_data)
    hiprice_resultarr = hiprice_model.predict(last_day_data)
    openprice_result = f"{openprice_resultarr[0]:.2f}"
    closeprice_result = f"{closeprice_resultarr[0]:.2f}"
    lowprice_result = f"{lowprice_resultarr[0]:.2f}"
    hiprice_result = f"{hiprice_resultarr[0]:.2f}"
    return  [openprice_result,closeprice_result,lowprice_result,hiprice_result]



if __name__ == '__main__':
    arr = yuce("300750")
    print(arr[0])
    print(arr[1])
    print(arr[2])
    print(arr[3])
##     # 删除最后一行（因为没有次日数据）df = df[:-1]

