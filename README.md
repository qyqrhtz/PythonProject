# PythonProject

日常 Python 小工具脚本集合，主要用于文件整理、批量复制和数据库测试数据生成。

## 项目内容

- `organizer.py`：按文件类型整理下载目录中的文件
- `word文件批量复制.py`：批量复制 Word 文件并按序号重命名
- `mysql批量插入文件.py`：向 MySQL 表批量写入模拟新闻数据
- `main.py`：PyCharm 默认示例脚本

## 运行方式

```bash
python organizer.py
python word文件批量复制.py
python mysql批量插入文件.py
```

## 注意事项

- 部分脚本中使用了本机绝对路径，运行前需要按自己的环境修改
- `mysql批量插入文件.py` 依赖 `pymysql`
- 数据库脚本会批量写入数据，执行前请确认目标库表和连接信息
