import sys

def within_bounds(l:int, w:int, di:int, dj:int) -> bool:
    """Helper funtion to determine if the given indices di and dj are within
        the bounds of the length and width of the input list

        Args:
            l: length of the list (number of lines)
            w: width of the list (length of each line)
            di: the i index to be checked
            dj: the j index to be checked

        Returns:
            Returns bool for if di is within range of l and dj is within range
            of w
    """
    return (l > di) and (w > dj)

def main(lines: list) -> int:
    squares = 0
    l = len(lines)

    for i in range(l):
        w = len(lines[i])
        start = -1

        for j in range(w):
            if start < 0 and lines[i][j] == "#":
                start = i
            
            elif start >= 0 and lines[i][j] == "#":
                d = j - start
                di, dj = (i + d), (j + d)
                
                if (within_bounds(l, w, di, dj)
                and lines[di][j] == lines[di][dj] == "#"):
                    squares += 1
                
                j = d
    return squares

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "-f":
        with open(sys.argv[2], encoding="utf-8") as f:
            data = f.read().strip()
    else:
        data = sys.argv[1].lower()
    
    print(main(data.split("\n")))

