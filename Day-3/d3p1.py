include sys

def main(data):
    return 0

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "-f":
        with open(sys.argv[2], encoding="utf-8") as f:
            data = f.read().strip()
    else:
        data = sys.argv[1].lower()
    main(data)
