# PyHtList

**PyHtList** is a lightweight, high-performance Python library designed to simplify database interactions. It provides an intuitive interface for executing SQL queries, managing connections, and handling transactions with a custom `.hil` file-based storage format.

### ✨ Features

- **Custom File Format**: Uses `.hil` files for data storage, a simple and efficient format for persistent data.
- **Easy Connection Management**: Simple `connect()` function to create database connections.
- **Cursor-based Operations**: Standard cursor interface for executing queries and fetching results.
- **Query Builder**: Optional query builder syntax using tokens like `&s` for parameter substitution.
- **Type Safety**: Fully typed hints for better IDE support and static analysis.
- **Zero Dependencies**: Core functionality relies only on Python standard library.

### 🚀 Install

```cmd
git clone https://gitee.com/shawn_python/ht.git
cd ht
pip install .
```

### ⚡ Usage

```python
import pyhtlist

def code():
    # Connect to a .hil file database
    n = pyhtlist.connect('file.hil', 'utf-8')
    f = n.cursor()
    
    # Create a table
    f.execute('create table if not exists yyy')
    
    # Insert data using &s placeholders
    f.execute('insert into yyy values (&s, &s, &s)', ('kkk', 'hh     h78', 777))
    f.execute('insert into yyy values (777777, 66666)')
    
    # Update data
    f.execute('update yyy set 2 (90, \'777\')')
    
    # Query data
    f.execute('select 2 from yyy')
    print(f.fetchall())
    
    # Close cursor
    f.close()

if __name__ == '__main__':
    code()
```

### 📖 API Reference

#### Connection

```python
pyhtlist.connect(file="untitled.hil", encoding="utf-8")
```

Creates a connection to a `.hil` database file.

**Parameters:**
- `file` (str): Path to the `.hil` database file. Default is `untitled.hil`.
- `encoding` (str): Character encoding for the file. Default is `utf-8`.

**Returns:** `Connection` object

#### Cursor

The cursor object is used to execute database commands and fetch results.

**Methods:**

- `execute(command, data=[])`: Execute a SQL command with optional parameters.
- `executemany(commands, datas=[])`: Execute a command multiple times with different data sets.
- `fetchall()`: Fetch all results from the last query.
- `fetchone(index=1)`: Fetch a single result by index.
- `close()`: Close the cursor.

### 📄 Doc

[PyHtList Doc](https://www.axureshow.com/project/6KWXxG5f/)

[Python Doc](https://docs.python.org/)

### License

See [LICENSE](./pyhtlist/LICENSE) for details.