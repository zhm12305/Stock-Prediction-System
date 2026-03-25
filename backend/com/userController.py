##from org.mysqlSupport import *

from staticdata.datas import Datas
class UserController:

    ##def getStocks(param):
        ##sql = 'select yyyymmdd,openprice,closeprice,hiprice,lowprice,chengjiaoliang,chengjiaoe from t_stoks2'
        ##return getmysql(sql);

    def getUsers(a):
        return Datas.getUsers()

    def addUser(user:dict):
        Datas.addUser(user)
        return True

    def deleteUser(param:dict):
        Datas.deleteUser(param)

    def updateUser(param:dict):
        Datas.updateUser(param)
