import sys 
import d2p1 as p1

def rearrange(data):
    order = "rvbgyo" 
    cols = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}

    for c in data:
        cols[c] += 1
    
    newdat = ['']*(cols['r']+cols['o']+cols['y']+cols['g']+cols['b']+cols['v'])

    let = 0
    for i in range(len(newdat)):
        while cols[order[let]] == 0:
            let += 1
        
        newdat[i] = order[let]
        cols[newdat[i]] -= 1
        
    return "".join(newdat)

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "-f":
        with open(sys.argv[2], encoding="utf-8") as f:
            data = f.read().strip()
    else:
        data = sys.argv[1].lower()
    if len(data) > 1:
        ridata = rearrange(data)
        print(p1.main(ridata))

