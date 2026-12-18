import sys

def main(lines: list) -> int:
    squares = 0
    l, w = len(lines), len(lines[0])
    q = []

    for y,ln in enumerate(lines):
        for x,c in enumerate(ln):
            if c == '#':
                q.append([x,y])
    
    for x, y in q:
        for i in range(x+1, l):
            d = i - x
            dx, dy = (x + d), (y + d)
            if ((w > dx) and (l > dy)
                and lines[y][i] == lines[dy][x] == lines[dy][dx] == '#'):
                squares += 1

    return squares

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "-f":
        with open(sys.argv[2], encoding="utf-8") as f:
            data = f.read().strip()
    else:
        data = sys.argv[1].lower()
    
    print(main(data.split("\n")))

