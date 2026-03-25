## 用 python 的 requests 请求 web 服务器 获取json数据
import  pandas
import  requests
import  json
from  sqlalchemy import create_engine  ##用于创建数据库连接

def getDF(stokcode:str):
    # 参数验证
    if not stokcode or stokcode == 'undefined' or len(stokcode) < 6:
        raise ValueError(f"Invalid stock code: {stokcode}")
    
    prefix = stokcode[0:1]
    url=""
    if(prefix=='6'):
        url = "https://push2his.eastmoney.com/api/qt/stock/kline/get?cb=jQuery35107455327441044584_1757988786329&secid=1."+stokcode+"&ut=fa5fd1943c7b386f172d6893dbfba10b&fields1=f1%2Cf2%2Cf3%2Cf4%2Cf5%2Cf6&fields2=f51%2Cf52%2Cf53%2Cf54%2Cf55%2Cf56%2Cf57%2Cf58%2Cf59%2Cf60%2Cf61&klt=101&fqt=1&end=20500101&lmt=120&_=1757988786395"
    elif (prefix == '0'):
        url = "https://push2his.eastmoney.com/api/qt/stock/kline/get?cb=jQuery351012740452123963297_1757989058809&secid=0."+stokcode+"&ut=fa5fd1943c7b386f172d6893dbfba10b&fields1=f1%2Cf2%2Cf3%2Cf4%2Cf5%2Cf6&fields2=f51%2Cf52%2Cf53%2Cf54%2Cf55%2Cf56%2Cf57%2Cf58%2Cf59%2Cf60%2Cf61&klt=101&fqt=1&end=20500101&lmt=120&_=1757989058823"
    elif (prefix=='3'):
        url = "https://push2his.eastmoney.com/api/qt/stock/kline/get?cb=jQuery351038401429177686175_1757989231680&secid=0."+stokcode+"&ut=fa5fd1943c7b386f172d6893dbfba10b&fields1=f1%2Cf2%2Cf3%2Cf4%2Cf5%2Cf6&fields2=f51%2Cf52%2Cf53%2Cf54%2Cf55%2Cf56%2Cf57%2Cf58%2Cf59%2Cf60%2Cf61&klt=101&fqt=1&end=20500101&lmt=120&_=1757989231712"

    ## 用 request 请求 web服务一个地址 返回响应对象
    ##response = requests.get("https://push2his.eastmoney.com/api/qt/stock/kline/get?cb=jQuery351035073994364798167_1757386433964&secid=1.600118&ut=fa5fd1943c7b386f172d6893dbfba10b&fields1=f1%2Cf2%2Cf3%2Cf4%2Cf5%2Cf6&fields2=f51%2Cf52%2Cf53%2Cf54%2Cf55%2Cf56%2Cf57%2Cf58%2Cf59%2Cf60%2Cf61&klt=101&fqt=1&end=20500101&lmt=120&_=1757386433984")
    response = requests.get(url)

    text = response.text
    letindex = text.find("(")+1 #左括号出现的索引位置
    reight = text.find(")")     #右做括号出现的索引位置
    ## 把 响应数据 中间的json部分提取出来
    jsonstr = text[letindex:reight]
    ## 把json格式的字符串转成 jsonArray 对应python 的 list类型    jsonobject  对应python 的字典类型 dict
    jsonobj:dict = json.loads(jsonstr)
    code = jsonobj['data']['code']
    name = jsonobj['data']['name']
    print(jsonobj['data']['klines'])
    ## 把k线数据转成pandas
    df:pandas.DataFrame = pandas.DataFrame(jsonobj['data']['klines'],columns=['lines'])
    return df

def addyyyymmdd(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[0]

def addopenprice(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[1]

def addcloseprice(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[2]

def addhiprice(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[3]

def addlowprice(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[4]
def addchengjiaoliang(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[5]
def addchengjiaoe(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[6]

def addzhenfu(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[7]
def addzhangdiefu(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[8]
def addzhangdieer(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[9]

def addhuanshoulv(series:pandas.Series):
    arr = series.values[0].split(",")
    return arr[10]


def saveDFtoMysql(df:pandas.DataFrame,stokcode:str):
    uri = 'mysql+pymysql://root:123456@localhost/test'
    connnection = create_engine(uri) ## 连接
    df.to_sql("t_stoks2"+stokcode,con=connnection, index=False, if_exists='replace')

    ## 就是根据传入的股票代码 load数据到 数据库  数据库名称为test  表名称为 t_stoks2 + code   t_stoks2601328
def loadstock(stokcode:str):
    df = getDF(stokcode)
    df['yyyymmdd'] = df.apply(addyyyymmdd,axis=1)
    df['openprice'] = df.apply(addopenprice, axis=1)
    df['closeprice'] = df.apply(addcloseprice, axis=1)
    df['hiprice'] = df.apply(addhiprice, axis=1)
    df['lowprice'] = df.apply(addlowprice, axis=1)
    df['chengjiaoliang'] = df.apply(addchengjiaoliang, axis=1)
    df['chengjiaoe'] = df.apply(addchengjiaoe, axis=1)
    df['zhenfu'] = df.apply(addzhenfu, axis=1)
    df['zhangdiefu'] = df.apply(addzhangdiefu, axis=1)
    df['zhangdieer'] = df.apply(addzhangdieer, axis=1)
    df['huanshoulv'] = df.apply(addhuanshoulv, axis=1)
    df.drop("lines", axis=1, inplace=True)
    ## 添加新的列 值 为 df['closeprice'] 下一行的
    df['nextcloseprice'] = df['closeprice'].shift(-1)
    df['nextopenprice'] = df['openprice'].shift(-1)
    df['nexthiprice'] = df['hiprice'].shift(-1)
    df['nextlowprice'] = df['lowprice'].shift(-1)
    # 删除最后一行（因为没有次日数据）
    df = df[:-1]

    ## df.to_excel('d:/output.xlsx', index=False)
    saveDFtoMysql(df,stokcode)


# 为了兼容后端调用逻辑，创建Myrequests类
class Myrequests:
    @staticmethod
    def loadstock(param):
        """
        加载股票数据到数据库
        """
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            if not stokcode or stokcode == 'undefined':
                return {"error": "Invalid stock code"}
            
            loadstock(stokcode)
            return {"success": f"Stock {stokcode} data loaded successfully"}
        except Exception as e:
            return {"error": f"Failed to load stock data: {str(e)}"}
    
    @staticmethod
    def getDF(param):
        """
        获取股票DataFrame数据
        """
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            if not stokcode or stokcode == 'undefined':
                return {"error": "Invalid stock code"}
            
            df = getDF(stokcode)
            return {"success": f"Stock {stokcode} DataFrame retrieved", "data": df.to_dict()}
        except Exception as e:
            return {"error": f"Failed to get stock data: {str(e)}"}





