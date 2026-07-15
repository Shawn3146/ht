# PyHtList Documentation



A Lightweight, Zero-Dependency Embedded Database Library for Python



Copyright © 2026 Shawn


- **pagebreak**

## Table of Contents

1. Overview
   1.1 Key Features
   1.2 License
2. Installation
   2.1 Method 1: Install via pip from Source
   2.2 Method 2: Direct Usage without Installation
   2.3 Verifying the Installation
3. Quick Start
4. API Reference
   4.1 connect() — Database Connection
   4.2 Connection Class
   4.3 Cursor — The SQL Execution Engine
   4.4 Cursor.execute()
   4.5 Cursor.executemany()
   4.6 Cursor.fetchall()
   4.7 Cursor.fetchone()
   4.8 Cursor.close()
5. SQL Syntax Reference
   5.1 create table
   5.2 insert into ... values
   5.3 select ... from
   5.4 update ... set
   5.5 delete from
   5.6 drop table
6. Parameter Binding with &s
7. Complete Examples
   7.1 Task Manager
   7.2 Simple Inventory System
   7.3 Safe Pattern with Context Manager

{pagebreak}

## Overview

PyHtList is a minimal yet powerful SQL-like database library that stores data as JSON files. It provides a familiar Python DB-API 2.0 style interface — using `connect()` and `Cursor` objects — while supporting a subset of standard SQL syntax for creating tables, inserting, querying, updating, and deleting data.

### Key Features

1. **Zero external dependencies** — pure Python standard library only
2. **JSON-based storage** — human-readable, easy to backup and migrate
3. **Familiar DB-API 2.0 interface** (`connect()`, `cursor()`, `execute()`, `fetchall()`)
4. **Parameter binding via &s placeholders** (safe against injection)
5. **Single-file database** — each `.hil` file is a complete database
6. **Lightweight** — entire library is a few hundred lines of code
7. **MIT licensed** — free for personal and commercial use

### License

PyHtList is released under the **MIT License** — a permissive open-source license that allows you to use, modify, distribute, and sublicense the software with minimal restrictions.


```text
MIT License

Copyright (c) 2026 Shawn

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```


In plain language, the MIT License means you can:

1. Use PyHtList in personal or commercial projects
2. Modify the source code to suit your needs
3. Distribute copies of the software (original or modified)
4. Sublicense it under different terms
5. Include it in proprietary software without disclosing your source code

The only requirement is that you include the original copyright notice and permission notice in all copies or substantial portions of the software.

{pagebreak}

## Installation

PyHtList can be installed directly from the source repository. There are two recommended methods:

### Method 1: Install via pip from Source

Clone the repository and install it using pip:

```
git clone https://gitee.com/shawn_python/ht.git
cd ht
pip install .
```

### Method 2: Direct Usage without Installation

You can also simply copy the `pyhtlist` folder into your project directory and import it directly — no installation required, since the library has no external dependencies.

```
your-project/
├── pyhtlist/
│   ├── __init__.py
│   ├── __connect__.py
│   ├── __cursor__.py
│   ├── __make_token__.py
│   └── __make_word__.py
└── your_script.py
```

### Verifying the Installation

To verify that PyHtList is installed correctly, run Python and try importing it:

```python
import pyhtlist
print(pyhtlist.connect())
```

If you see a `Connection` object printed without errors, the installation is successful.

{pagebreak}

## Quick Start

Here is a minimal example to get you started with PyHtList in under a minute:

```python
import pyhtlist

db = pyhtlist.connect('mydb.hil', 'utf-8')
cur = db.cursor()

cur.execute('create table if not exists users')
cur.execute("insert into users values (&s, &s, &s)", ("Alice", "alice@example.com", 28))
cur.execute("insert into users values (&s, &s, &s)", ("Bob", "bob@example.com", 35))

cur.execute('select * from users')
print(cur.fetchall())

cur.close()
```

**Output:**

```
[['Alice', 'alice@example.com', 28], ['Bob', 'bob@example.com', 35]]
```


Unlike traditional SQL databases, PyHtList stores each row as a JSON array (list) within the database file. Tables are stored as named arrays in a JSON structure. This makes the database file completely human-readable when opened in any text editor.


{pagebreak}

## API Reference

### connect() — Database Connection

The `connect()` function is the entry point for PyHtList. It creates a new database connection and returns a `Connection` object. The function is actually an alias for the `Connection` class, imported at the package level for convenience.

```
pyhtlist.connect(file='untitled.hil', encoding='utf-8') → Connection
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `file` | str | Path to the database file. If the file does not exist, it will be created automatically when the cursor is closed. Defaults to `'untitled.hil'`. The `.hil` extension is a convention and not required. |
| `encoding` | str | Character encoding used when reading and writing the database file. Defaults to `'utf-8'`. Use any encoding supported by Python's `open()` function, such as `'utf-8'`, `'gbk'`, or `'latin-1'`. |

**Return Value:** A `Connection` object representing the database connection. This object is the factory for creating `Cursor` instances.

**Example:**

```python
import pyhtlist

db1 = pyhtlist.connect()
db2 = pyhtlist.connect('myapp/data.hil')
db3 = pyhtlist.connect('data.hil', 'utf-8')
```

### Connection Class

The `Connection` class is the core object returned by `pyhtlist.connect()`. It manages the database file path and encoding settings, and is responsible for creating cursor objects.

```
class Connection(file='untitled.hil', encoding='utf-8')
```

Internally, the `Connection` object is extremely lightweight — it stores only the file path and encoding, and does not hold any open file handles. The actual reading and writing of the database happens through the `Cursor` object.

**Public Attributes:**

| Attribute | Type | Description |
|:---|:---:|:---|
| `_nm` | str | Stores the database file path provided at construction time. |
| `_ed` | str | Stores the encoding setting provided at construction time. |


The Connection class has exactly one public method: `cursor()`. There is no `close()` method on the Connection — closing the cursor is sufficient to persist all changes to disk.


**Connection.cursor():**

Creates and returns a new `Cursor` object associated with this database connection. The cursor is the primary interface for executing SQL statements and retrieving results.

```
connection.cursor(factory=Cursor) → Cursor
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `factory` | class | An optional factory class used to create the cursor. Defaults to the `Cursor` class. This parameter is rarely needed in typical usage — it exists to allow advanced users to subclass or wrap the cursor with custom behavior. |

**Return Value:** A `Cursor` object that provides the full SQL execution interface for the database.

**Example:**

```python
import pyhtlist

db = pyhtlist.connect('example.hil')
cursor = db.cursor()
cursor.execute('create table if not exists items')
cursor.close()
```

**Important:** Always call `close()` on the cursor when you are done. PyHtList only persists data to the database file when `close()` is called. If you exit your program without closing the cursor, all unsaved changes will be lost.

### Cursor — The SQL Execution Engine

The `Cursor` object is the heart of PyHtList. It handles all SQL parsing, execution, result storage, and data persistence. When a cursor is created, it reads the entire database file into memory as a JSON structure. All operations are performed in-memory, and the results are written back to disk only when `close()` is called.

```
class Cursor(file: str, encode: str)
```

**Internal Data Structure:**

The cursor stores the database as a Python dictionary with two main keys:

| Key | Type |
|:---|:---:|
| `"htlist"` | list |
| `"db"` | list |

When a database file is first created, it looks like this:

```json
{
    "htlist": [],
    "db": []
}
```

After creating a table called `"table"` and inserting some rows:

```json
{
    "db": [],
    "htlist": [],
    "table": [
        [1, 2, 3],
        ["value 1", "value 2", "value 3"]
    ]
}
```

### Cursor.execute()

The primary method for executing SQL statements. It parses the SQL command, performs the requested operation on the in-memory data, and stores query results for retrieval via `fetchall()` or `fetchone()`.

```
cursor.execute(command='', data=[]) → None
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `command` | str | A SQL command string. All SQL keywords must be written in lowercase (e.g., `insert`, `select`, `create`). The command can include `&s` placeholders for parameter binding. |
| `data` | tuple or list | Values to bind to `&s` placeholders in the command string. Each `&s` is replaced in order by the corresponding value. Supports strings, numbers, and other JSON-serializable types. |

**Supported SQL Commands:**

| Command | Description | Example |
|:---|:---|:---|
| `create table if not exists` | Create a table if it does not already exist | `create table if not exists users` |
| `create table` | Create a table (raises error if exists) | `create table users` |
| `insert into ... values` | Insert a row into a table | `insert into users values (&s, &s)` |
| `select * from` | Select all rows from a table | `select * from users` |
| `select N from` | Select the Nth row (1-based index) | `select 2 from users` |
| `update ... set` | Replace a specific row by index | `update users set 1 (&s, &s)` |
| `delete from` | Delete all rows from a table | `delete from users` |
| `delete from ... index` | Delete a specific row by index | `delete from users index 2` |
| `drop table if exists` | Drop a table if it exists | `drop table if exists users` |

**Return Value:** This method returns `None`. Query results are stored internally and must be retrieved using `fetchall()` or `fetchone()`.

**Error Handling:** If the SQL syntax is invalid or an operation fails (e.g., creating a table that already exists without `if not exists`), a `SyntaxError` is raised.

**Examples:**

```python
import pyhtlist

db = pyhtlist.connect('test.hil')
cur = db.cursor()

cur.execute('create table if not exists products')
cur.execute("insert into products values (&s, &s, &s)", ("Widget", 9.99, 100))
cur.execute('insert into products values ("Gadget", 24.99, 50)')

cur.execute('select * from products')
print(cur.fetchall())

cur.close()
```

### Cursor.executemany()

Executes the same SQL command multiple times with different parameter sets. This is ideal for batch inserts or bulk operations.

```
cursor.executemany(commands='', datas=[]) → None
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `commands` | str | A SQL command string with `&s` placeholders, same format as `execute()`. This command is reused for every parameter set. |
| `datas` | list of tuples | A list of parameter tuples. Each tuple in the list is passed to `execute()` as the `data` argument. The command is executed once per tuple. |

**Example:**

```python
import pyhtlist

db = pyhtlist.connect('batch.hil')
cur = db.cursor()

cur.execute('create table if not exists employees')
cur.executemany(
    "insert into employees values (&s, &s, &s)",
    [
        ("Alice", "Engineering", 75000),
        ("Bob", "Marketing", 65000),
        ("Charlie", "Sales", 70000),
        ("Diana", "Engineering", 80000),
    ]
)

cur.execute('select * from employees')
print(cur.fetchall())
cur.close()
```


For inserting large numbers of rows, `executemany()` is more efficient than calling `execute()` in a loop because it reduces Python function call overhead. However, since PyHtList operates entirely in memory, the performance difference is most noticeable when inserting thousands of rows.


### Cursor.fetchall()

Retrieves all remaining rows from the last executed `select` query. After calling this method, the internal result buffer is cleared, so subsequent calls will return `None` unless a new `select` query is executed.

```
cursor.fetchall() → list or None
```

**Return Value:**

| Scenario | Return Value | Example |
|:---|:---|:---|
| After `select * from tablename` | list of lists | Returns all rows. Each row is a list of values. Example: `[['Alice', 28], ['Bob', 35]]` |
| After `select N from tablename` | list of lists | Returns a single-element list containing the Nth row. Example: `[['Bob', 35]]` |
| After non-query commands | None | If the last executed command was not a `select` (e.g., `insert`, `update`, `delete`), the internal buffer is not set, so `fetchall()` returns `None`. |

**Example:**

```python
import pyhtlist

db = pyhtlist.connect('example.hil')
cur = db.cursor()

cur.execute('create table if not exists scores')
cur.execute("insert into scores values (&s, &s)", ("Alice", 95))
cur.execute("insert into scores values (&s, &s)", ("Bob", 87))

cur.execute('select * from scores')
all_rows = cur.fetchall()
print(all_rows)
print(cur.fetchall())  # Returns None — buffer already cleared

cur.close()
```

**Important:** `fetchall()` clears the internal result buffer after returning. If you need to access the results multiple times, store them in a variable as shown in the example above.

### Cursor.fetchone()

Retrieves a single row at a specific index from the last executed `select` query. This is useful when you want to access a specific row without retrieving the entire result set.

```
cursor.fetchone(index=1) → list or None
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `index` | int | The 1-based index of the row to retrieve. Defaults to 1 (the first row). This refers to the position within the result set, not the database table. |

**Return Value:**

| Outcome | Return Value |
|:---|:---:|
| On success | list — Returns the row at the specified index as a list of values. |
| On failure | None — Returns `None` if the index is out of range or if no `select` query has been executed. |

**Example:**

```python
import pyhtlist

db = pyhtlist.connect('example.hil')
cur = db.cursor()

cur.execute('create table if not exists users')
cur.executemany(
    "insert into users values (&s, &s)",
    [("Alice", 28), ("Bob", 35), ("Charlie", 42)]
)

cur.execute('select * from users')
first = cur.fetchone()
second = cur.fetchone(2)
print(first)
print(second)

out = cur.fetchone(999)
print(out)

cur.close()
```


Like `fetchall()`, `fetchone()` clears the internal result buffer after returning. You cannot call `fetchone()` repeatedly to iterate through rows — use `fetchall()` and index into the returned list instead.


### Cursor.close()

Closes the cursor and persists all in-memory changes to the database file. This is a critical method — without calling it, all data changes will be lost.

```
cursor.close() → None
```

**What happens during close():**

1. Opens the database file in write mode using the configured encoding
2. Serializes the entire in-memory database (the internal JSON dictionary) to the file
3. Uses `json.dump()` with `ensure_ascii=False` (preserves non-ASCII characters) and `indent=2` (human-readable formatting)
4. Closes the file handle

After `close()`, the cursor should no longer be used for executing commands.

**Example:**

```python
import pyhtlist

db = pyhtlist.connect('data.hil')
cur = db.cursor()

cur.execute('create table if not exists notes')
cur.execute("insert into notes values (&s,)", ("Hello, World!",))

cur.close()
```

**Critical:** If your program exits unexpectedly (e.g., due to an unhandled exception) before `close()` is called, all changes made since the cursor was created will be lost. Consider using `try/finally` blocks or context managers to ensure `close()` is always called.

**Safe pattern using try/finally:**

```python
import pyhtlist

db = pyhtlist.connect('safe.hil')
cur = db.cursor()
try:
    cur.execute('create table if not exists safe_data')
    cur.execute("insert into safe_data values (&s,)", ("This is safe",))
finally:
    cur.close()
```

{pagebreak}

## SQL Syntax Reference

PyHtList implements a lightweight subset of standard SQL. **All SQL keywords must be written in lowercase.** The following sections describe each supported statement in detail.


All SQL keywords (`create`, `insert`, `select`, `update`, `delete`, `drop`, `from`, `into`, `values`, `set`, `where`, `if`, `not`, `exists`, `index`) must be written in lowercase. The SQL parser is case-sensitive and will reject uppercase keywords.


### create table

Creates a new table in the database. A table in PyHtList is simply a named list of rows (a JSON array).

**Syntax 1 — Basic creation:**

```
create table tablename
```

Creates a table with the given name. If the table already exists, a `SyntaxError` is raised.

**Syntax 2 — Conditional creation:**

```
create table if not exists tablename
```

Creates a table only if it does not already exist. No error is raised if the table already exists — the command simply does nothing.

| Parameter | Type | Description |
|:---|:---:|:---|
| `tablename` | str | The name of the table to create. Must be a single word (no spaces). Table names are case-sensitive. |

**Examples:**

```python
cur.execute('create table users')
cur.execute('create table if not exists products')
```

### insert into ... values

Inserts a new row (record) into a table. The row is appended to the end of the table's list of rows.

**Syntax:**

```
insert into tablename values (value1, value2, ...)
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `tablename` | str | The name of the target table. The table must already exist. |
| `value1, value2, ...` | any | Comma-separated values representing the row to insert. Strings must be enclosed in double quotes (`"..."`). Numbers (integers and floats) are written as-is. Lists can also be used. |

**Examples:**

```python
cur.execute('insert into users values ("Alice", 28, "alice@example.com")')
cur.execute('insert into users values (&s, &s, &s)', ("Bob", 35, "bob@example.com"))
```


When using literal string values in SQL (without `&s` binding), strings must be enclosed in **double quotes** (`"..."`). Single quotes are not recognized by the parser for literal values.


### select ... from

Retrieves data from a table. PyHtList supports two forms of `select` — selecting all rows, or selecting a specific row by its 1-based index.

**Syntax 1 — Select all rows:**

```
select * from tablename
```

Returns every row in the table as a list of lists. This is the most commonly used form.

**Syntax 2 — Select a specific row:**

```
select N from tablename
```

Returns only the Nth row (1-based index) as a single-element list. For example, `select 1 from users` returns the first row.

**Examples:**

```python
cur.execute('select * from users')
print(cur.fetchall())

cur.execute('select 2 from users')
print(cur.fetchall())
```


The row index in `select N` uses **1-based indexing**, meaning `select 1` returns the first row. This is consistent with `fetchone()` and the `update` / `delete index` commands.


### update ... set

Replaces an entire row at a specific index with new values. Note that PyHtList does not support column-level updates — you must replace the entire row.

**Syntax:**

```
update tablename set N (value1, value2, ...)
```

| Parameter | Type | Description |
|:---|:---:|:---|
| `tablename` | str | The name of the target table. |
| `N` | int | The 1-based index of the row to replace. |
| `value1, value2, ...` | any | The new values for the row, specified as a comma-separated list in parentheses. |

**Example:**

```python
cur.execute('update users set 2 ("Charlie", 40, "charlie@example.com")')
cur.execute("update users set 1 (&s, &s, &s)", ("Alice Smith", 29, "alice@newdomain.com"))
```

### delete from

Removes data from a table. PyHtList supports two forms — deleting all rows, or deleting a specific row by index.

**Syntax 1 — Delete all rows:**

```
delete from tablename
```

Empties the table by resetting it to an empty list. The table itself is not removed — only its data is cleared.

**Syntax 2 — Delete a specific row:**

```
delete from tablename index N
```

Removes only the Nth row (1-based index) from the table. The remaining rows shift up to fill the gap.

**Examples:**

```python
cur.execute('delete from users')
cur.execute('delete from users index 3')
```

### drop table

Completely removes a table (and all its data) from the database.

**Syntax:**

```
drop table if exists tablename
```

Drops the table if it exists. If the table does not exist, the command silently does nothing.

**Example:**

```python
cur.execute('drop table if exists temporary_data')
```


PyHtList does not currently support a plain `drop table tablename` (without `if exists`). The `if exists` clause is required for the `drop table` statement.


{pagebreak}

## Parameter Binding with &s

PyHtList uses `&s` as a placeholder for parameter binding — similar to `%s` in psycopg2 or `?` in sqlite3. This is the recommended way to pass data to SQL commands, as it handles type conversion and quoting automatically.

**How it works:**

When you call `execute()` with a `data` parameter, each `&s` placeholder in the command string is replaced in order by the corresponding value from the data tuple. The replacement is performed by the internal `data__()` function which handles proper quoting:

1. Strings are automatically wrapped in double quotes (`"..."`) with proper escaping of special characters (backslash, newline, tab, double quote, etc.)
2. Numbers (integers and floats) are converted to their string representation without quotes
3. Other types are converted via `str()`

**Examples:**

```python
cur.execute("insert into users values (&s, &s)", ("Hello, World!", 42))
cur.execute("insert into notes values (&s)", ('Line 1\nLine 2\tTabbed',))
cur.execute("insert into inventory values (&s, &s, &s)", ("Widget", 99, 19.99))
```


Using `&s` parameter binding helps prevent accidental SQL syntax errors when dealing with strings that contain special characters. While PyHtList's SQL subset is simple enough that SQL injection is not a traditional concern, parameter binding is still the cleanest and most reliable way to pass data.


{pagebreak}

## Complete Examples

### Task Manager

A simple task management application using PyHtList.

```python
import pyhtlist

def create_task_manager():
    db = pyhtlist.connect('tasks.hil')
    cur = db.cursor()

    cur.execute('create table if not exists tasks')

    cur.executemany(
        "insert into tasks values (&s, &s, &s)",
        [
            ("Buy groceries", "pending", "high"),
            ("Write report", "in-progress", "medium"),
            ("Clean desk", "pending", "low"),
            ("Pay bills", "done", "high"),
        ]
    )

    cur.execute('select * from tasks')
    print("All tasks:")
    for i, task in enumerate(cur.fetchall(), 1):
        print(f"{i}. {task[0]} [{task[1]}] (priority: {task[2]})")

    cur.execute("update tasks set 1 (&s, &s, &s)", ("Buy groceries", "done", "high"))
    cur.close()
    db.close()

create_task_manager()
```

### Simple Inventory System

```python
import pyhtlist

class Inventory:
    def __init__(self, db_file='inventory.hil'):
        self.db = pyhtlist.connect(db_file)
        self.cur = self.db.cursor()
        self.cur.execute('create table if not exists items')

    def add_item(self, name, qty, price):
        self.cur.execute("insert into items values (&s, &s, &s)", (name, qty, price))

    def list_all(self):
        self.cur.execute('select * from items')
        return self.cur.fetchall()

    def remove_item(self, index):
        self.cur.execute(f'delete from items index {index}')

    def update_item(self, index, name, qty, price):
        self.cur.execute(f"update items set {index} (&s, &s, &s)", (name, qty, price))

    def close(self):
        self.cur.close()

inv = Inventory()
inv.add_item("Laptop", 10, 999.99)
inv.add_item("Mouse", 50, 19.99)
inv.add_item("Keyboard", 30, 49.99)
print(inv.list_all())
inv.close()
```

### Safe Pattern with Context Manager

Since PyHtList does not natively support Python's `with` statement (context manager protocol), you can create your own:

```python
import pyhtlist

class Database:
    """Context manager for safe PyHtList usage."""

    def __init__(self, file='data.hil', encoding='utf-8'):
        self.file = file
        self.encoding = encoding

    def __enter__(self):
        self.conn = pyhtlist.connect(self.file, self.encoding)
        self.cur = self.conn.cursor()
        return self.cur

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.cur.close()

with Database('safe_data.hil') as cur:
    cur.execute('create table if not exists my_data')
    cur.execute("insert into my_data values (&s)", ("Hello!",))
```


PyHtList Documentation — Built with care for developers. Copyright © 2026 Shawn