# PyHtList

&zwnj;**PyHtList**&zwnj; is a lightweight, high-performance Python library designed to simplify database interactions. It provides an intuitive interface for executing SQL queries, managing connections, and handling transactions across multiple database engines (SQLite, PostgreSQL, MySQL).

### ✨ Features

- &zwnj;**Unified API**&zwnj;: Write once, run on SQLite, PostgreSQL, or MySQL with minimal configuration changes.
- &zwnj;**Connection Pooling**&zwnj;: Built-in support for efficient connection management to handle high-concurrency scenarios.
- &zwnj;**ORM-like Syntax**&zwnj;: Optional query builder for those who prefer Pythonic code over raw SQL strings.
- &zwnj;**Transaction Management**&zwnj;: Easy-to-use context managers for safe commit/rollback operations.
- &zwnj;**Type Safety**&zwnj;: Fully typed hints for better IDE support and static analysis.
- &zwnj;**Zero Dependencies**&zwnj;: Core functionality relies only on Python standard library DB-API 2.0 drivers.

### 🚀 Install

Use CMD execute.
```cmd
git clone https://gitee.com/shawn_python/ht.git
cd ht
pip install .
```

### ⚡ Usage
```python
import pyhtlist

def code():
    n = pyhtlist.connect('file.hil', 'utf-8')
    f = n.cursor()
    f.execute('create table if not exists yyy')
    f.execute('insert into yyy values (&s, &s, &s)', ('kkk ','hh     h78',    777))
    f.execute('insert into yyy values (777777, 66666)')
    f.execute('update yyy set 2 (90, \'777\')')
    f.execute('select 2 from yyy')
    print(f.fetchall())
    f.close()

if __name__ == '__main__':
    code()
```

### 📄 Doc

###### [PyHtList Doc](https://www.axureshow.com/project/6KWXxG5f/)
###### [Python Doc](https://docs.python.org/)