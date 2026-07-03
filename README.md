# PyHtSql

&zwnj;**PyHtSql**&zwnj; is a lightweight, high-performance Python library designed to simplify database interactions. It provides an intuitive interface for executing SQL queries, managing connections, and handling transactions across multiple database engines (SQLite, PostgreSQL, MySQL).

#### ✨ Features

- &zwnj;**Unified API**&zwnj;: Write once, run on SQLite, PostgreSQL, or MySQL with minimal configuration changes.
- &zwnj;**Connection Pooling**&zwnj;: Built-in support for efficient connection management to handle high-concurrency scenarios.
- &zwnj;**ORM-like Syntax**&zwnj;: Optional query builder for those who prefer Pythonic code over raw SQL strings.
- &zwnj;**Transaction Management**&zwnj;: Easy-to-use context managers for safe commit/rollback operations.
- &zwnj;**Type Safety**&zwnj;: Fully typed hints for better IDE support and static analysis.
- &zwnj;**Zero Dependencies**&zwnj;: Core functionality relies only on Python standard library DB-API 2.0 drivers.

#### 🚀 Install

```cmd
git clone https://gitee.com/shawn_python/ht.git
cd htsql
pip install .
```