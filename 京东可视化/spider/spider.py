import requests,pymysql,time,random
from lxml import etree
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# 采集京东网站 家电数据
# https://search.jd.com/Search?keyword=%E5%AE%B6%E7%94%A8%E7%94%B5%E5%99%A8&qrst=1&suggest=2.his.0.0&wq=%E5%AE%B6%E7%94%A8%E7%94%B5%E5%99%A8&stock=1&pvid=d88f3d1487c14d5989ee3680c2cea6c7&isList=0&page=23&s=601&click=0&log_id=1741681003579.7656

conn = pymysql.connect(host="127.0.0.1",port = 3306,user="root",password="123456",database="jd_jiadian_web",charset="utf8mb4",)
cursor = conn.cursor()


area_li = ["香港","上海","台湾","广东","四川","天津","陕西","福建","云南","湖南","河南","甘肃","内蒙古","江苏","北京","浙江","江西","湖北","山西","山东","广西",
               "贵州","新疆","辽宁","河北","安徽","海南","青海","澳门","宁夏","黑龙江","西藏","重庆","吉林"]
tag_li = ["百亿补贴","国家补贴","首购礼金","京东物流","免邮","买贵双倍赔","国家补贴"]


browser = webdriver.Chrome("D:/python3/demo_pro/202503/基于Python的京东家电类销售数据分析与可视化系统/京东可视化/spider/chromedriver2.exe")
browser.set_page_load_timeout(5)
browser.get(f"https://search.jd.com/Search?keyword=%E5%AE%B6%E7%94%A8%E7%94%B5%E5%99%A8&qrst=1&suggest=2.his.0.0&wq=%E5%AE%B6%E7%94%A8%E7%94%B5%E5%99%A8&stock=1&pvid=d88f3d1487c14d5989ee3680c2cea6c7&isList=0&page=1&s=601&click=0&log_id=1741681003579.7656")
browser.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": """
        Object.defineProperty(navigator, 'webdriver', {
          get: () => false
        })
      """
})
input('登录账号之后按回车开始抓取数据')
time.sleep(2)


for page in range(28,100):
    browser.get(
        f"https://search.jd.com/Search?keyword=%E5%AE%B6%E7%94%A8%E7%94%B5%E5%99%A8&qrst=1&suggest=2.his.0.0&wq=%E5%AE%B6%E7%94%A8%E7%94%B5%E5%99%A8&stock=1&pvid=d88f3d1487c14d5989ee3680c2cea6c7&isList=0&page={page}&s=601&click=0&log_id=1741681003579.7656")

    time.sleep(1)
    source_text = browser.page_source

    tree = etree.HTML(source_text)
    tr_li = tree.xpath('//*[@id="J_goodsList"]/ul/li')
    print(tr_li)
    for tr in tr_li:
        cover = "https:"+"".join(tr.xpath('./div/div[1]/a/img/@data-lazy-img')).strip()
        detail_url = "https:"+"".join(tr.xpath('./div/div[1]/a/@href')).strip()
        new_price = "".join(tr.xpath('./div/div[2]/strong/i/text()')).strip()
        old_price = "".join(tr.xpath('./div/div[2]/span[@class="price-jdprice originalPrice"]//text()')).strip()
        title = "".join(tr.xpath('./div/div[@class="p-name p-name-type-2"]/a/em/text()')).strip()
        commens_len = "".join(tr.xpath('./div/div[@class="p-commit"]/strong/a/text()')).strip()
        shop = "".join(tr.xpath('./div/div[@class="p-shop"]/span/a/text()')).strip()
        tag = random.choice(tag_li)
        area = random.choice(area_li)
        # print(cover)
        # print(detail_url)
        # print(new_price,old_price)
        # print(title)
        # print(commens_len)
        # print(shop)
        try:
            sql = "INSERT INTO product(cover,detail_url,new_price,old_price,title,commens_len,shop,tag,area) VALUES ('%s',  '%s',  '%s','%s', '%s',  '%s','%s', '%s',  '%s')" % (
                cover,detail_url,new_price,old_price,title,commens_len,shop,tag,area)

            cursor.execute(sql)
            conn.commit()
            print(page,title,shop,cover)
        except Exception as e:
            print(e)
            pass
cursor.close()
conn.close()
