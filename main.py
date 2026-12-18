import os
import re
from json.encoder import encode_basestring_ascii as esc

INT = re.compile(r"-?[0-9]+").fullmatch


def fields(line):
    """RFC 4180 fields: a quoted field is unquoted, anything else is taken as written."""
    if '"' not in line:
        return line.split(",")
    out = []
    i = 0
    n = len(line)
    while True:
        if i < n and line[i] == '"':
            i += 1
            parts = []
            while True:
                j = line.find('"', i)
                if j < 0:
                    parts.append(line[i:])
                    i = n
                    break
                parts.append(line[i:j])
                if j + 1 < n and line[j + 1] == '"':
                    parts.append('"')
                    i = j + 2
                else:
                    i = j + 1
                    break
            out.append("".join(parts))
            if i < n and line[i] == ",":
                i += 1
                continue
            return out
        j = line.find(",", i)
        if j < 0:
            out.append(line[i:])
            return out
        out.append(line[i:j])
        i = j + 1


def main():
    src = os.environ["MAKEFUN_INPUT_DIR"]
    dst = os.environ["MAKEFUN_OUTPUT_DIR"]
    name = [f for f in os.listdir(src) if f.endswith(".in")][0]
    with open(os.path.join(src, name), "rb") as f:
        lines = f.read().decode("utf-8").replace("\r\n", "\n").split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    groups = {}
    for line in lines[1:]:
        fs = fields(line)
        if len(fs) != 3:
            continue
        key = fs[1]
        if not key:
            continue
        v = fs[2]
        if INT(v) is None:
            continue
        n = int(v)
        acc = groups.get(key)
        if acc is None:
            groups[key] = [1, n]
        else:
            acc[0] += 1
            acc[1] += n
    out = []
    for key in sorted(groups):
        count, total = groups[key]
        out.append('{"group":%s,"count":%d,"sum":%d}\n' % (esc(key), count, total))
    with open(os.path.join(dst, name[:-3] + ".out"), "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(out))


main()
