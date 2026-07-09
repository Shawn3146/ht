# pyhtlist/__make_word__.py


def data__(_data) -> str:
    dt = _data
    if type(dt) == str:
        dt = dt.replace("\\", "\\\\")
        dt = dt.replace("\n", "\\n")
        dt = dt.replace("\t", "\\t")
        dt = dt.replace("\f", "\\f")
        dt = dt.replace("\r", "\\r")
        dt = dt.replace("\b", "\\b")
        dt = dt.replace("\"", "\\\"")
        dt = "\"" + dt + "\""
    else:
        dt = str(dt)
    return dt


if __name__ == "__main__":
    print(data__("a\\n"))
