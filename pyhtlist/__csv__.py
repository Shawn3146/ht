# pyhtlist/__csv__.py


import copy


def csv(ls, f):
    l = copy.deepcopy(ls)
    for e in range(0, len(l)):
        for t in range(0, len(l[e])):
            l[e][t] = str(l[e][t])
            if ',' in l[e][t] or '"' in l[e][t]:
                l[e][t] = '"' + l[e][t].replace('"', '""') + '"'
    d = []
    for i in l:
        d.append(','.join(i))
    c = '\n'.join(d)
    with open(f, 'w', encoding='utf-8') as file:
        file.write(c)


if __name__ == "__main__":
    ls = [
        ['name', 'age'],
        ['Kiki', 12],
        ['Alice, "Bob"', 8]
    ]
    csv(ls, 'file.csv')
    print(ls)