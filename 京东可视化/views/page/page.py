from flask import Flask,session,render_template,redirect,Blueprint,request
from utils import getHomeData,getTableData,getEchartsData
pb = Blueprint('page',__name__,url_prefix='/page',template_folder='templates')


@pb.route('/tableData')
def tableData():
    username = session.get('username')
    tableData = getTableData.getTableDataArticle()
    return render_template('tableData.html',
                           username=username,
                           tableData=tableData
                           )


@pb.route('/mytable')
def mytable():
    username = session.get('username')

    conn = connect(host='localhost', user='root', password='123456', database='jd_jiadian_web', port=3306)
    cursor = conn.cursor()
    sql = f'select * from biaoqian where userId = "{username}"'
    cursor.execute(sql)
    data_list = tuple(json.loads(cursor.fetchall()[0][2]))
    print(data_list,type(data_list))

    sql2 = f'select * from product where detail_url in {data_list}'
    cursor.execute(sql2)
    rows = cursor.fetchall()
    print(rows, type(rows))

    tableData = getTableData.getTableDataArticle()
    return render_template('mytable.html',
                           username=username,
                           tableData=rows
                           )

@pb.route('/priceChar')
def priceChar():
    username = session.get('username')
    xData,yData = getEchartsData.getArticleCharOneData()
    x1Data,y1Data = getEchartsData.getArticleCharTwoData()
    return render_template('priceChar.html',
                           username=username,
                           xData=xData,
                           yData=yData,
                           x1Data=x1Data,
                           y1Data=y1Data,
                           )

@pb.route('/ipChar')
def ipChar():
    username = session.get('username')
    geoDataOne = getEchartsData.getGeoCharDataOne()
    return render_template('ipChar.html',
                           username=username,
                           geoDataOne=geoDataOne,
                           )


@pb.route('/commentChar')
def commentChar():
    username = session.get('username')
    return render_template('commentChar.html',
                           username=username,
                           )

@pb.route('/tagChar')
def tagChar():
    username = session.get('username')
    xData,yData,bieData = getEchartsData.getYuQingCharDataOne()
    return render_template('tagChar.html',
                           username=username,
                           xData=xData,
                           yData=yData,
                           bieData=bieData,
                           )

@pb.route('/titleCloud')
def titleCloud():
    username = session.get('username')
    return render_template('titleCloud.html',
                           username=username
                           )

import json
from utils.query import querys
from pymysql import *
@pb.route('/addbiaoqian')
def addbiaoqian():
    book_id = request.args.get('id')
    username = session.get('username')
    print(username)

    conn = connect(host='localhost', user='root', password='123456', database='jd_jiadian_web', port=3306)
    cursor = conn.cursor()
    sql = f'select * from biaoqian where userId = "{username}"'
    cursor.execute(sql)
    data_list = cursor.fetchall()
    print(data_list)
    # conn.commit()

    book_list = json.loads(data_list[0][2])
    book_list.append(book_id)
    print(book_list)
    book_list2 = json.dumps(book_list)
    sql2 = f"UPDATE biaoqian SET jiadian_list = '{book_list2}' WHERE userId = '{username}'"
    cursor.execute(sql2)
    conn.commit()
    cursor.close()
    conn.close()
    tableData = getTableData.getTableDataArticle()
    return render_template('tableData.html',
                           username=username,
                           tableData=tableData[:200]
                           )

from utils.errorResponse import *
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


@pb.route('/yuce',methods=['GET','POST'])
def yuce():
    username = session.get('username')
    tableData = getTableData.getTableDataArticle()
    if request.method == 'POST':
        request.form = dict(request.form)


        # 假设我们有一个数据集
        data = {
            'old_price': [],
            'shop': [],
            'tag': [],
            'area': [],
            'new_price': [],
        }

        for nn in tableData:
            # if customer.loan == "unknown":
            #     continue
            try:
                aa = float(nn[3].lstrip("￥"))
            except:
                aa = 0
            data["old_price"].append(aa)
            data["shop"].append(nn[6])
            data["tag"].append(nn[7])
            data["area"].append(nn[8])
            data["new_price"].append(nn[2])
        print(data)
        # 将数据转换为 DataFrame
        df = pd.DataFrame(data)

        # 将分类变量转换为数值变量
        label_encoders = {}
        for column in ['shop', 'tag', 'area']:
            le = LabelEncoder()
            df[column] = le.fit_transform(df[column])
            label_encoders[column] = le

        # 特征和标签
        X = df.drop('new_price', axis=1)
        y = df['new_price']

        # 数据标准化
        scaler = StandardScaler()
        X = scaler.fit_transform(X)

        # 划分训练集和测试集
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # 训练逻辑回归模型
        model = LogisticRegression()
        model.fit(X_train, y_train)

        # 预测
        y_pred = model.predict(X_test)

        # 评估模型
        accuracy = accuracy_score(y_test, y_pred)
        print(f'模型准确率: {accuracy:.2f}')

        old_price = float(request.form['old_price'])
        shop = request.form['shop']
        tag = request.form['tag']
        area = request.form['area']

        input_data = pd.DataFrame({
            'old_price': [old_price],
            'shop': [shop],
            'tag': [tag],
            'area': [area],
        })

        # 使用相同的 LabelEncoder 转换分类变量
        for column in ['shop', 'tag', 'area']:
            input_data[column] = label_encoders[column].transform(input_data[column])

        # 标准化
        input_data = scaler.transform(input_data)

        # 预测
        prediction = model.predict(input_data)
        print(prediction)
        return render_template('yuce.html',username=username,prediction=prediction[0])
    else:
        return render_template('yuce.html',username=username)