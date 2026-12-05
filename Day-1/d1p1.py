import sys

def main():
    name = sys.argv[1]

    with open(name, encoding="utf-8") as f:
        data = f.read()

    ids = {}
    
    t3 = [0,0,0]

    for line in data:
        if line not in ids:
            ids[line] = 0
        else:
            ids[line] += 1

    for i in range(3):
        val = next(iter(ids))
        
        for k,v in ids.items():
    
            val = k if v > ids[val] else val
        
        t3[i] = val
        ids.pop(val)
    
    print(t3[0] , t3[1] , t3[2], sep="\n")

if __name__ == "__main__":
    main()
