import sys

def main():
    name = sys.argv[1]

    with open(name, encoding="utf-8") as f:
        data = f.read()

    ids = {}
    
    t3 = [0,0,0]
    key = 0
    i = 0
    for line in data.strip().split("\n"):
        key = int(line.strip())
        if key not in ids:
            ids[key] = 1
        else:
            ids[key] += 1
    
    for i in range(3):
        key = list(ids.keys())[0]
        for k,v in ids.items():
    
            key = k if v > ids[key] else key
        
        t3[i] = key
        ids.pop(key)
    
    return  t3[0] * t3[1] * t3[2]

if __name__ == "__main__":
    print(f"Complete\nResult: {main()}")
