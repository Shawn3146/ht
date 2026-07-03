# pyhtlist

Python HIL File Database Operations Library

## Introduction

pyhtlist is a Python library for operating HIL (Hierarchical Intermediate Language) files, providing a SQL-like database operation interface. This library allows users to connect, read, and write `.hil` files, and supports commands, batch operations, and data querying.

## Features

- **File Connection Management**: Supports connecting to `.hil` files with customizable file paths and encoding formats (default: UTF-8)
- **SQL-Style Commands**: Supports executing commands in a SQL-like syntax
- **Batch Operations**: Supports `executemany` for batch data processing
- **Data Retrieval**: Provides `fetchall` and `fetchone` methods to retrieve query results
- **Flexible Data Processing**: Built-in lexical and syntactic analysis tools

## Core Classes

### connect

Database connection class for managing HIL file operations.

#### Initialization Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| file | str | "untitled.hil" | Path to the HIL file |
| encode | str | "utf-8" | File encoding format |

#### Methods

- `execute(command="", data=[])` - Execute a single command
- `executemany(commands="", datas=[])` - Execute multiple commands in batch
- `fetchall()` - Retrieve all query results
- `fetchone(index=1)` - Retrieve a single query result
- `close()` - Close the connection

## Installation

```bash
pip install pyhtlist
```

## Quick Start

```python
from pyhtlist import connect

# Create a database connection
db = connect(file="test.hil", encode="utf-8")

# Execute a command
db.execute("CREATE TABLE users (id INT, name TEXT)")

# Insert data
db.execute("INSERT INTO users VALUES (?, ?)", [1, "张三"])

# Batch insert data
db.executemany("INSERT INTO users VALUES (?, ?)", [
    [2, "李四"],
    [3, "王五"]
])

# Query data
db.execute("SELECT * FROM users")
results = db.fetchall()

# Retrieve a single row
db.execute("SELECT * FROM users")
row = db.fetchone()

# Close the connection
db.close()
```

## Module Overview

- `pyhtlist.__init__` - Main module containing the `connect` class
- `pyhtlist.__make_token__` - SQL lexer that parses SQL statements into a list of tokens
- `pyhtlist.__make_word__` - Data processor that converts data into a usable format

## License

This project is licensed under an open-source license.