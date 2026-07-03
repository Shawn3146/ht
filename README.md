# pyhtlist

Python HIL 文件数据库操作库

## 简介

pyhtlist 是一个用于操作 HIL（Hierarchical Intermediate Language）文件的 Python 库，提供类似 SQL 的数据库操作接口。该库允许用户连接、读取和写入 `.hil` 格式的文件，并支持执行命令、批量操作以及数据查询等功能。

## 功能特性

- **文件连接管理**：支持连接 `.hil` 文件，可自定义文件路径和编码格式（默认 UTF-8）
- **SQL 风格命令**：支持类似 SQL 的命令执行方式
- **批量操作**：支持 `executemany` 进行批量数据处理
- **数据获取**：提供 `fetchall` 和 `fetchone` 方法获取查询结果
- **灵活的数据处理**：内置词法和语法分析工具

## 核心类

### connect

数据库连接类，用于管理 HIL 文件的操作。

#### 初始化参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| file | str | "untitled.hil" | HIL 文件路径 |
| encode | str | "utf-8" | 文件编码格式 |

#### 方法

- `execute(command="", data=[])` - 执行单条命令
- `executemany(commands="", datas=[])` - 批量执行命令
- `fetchall()` - 获取所有查询结果
- `fetchone(index=1)` - 获取单条查询结果
- `close()` - 关闭连接

## 安装

```bash
pip install pyhtlist
```

## 快速开始

```python
from pyhtlist import connect

# 创建数据库连接
db = connect(file="test.hil", encode="utf-8")

# 执行命令
db.execute("CREATE TABLE users (id INT, name TEXT)")

# 插入数据
db.execute("INSERT INTO users VALUES (?, ?)", [1, "张三"])

# 批量插入数据
db.executemany("INSERT INTO users VALUES (?, ?)", [
    [2, "李四"],
    [3, "王五"]
])

# 查询数据
db.execute("SELECT * FROM users")
results = db.fetchall()

# 获取单条数据
db.execute("SELECT * FROM users")
row = db.fetchone()

# 关闭连接
db.close()
```

## 模块说明

- `pyhtlist.__init__` - 主模块，包含 `connect` 类
- `pyhtlist.__make_token__` - SQL 词法分析器，将 SQL 语句解析为标记列表
- `pyhtlist.__make_word__` - 数据处理工具，将数据转换为可处理格式

## 许可证

本项目遵循开源许可证。