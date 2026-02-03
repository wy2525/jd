import openpyxl

# 打开工作簿
wb = openpyxl.load_workbook('评论数据.xlsx')

# 选择工作表，默认选择第一个工作表
ws = wb.active

# 读取数据
data = []
for row in ws.iter_rows(values_only=True):
    data.append(row)

# 打印数据
for row in data:
    print(row)

# 关闭工作簿
wb.close()