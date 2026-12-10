import sys

def main(data):
    order = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
    steps = 0

    for c in data:
        i = steps%6

        if order[c] > i:
            steps += order[c] - i
        elif order[c] < i:
            steps += (order["v"] - i) + order[c] + 1
        else:
            steps += 6

    return steps


if __name__ == "__main__":
    if sys.argv[1] == "-f":
        name = sys.argv[2]

        with open(name, encoding="utf-8") as f:
            data = f.read().strip()
    else:
        data = sys.argv[1].lower()

    print(main(data))
