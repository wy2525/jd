from utils import getPublicData
from datetime import datetime
from wordcloud import WordCloud, ImageColorGenerator
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw
import numpy as np
import jieba

def getHomeTopLikeCommentsData():
    commentsList = getPublicData.getAllCommentsData()
    commentsListSorted = list(sorted(commentsList,key=lambda x:int(x[2]),reverse=True))[:4]
    return commentsListSorted

def getTagData():
    articleData = getPublicData.getAllData()
    maxLikeNum = 0
    maxLikeAuthorName = ''
    cityDic = {}
    for article in articleData:
        if int(article[1]) > maxLikeNum:
            maxLikeNum = int(article[1])

            maxLikeAuthorName = article[11]
        if article[4] == '无':continue
        if cityDic.get(article[4],-1) == -1:
            cityDic[article[4]] = 1
        else:
            cityDic[article[4]] += 1
    maxCity = list(sorted(cityDic.items(),key=lambda x:x[1],reverse=True))[0][0]


    return len(articleData),maxLikeAuthorName,maxCity



def stopwordslist():
    stopwords = [line.strip() for line in open('./model/stopWords.txt',encoding='UTF-8').readlines()]
    return stopwords
