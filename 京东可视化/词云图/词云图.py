import numpy as np
from PIL import Image
import pandas as pd
import jieba.analyse  # 引入词库
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from collections import Counter
import matplotlib.colors as colors
# 显示中文，Windows系统
plt.rcParams['font.sans-serif'] = 'SimHei'
# 支持符号
plt.rcParams['axes.unicode_minus'] = False
def get_Word_cloud_diagrams(counterfeit, colormaps, topK, datas, file_name):
    wordcloud=WordCloud()
    # 读取停用词
    text_temp_list = list()
    with open('stop_words.txt', 'r', encoding='utf-8')as f:
       text_temp_list.append(f.read())
    text_list = ''.join(text_temp_list).replace("\ufeff", "").split('\n')
    content_list = list()
    # 去除停用词
    for data in datas:
        content = str(data)
        for text in text_list:
            content = content.replace(text, "").replace("\n", "")
        content_list.append(content)
    # 数据造假
    content_list.append(counterfeit)
    print('词云图生成中-----------------')
    #对mylist进行遍历,并将其做分词切割后做成列表
    word_list = [''.join(jieba.cut(sentence)) for sentence in content_list]
    #将word_list内的元素用空格连接起来，以便于计算词频
    new_text = ''.join(word_list)
    #根据词频生成词云
    con_words = [x for x in jieba.cut(new_text) if len(x) >= 2]
    fq_list = Counter(con_words).most_common()
    fq_dict = dict(fq_list)
    #设置词云的字体和背景颜色
    wc = WordCloud(
                    # 粗simhei.ttf   细simsun.ttc
                    font_path='simsun.ttc',
                    background_color='white',
                    margin=2,
                    scale=32,
                    mode="RGBA",
                    max_words=2000,
                    # mask=mask, # 背景图片
                    # colormap=colormaps,  # 指定颜色
                   ).fit_words(fq_dict)
    plt.figure(figsize=(6, 6),dpi=350)
    plt.imshow(wc,interpolation='bilinear')
    plt.axis('off')
    # plt.show()
    #把词云图保存下来
    wc.to_file(f'../static/image/{file_name}')
    print('词云图生成完毕----------------')

if __name__ == '__main__':
    # 数据造假
    counterfeit = ''
    # 字体颜色
    colormaps = colors.ListedColormap(["#000000"])
    # 背景图片
    # mask = Image.open('bj.png')
    # 柱形图参数
    topK = 10
    # 读取数据--------------------
    # 读取大数据文件
    file_name3 = 'commentCloud.png'

    import pymysql

    # 数据库连接配置
    config = {
        'host': 'localhost',
        'user': 'root',
        'password': '123456',
        'database': 'jd_jiadian_web',
        'charset': 'utf8mb4',
        'cursorclass': pymysql.cursors.DictCursor
    }

    # 连接到数据库
    connection = pymysql.connect(**config)
    datas3 = []
    try:
        with connection.cursor() as cursor:
            # 步骤1: 查找province为成都的数据
            sql_select = "SELECT * FROM comment"
            cursor.execute(sql_select)

            # 假设我们将结果存储在一个列表中
            data = cursor.fetchall()
            print(data)
            for i in data:
                datas3.append(i["data"])

    finally:
        connection.close()

    get_Word_cloud_diagrams(counterfeit=counterfeit, colormaps=colormaps, topK=topK, datas=datas3, file_name=file_name3)
