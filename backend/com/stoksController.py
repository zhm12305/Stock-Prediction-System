from org.mysqlSupport import *
from com.myrequests import loadstock
from com.mysklearn import yuce as predict_yuce
class StoksController:
    def getStocks(param):
        # 兼容不同的参数名
        stokcode = param.get('stokcode', '') or param.get('code', '')
        if not stokcode or stokcode == 'undefined':
            return {"error": "Invalid stock code"}
        sql = 'select yyyymmdd,openprice,closeprice,hiprice,lowprice,chengjiaoliang,chengjiaoe from t_stoks'+stokcode
        print(sql)
        return getmysql(sql);

    def getStocks2(param):
        # 兼容不同的参数名
        stokcode = param.get('stokcode', '') or param.get('code', '')
        if not stokcode or stokcode == 'undefined':
            return {"error": "Invalid stock code"}
        paramtablename = 't_stoks2'+stokcode


        ## 当没有数据时自动获取数据
        tablenames:list = getmysql("show tables")
        for index in range(len(tablenames)):
            ## 便利的表名称
            fortableName = tablenames[index]['Tables_in_test']
            if(paramtablename==fortableName):
                sql = 'select yyyymmdd,openprice,closeprice,hiprice,lowprice,chengjiaoliang,chengjiaoe from ' + paramtablename
                return getmysql(sql);

        ## 如果查询的表不存在就 重新load数据
        loadstock(stokcode)
        sql2 = 'select yyyymmdd,openprice,closeprice,hiprice,lowprice,chengjiaoliang,chengjiaoe from ' + paramtablename
        return getmysql(sql2);

    def yuce(param):
        # 兼容不同的参数名
        stokcode = param.get('stokcode', '') or param.get('code', '')
        if not stokcode or stokcode == 'undefined':
            return {"error": "Invalid stock code"}
        return predict_yuce(stokcode)


    def addmenu(param):
        param['table'] = 't_stokmenu'
        insertmysql(param)

    def getmenus(param):
        return getmysql("select stokcode,stokname,id from t_stokmenu")
    
    def deletemenu(param):
        """删除股票菜单项"""
        try:
            stokcode = param.get('stokcode', '') or param.get('code', '')
            if not stokcode or stokcode == 'undefined':
                return {"error": "股票代码不能为空"}
            
            # 删除菜单项
            sql = f"DELETE FROM t_stokmenu WHERE stokcode = '{stokcode}'"
            result = updatemysql(sql)
            
            if result > 0:
                return {"success": f"成功删除股票 {stokcode}", "deleted": True}
            else:
                return {"error": "未找到要删除的股票", "deleted": False}
                
        except Exception as e:
            return {"error": f"删除失败: {str(e)}", "deleted": False}
