from utils import getPublicData
import jieba
import matplotlib.pyplot as plt
from wordcloud import WordCloud, ImageColorGenerator
from PIL import Image                   # 图片处理
import numpy as np
from snownlp import SnowNLP

def getTypeList():
    typeList = list(set([x[8] for x in getPublicData.getAllData()]))
    return typeList

def getArticleCharOneData():
    productList = getPublicData.getAllData()
    xData = []
    # rangeNum = 1000
    # for item in range(1,15):
    #     xData.append(str(rangeNum * item)+ '-' + str(rangeNum*(item+1)))
    xData = ['50-100', '100-150', '150-200', '200-500', '500-1000', '1000以上']

    yData = [0 for x in range(len(xData))]
    for product in productList:

        if float(product[2])<1000:
            yData[0] += 1
        elif float(product[2])<1500:
            yData[1] += 1
        elif float(product[2])<2000:
            yData[2] += 1
        elif float(product[2])<5000:
            yData[3] += 1
        elif float(product[2])<10000:
            yData[4] += 1
        elif float(product[2])<15000:
            yData[5] += 1
    print("yData----",yData)
    return xData,yData

def getArticleCharTwoData():
    productList = getPublicData.getAllData()
    xData = []
    # rangeNum = 1000
    # for item in range(1,15):
    #     xData.append(str(rangeNum * item)+ '-' + str(rangeNum*(item+1)))
    xData = ['50-100', '100-150', '150-200', '200-500', '500-1000', '1000以上']

    yData = [0 for x in range(len(xData))]
    for product in productList:
        try:
            if float(product[3].lstrip("￥")) < 1000:
                yData[0] += 1
            elif float(product[3].lstrip("￥")) < 1500:
                yData[1] += 1
            elif float(product[3].lstrip("￥")) < 2000:
                yData[2] += 1
            elif float(product[3].lstrip("￥")) < 5000:
                yData[3] += 1
            elif float(product[3].lstrip("￥")) < 10000:
                yData[4] += 1
            elif float(product[3].lstrip("￥")) < 15000:
                yData[5] += 1
        except:
            pass
    print("yData----", yData)
    return xData, yData

def getArticleCharThreeData(defaultType):
    articleList = getPublicData.getAllData()
    xData = []
    rangeNum = 50
    for item in range(1, 30):
        xData.append(str(rangeNum * item) + '-' + str(rangeNum * (item + 1)))
    yData = [0 for x in range(len(xData))]
    for article in articleList:
        if article[8] != defaultType:
            for item in range(29):
                if int(article[2]) < rangeNum * (item + 2):
                    yData[item] += 1
                    break
    return xData, yData

def getGeoCharDataTwo():
    cityList = getPublicData.cityList
    commentList = getPublicData.getAllCommentsData()
    cityDic = {}
    for comment in commentList:
        if comment[3] == '无': continue
        for j in cityList:
            if j['province'].find(comment[3]) != -1:
                if cityDic.get(j['province'], -1) == -1:
                    cityDic[j['province']] = 1
                else:
                    cityDic[j['province']] += 1

    cityDicList = []
    for key, value in cityDic.items():
        cityDicList.append({
            'name': key,
            'value': value
        })
    return cityDicList


def getGeoCharDataOne():
    cityList = getPublicData.cityList
    articleList = getPublicData.getAllData()

    cityDic = {}
    for article in articleList:
        if article[8] == '无':continue
        for j in cityList:
                if j['province'].find(article[8]) != -1:
                    if cityDic.get(j['province'],-1) == -1:
                        cityDic[j['province']] = 1
                    else:
                        cityDic[j['province']] += 1

    cityDicList = []
    for key, value in cityDic.items():
        cityDicList.append({
            'name': key,
            'value': value
        })
    return cityDicList


def stopwordslist():
    stopwords = [line.strip() for line in open('./model/stopWords.txt',encoding='UTF-8').readlines()]
    return stopwords

def getContentCloud():
    text = ''
    stopwords = stopwordslist()
    articleList = getPublicData.getAllData()
    for article in articleList:
        text += article[5]
    cut = jieba.cut(text)
    newCut = []
    for word in cut:
        if word not in stopwords: newCut.append(word)
    string = ' '.join(newCut)
    img = Image.open('./static/content.jpg')  # 打开遮罩图片
    img_arr = np.array(img)  # 将图片转化为列表
    wc = WordCloud(
        width=1000, height=600,
        background_color='white',
        colormap='Blues',
        font_path='STHUPO.TTF',
        mask=img_arr,
    )
    wc.generate_from_text(string)

    # 绘制图片
    fig = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')  # 不显示坐标轴

    # 显示生成的词语图片
    # plt.show()

    # 输入词语图片到文件

    plt.savefig('./static/contentCloud.jpg', dpi=500)

def getCommentContentCloud():
    text = ''
    stopwords = stopwordslist()
    commentsList = getPublicData.getAllCommentsData()
    for comment in commentsList:
        text += comment[4]
    cut = jieba.cut(text)
    newCut = []
    for word in cut:
        if word not in stopwords:newCut.append(word)
    string = ' '.join(newCut)
    img = Image.open('./static/comment.jpg')  # 打开遮罩图片
    img_arr = np.array(img)  # 将图片转化为列表
    wc = WordCloud(
        width=1000, height=600,
        background_color='white',
        colormap='Blues',
        font_path='STHUPO.TTF',
        mask=img_arr,
    )
    wc.generate_from_text(string)

    # 绘制图片
    fig = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')  # 不显示坐标轴

    # 显示生成的词语图片
    # plt.show()

    # 输入词语图片到文件

    plt.savefig('./static/commentCloud.jpg', dpi=500)

def getYuQingCharDataOne():
    productList = getPublicData.getAllData()
    print(productList)
    tags = [product[7] for product in productList]
    xData = list(set(tags))
    yData = [0 for i in xData]
    for x in xData:
        yData[xData.index(x)] = tags.count(x)

    bieData = []
    for nn in range(0,len(xData)):
        bieData.append(
            {
                'name': xData[nn],
                'value': yData[nn]
            }
        )
    return xData,yData,bieData



