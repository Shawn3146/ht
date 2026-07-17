# pyhtlist/__cursor__.py


import json
import os
from .__make_token__ import sql_token
from .__make_word__ import data__
from .__csv__ import csv as csv__


class Cursor(object):
    def __init__(self, file, encode):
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
            elif (
                sql[0] == "drop"
                and sql[1] == "table"
            ):
                del self.value[sql[2]]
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
            return vl[index - 1]
        except:
            return None

    def csv(self, table="db", file="untitled.csv"):
        self.execute("select * from {}".format(table))
        csv__(self.fetchall(), file)

    def close(self):
        file = open(self.name, "w", encoding=self.encoding)
        json.dump(self.value, file, ensure_ascii=False, indent=2)
        file.close()
