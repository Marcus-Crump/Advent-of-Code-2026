import sys

def main(lines: list) -> int:
    """Brute force solution that gathers the coordinates of all # in the input
    file. It then loops through the list of # and checks if it makes a square
    based on the distance from each # after that current #.
        Args: 
            lines: A list of strings where each string is a line in the file

        Returns: Number of squares created by # in the file"""
    
    # Number of squares in the file 
    squares = 0 
    # length (num of lines) and width (length of each line)
    l, w = len(lines), len(lines[0])
    # The "queue"
    q = []

    # Gathers the coordinates for all # in the file
    for y,ln in enumerate(lines):
        for x,c in enumerate(ln):
            if c == '#':
                q.append([x,y])

    # Checks if each # makes a square with each subsequent #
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

