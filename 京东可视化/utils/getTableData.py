from utils.getPublicData import *
from datetime import datetime
from snownlp import SnowNLP
def getTableDataPageData():
    return getAllCiPingTotal()

def getTableData(hotWord):
    commentList = getAllCommentsData()
    tableData =[]
    for comment in commentList:
        if comment[4].find(hotWord) != -1:
            tableData.append(comment)
    return tableData

def getTableDataEchartsData(hotWord):
    tableList = getTableData(hotWord)
    xData = [x[1] for x in tableList]
    xData = list(set(xData))
    xData = list(sorted(xData,key=lambda x:datetime.strptime(x,'%Y-%m-%d').timestamp(),reverse=True))
    yData = [0 for x in range(len(xData))]
    for comment in tableList:
        for index,x in enumerate(xData):
            if comment[1] == x:
                yData[index] += 1
    return xData,yData

def getTableDataArticle():

    tableList = getAllData()
    return tableList




