# pyhtlist/__connect__.py


from .__cursor__ import Cursor


class Connection(object):
    def __init__(self, file="untitled.hil", encoding="utf-8"):
        self._nm = file
        self._ed = encoding

    def cursor(self, factory=Cursor):
        return factory(self._nm, self._ed)
