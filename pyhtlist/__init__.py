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

"""
PyHtList used MIT license.
To use the module, start by creating a database Connection object:

    from pyhtlist import connect

    def code():
        n = connect('sql.hil', 'utf-8')
        n.execute('create table if not exists yyy')
        n.execute('insert into yyy values (\"kkk \",\"hh     h78\",    777)')
        n.execute('insert into yyy values (777777, 66666)')
        n.execute('update yyy set 2 (90, \"777\")')
        n.execute('select 2 from yyy')
        print(n.fetchall())
        n.close()

    if __name__ == '__main__':
        code()
"""


import json
import os
from .__make_token__ import sql_token
from .__make_word__ import data__


class connect(object):
    def __init__(self, file="untitled.hil", encode="utf-8"):
        self.name = file
        self.encoding = encode
        self.v = None
        try:
            file = open(self.name, "r", encoding=self.encoding)
            self.value = json.load(file)
            file.close()
        except:
            self.value = {"htlist": [], "db": []}

    def executemany(self, commands="", datas=[]):
        for datal in datas:
            self.execute(commands, datal)

    def execute(self, command="", data=[]):
        keep = 1
        com = command
        for s in data:
            com = com.replace("&s", data__(s), 1)
        sql = []
        for i in sql_token(com):
            if i == "--":
                keep = 0
            if keep:
                sql += [i]
        if len(sql) == 5:
            if (
                sql[0] == "insert"
                and sql[1] == "into"
                and sql[3] == "values"
            ):
                self.value[sql[2]] += [list(eval(sql[4]))]
            elif (
                sql[0] == "update"
                and sql[2] == "set"
            ):
                self.value[sql[1]][int(sql[3]) - 1] = list(eval(sql[4]))
            elif (
                sql[0] == "delete"
                and sql[1] == "from"
                and sql[3] == "index"
            ):
                del self.value[sql[2]][int(sql[4]) - 1]
            elif (
                sql[0] == "drop"
                and sql[1] == "table"
                and sql[2] == "if"
                and sql[3] == "exists"
            ):
                if sql[4] in self.value:
                    del self.value[sql[4]]
            else:
                raise SyntaxError("SQL syntax error")
        elif len(sql) == 6:
            if (
                sql[0] == "create"
                and sql[1] == "table"
                and sql[2] == "if"
                and sql[3] == "not"
                and sql[4] == "exists"
            ):
                if not (sql[5] in self.value):
                    self.value[sql[5]] = []
            else:
                raise SyntaxError("SQL syntax error")
        elif len(sql) == 4:
            if (
                sql[0] == "select"
                and sql[2] == "from"
            ):
                if (sql[1] == "*"):
                    self.v = self.value[sql[3]]
                else:
                    self.v = [self.value[sql[3]][int(sql[1]) - 1]]
            else:
                raise SyntaxError("SQL syntax error")
        elif len(sql) == 3:
            if (
                sql[0] == "delete"
                and sql[1] == "from"
            ):
                self.value[sql[2]] = []
            elif (
                    sql[0] == "create"
                    and sql[1] == "table"
            ):
                if sql[2] in self.value:
                    raise SyntaxError("Table already exists")
                else:
                    self.value[sql[2]] = []
            else:
                raise SyntaxError("SQL syntax error")
        else:
            raise SyntaxError("SQL syntax error")

    def fetchall(self):
        vl = self.v
        self.v = None
        return vl

    def fetchone(self, index=1):
        vl = self.v
        self.v = None
        try:
            return [vl[index - 1]]
        except:
            return None

    def close(self):
        file = open(self.name, "w", encoding=self.encoding)
        json.dump(self.value, file, ensure_ascii=False, indent=2)
        file.close()


def _test():
    n = connect("file.hil", "utf-8")
    n.execute("create table if not exists yyy")
    n.execute("insert into yyy values (\"kkk \",\"hh     h78\",    777)")
    n.execute("insert into yyy values (777777, 66666)")
    n.execute("update yyy set 2 (90, \"777\")")
    n.execute("select 2 from yyy")
    print(n.fetchall())
    n.close()


if __name__ == "__main__":
    _test()
