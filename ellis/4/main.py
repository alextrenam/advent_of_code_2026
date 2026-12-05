with open("input.txt") as f:
    data = [line.strip() for line in f]


for i in data:
    nnWild = 0
    nonWilds = []

    for idx, c in enumerate(i):
        if c != "?":
            nnWild += 1
            nonWilds.append((c,idx))

    if len(set(nonWilds)) in [0,1]:
        print(i,"need 1")
        continue

    if len(nonWilds) == 2 and nnWild == 2:
        firstIdx = nonWilds[0][1]
        secondIdx = nonWilds[1][1]
        if (secondIdx - firstIdx) % 2 == 1:
            print(i, "need 2")
            continue
        print(i, "need")
    



        
