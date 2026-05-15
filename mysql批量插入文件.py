import random
import pymysql
from datetime import datetime, timedelta


# 连接 MySQL
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="",          # 你现在 root 没有密码，所以这里留空
    database="index_test",
    charset="utf8mb4"
)

cursor = conn.cursor()

categories = ["科技", "财经", "体育", "教育", "娱乐", "社会", "国际", "健康"]
authors = ["张三", "李四", "王五", "赵六", "钱七", "孙八", "周九"]

title_words = [
    "人工智能", "大数据", "数据库", "云计算", "新能源汽车",
    "金融市场", "体育赛事", "教育改革", "电影票房", "医疗健康",
    "国际关系", "高校就业", "算法优化", "芯片产业", "数字经济"
]

base_time = datetime(2024, 1, 1)

insert_sql = """
INSERT INTO news(title, category, author, publish_time, views, content)
VALUES (%s, %s, %s, %s, %s, %s)
"""

total_count = 100000      # 先生成 1 万条，后面可以改成 50000 或 100000
batch_size = 10000        # 每 1000 条提交一次，速度更快

data = []

for i in range(1, total_count + 1):
    word = random.choice(title_words)
    category = random.choice(categories)
    author = random.choice(authors)

    title = f"{word}相关热点新闻标题{i}"
    publish_time = base_time + timedelta(minutes=random.randint(0, 800000))
    views = random.randint(0, 1000000)
    content = (
        f"这是第{i}条模拟新闻内容，主要用于数据库索引实验。"
        f"新闻类别为{category}，关键词包括{word}，用于测试查询效率。"
    )

    data.append((title, category, author, publish_time, views, content))

    if len(data) >= batch_size:
        cursor.executemany(insert_sql, data)
        conn.commit()
        print(f"已插入 {i} 条数据")
        data.clear()

# 插入剩余不足 batch_size 的数据
if data:
    cursor.executemany(insert_sql, data)
    conn.commit()
    print(f"已插入 {total_count} 条数据")

cursor.close()
conn.close()

print("模拟新闻数据生成完成")