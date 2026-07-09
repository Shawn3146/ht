# pyhtlist/__connect__.py


from .__cursor__ import _ht_cursor


class Connection:
    def __init__(self, file="untitled.hil", encoding="utf-8"):
        self._nm = file
        self._ed = encoding

    def cursor(self):
        return _ht_cursor(self._nm, self._ed)
