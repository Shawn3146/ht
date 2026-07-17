# pyhtlist/token.py


def sql_token(sql) -> list:
    tokens = []
    buf = []
    quote = None
    bracket_depth = 0
    escape = False
    for c in sql:
        if quote is not None:
            buf.append(c)
            if escape:
                escape = False
            elif c == "\\":
                escape = True
            elif c == quote:
                quote = None
            continue
        if c == "(":
            bracket_depth += 1
            buf.append(c)
        elif c == ")":
            bracket_depth -= 1
            buf.append(c)
        elif c in ("\"", "\'"):
            quote = c
            buf.append(c)
        elif c.isspace():
            if bracket_depth == 0:
                if buf:
                    tokens.append("".join(buf))
                    buf.clear()
            else:
                buf.append(c)
        else:
            buf.append(c)
    if buf:
        tokens.append("".join(buf))
    return tokens


if __name__ == "__main__":
    print(sql_token("insert into user (id, name) value (\"888\", \"999\")"))
