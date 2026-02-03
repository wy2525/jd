from openpyxl import load_workbook
import xlrd
import pandas as pd
import csv,pymysql

conn = pymysql.connect(host="127.0.0.1",port = 3306,user="root",password="123456",database="jd_jiadian_web",charset="utf8mb4",)

cursor = conn.cursor()

path = r"7家评论数据.xlsx"
workbook = xlrd.open_workbook(path)
print(workbook.sheet_names())  # 获取当前所有的sheet
for file_name in workbook.sheet_names():
    table_stjgb = workbook.sheet_by_name(file_name)
    for i in range(1, table_stjgb.nrows):  # 遍历每一行
        row = table_stjgb.row_values(i)
        if row[0] == "" or "相机" in row[2] or "佳能" in row[2]:
            continue
        try:

            sql = "INSERT INTO comment(data) VALUES ('%s')" % (
                row[2])

            cursor.execute(sql)
            conn.commit()
        except Exception as e:
            print(e)
            pass

cursor.close()
conn.close()


