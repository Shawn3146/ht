# pyhtlist/__init__.py
#
#
# MIT License
#
# Copyright (c) 2026 Shawn
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

""" PyHtList for Python

PyHtList used MIT license.
To use the module, start by creating a database Connection object:

    >>> import pyhtlist
    >>> print(pyhtlist.connect())
    <pyhtlist.__connect__.Connection object at 0x0000027BA82320D0>
    >>> def code():
    ...     n = pyhtlist.connect('file.hil', 'utf-8')
    ...     f = n.cursor()
    ...     f.execute('create table if not exists yyy')
    ...     f.execute('insert into yyy values (&s, &s, &s)', ('kkk ','hh     h78',    777))
    ...     f.execute('insert into yyy values (777777, 66666)')
    ...     f.execute('update yyy set 2 (90, \'777\')')
    ...     f.execute('select 2 from yyy')
    ...     print(f.fetchall())
    ...     f.close()
    ...
    >>> if __name__ == '__main__':
    ...     code()
    ...
    [[90, '777']]
"""

from .__connect__ import Connection as connect


def _test():
    n = connect("file.hil", "utf-8")
    f = n.cursor()
    f.execute("create table if not exists yyy")
    f.execute("insert into yyy values (\"kkk \",\"hh     h78\",    777)")
    f.execute("insert into yyy values (777777, 66666)")
    f.execute("update yyy set 2 (90, \"777\")")
    f.execute("select 2 from yyy")
    print(f.fetchall())
    f.close()


if __name__ == "__main__":
    _test()


__all__ = ["connect"]
__version__ = "1.1.5"
