import sys 
import d2p1 as p1

def rearrange(nput):
    order = "rvbgyo" 
    cols = {"r":0,"o":0,"y":0,"g":0,"b":0,"v":0}

    for c in nput:
        cols[c] += 1
    
    newinp = ['']*(cols['r']+cols['o']+cols['y']+cols['g']+cols['b']+cols['v'])

    let = 0
    for i in range(len(newinp)):
        while cols[order[let]] == 0:
            let += 1
        
        newinp[i] = order[let]
        cols[newinp[i]] -= 1
        
    return "".join(newinp)

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "-f":
        with open(sys.argv[2], encoding="utf-8") as f:
            nput = f.read().strip()
    else:
        nput = sys.argv[1].lower()
    if len(nput) > 1:
        rinput = rearrange(nput)
        print(p1.main(rinput))

