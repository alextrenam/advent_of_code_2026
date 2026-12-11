
# Keep passing until can no longer do one of the following:
    # store immediate position
    # resolve "from" if one position is known
    # resolve "between" if two positions are known

# Now we are in dependency hell e.g.
# A = (B+X)/2
# A = (W+B)/2
# => X = w

# perhaps then you replace say all instances of W with X 
# and hope that you can now resolve something?

# Resolveables:
# A is between A and X => A = X
# A is between X and X => A = X


# problem with last attempt: was storing in a dict but was overwriting the key if a later
# instruction started with same string
# maybe instead the value of the key should be a list of expressions for key

# is it good to have a table that keeps track of where each symbol is referenced?

with open("input.txt") as f:
    data = [line.strip() for line in f]

locs = {}
expD = {}
refsD = {}

def addOrAppend(d, key, group, value):
    if key not in d:
        d[key] = {}

    if group not in d[key]:
        d[key][group] = [value]
    else:
        d[key][group].append(value)


for line in data:
    split = line.split(" ")
    if split[2] == "between":
        foo = ["b", split[3], split[5]]
        addOrAppend(refsD,  split[3], "b", split[0])
        addOrAppend(refsD, split[5], "b", split[0])
        addOrAppend(expD, split[0], "b", [split[3],split[5]])
    elif split[2] == "at":
        locs[split[0]] = list(map(int, split[3].split(",")))
        continue
    elif split[3] == "from":
        foo = ["f", split[2], split[4]]
        addOrAppend(refsD, split[4], "f", split[0])
        addOrAppend(expD, split[0], "f", [list(map(int, split[2].split(","))), split[4]])


    # if split[0] not in expD:
    #     expD[split[0]] = [foo]
    # else:
    #     expD[split[0]].append(foo)





for i in expD:
    print(i)
    print(f"  {expD[i]}")

for symbol in refsD:
    print(symbol)
    print(f"  {refsD[symbol]}")
    for group in refsD[symbol]:
        for other in refsD[symbol][group]:
            print(f"  {expD[other][group]}")

# resolveable: 
# A is P from X
# A is P from Y
# => X = Y

same_locations = []

# for key in expD:
#     exps = expD[key]
#
#     froms = list(filter(lambda x: x[0] == "f", exps))
#     btwns = list(filter(lambda x: x[0] == "b", exps))
#     coord = list(filter(lambda x: x[0] == "c", exps))
#     print(key, list(froms), list(btwns), list(coord))
#     for i in range(len(froms)):
#         for j in range(i+1, len(froms)):
#             if froms[i][1] == froms[j][1]:
#                 print("SAME")
#                 same_locations.append((froms[i][2], froms[j][2]))
#
#
# print(same_locations)
# for i in refsD:
#     print(i, refsD[i])
# print(refsD)


# so now i have all expressions for a symbol and all references of a symbol
# I guess I want to loop until the reference table is empty, i.e. when i resolve a reference i remove
# it from the reference table

# lets first resolve "froms" with duplicate P:



def unionRefs(ref1, ref2, group):
    print(f"union: {ref1}  {ref2} {group}")
    if ref1 == ref2:
        return
    if (ref1 not in refsD or ref2 not in refsD):
        return

    # both have references
    # hm i guess here pointers would be nice
    
    # if "f" in refsD[ref1]:
    #     for ref in refsD[ref1]["f"]:
    #         print(expD[ref]["f"])
    
    # if "b" in refsD[ref1]:
    #     for ref in refsD[ref1]["b"]:
    #         print(expD[ref]["b"])
    for g in refsD[ref1]:
        for ref in refsD[ref1][g]:
            if g in refsD[ref2]:
                refsD[ref2][g].append(ref)
        # update expression
                for exp in expD[ref][g]:
                    for i in exp:
                        if exp[1] == ref1:
                            exp[1] = ref2




    # if "f" in refsD[ref1]:
    #     for ref in refsD[ref1]["f"]:
    #         print(expD[ref]["f"])
    #
    # if "b" in refsD[ref1]:
    #     for ref in refsD[ref1]["b"]:
    #         print(expD[ref]["b"])
    #remove dupes
    if "f" in refsD[ref2]:
        refsD[ref2]["f"] = list(set(refsD[ref2]["f"]))

    if "b" in refsD[ref2]:
        refsD[ref2]["b"] = list(set(refsD[ref2]["b"]))

    del refsD[ref1]

    # hmm but i also want to go into each reference and update it
    # maybe i should actually store the location of the instruction
    # hm but then I would have to update refs table when i remove an instruction

    



print(len(refsD))

def update():
    for key in expD:
        if "f" in expD[key] and len(expD[key]["f"]) > 1: # second second only checked if first passes
            froms = expD[key]["f"]
            for i in range(len(froms)-1, -1, -1): 
                for j in range(i-1, -1, -1):
                    if froms[i][0] == froms[j][0]:
                        unionRefs(froms[i][1], froms[j][1], "f")
                        expD[key]["f"].pop()



    for key in expD:
        if "b" in expD[key] and len(expD[key]["b"]) > 1:
            betweens = expD[key]["b"]
            for i in range(len(betweens)-1, -1, -1):
                for j in range(i-1, -1, -1):
                    if betweens[i][0] == betweens[j][0]:
                        unionRefs(betweens[i][1], betweens[j][1], "b")
                        expD[key]["b"].pop()
                    elif betweens[i][1] == betweens[j][0]:

                        unionRefs(betweens[i][0], betweens[j][1], "b")
                        expD[key]["b"].pop()
                    elif betweens[i][0] == betweens[j][1]:

                        unionRefs(betweens[i][1], betweens[j][0], "b")
                        expD[key]["b"].pop()
                    elif betweens[i][1] == betweens[j][1]:

                        unionRefs(betweens[i][0], betweens[j][0], "b")
                        expD[key]["b"].pop()



def getLocs():
    for symbol in expD:
        if "f" in expD[symbol]:
            for exp in expD[symbol]["f"]:
                if exp[1] in locs:
                    locs[symbol] = [locs[exp[1]][0] + exp[0][0], locs[exp[1]][1] + exp[0][1]]
                    if symbol in refsD:
                        del refsD[symbol]
                    expD[symbol]["f"].remove(exp)
                elif symbol in locs:
                    locs[exp[1]] = [locs[symbol][0] - exp[0][0], locs[symbol][1] - exp[0][1]]
                    expD[symbol]["f"].remove(exp)


        if "b" in expD[symbol]:
            for exp in expD[symbol]["b"]:
                if exp[0] in locs and exp[1] in locs:
                    locs[symbol] = [(locs[exp[0]][0] + locs[exp[1]][0]) / 2, (locs[exp[0]][1] + locs[exp[1]][1])/2]
                    if symbol in refsD:
                        del refsD[symbol]
                    expD[symbol]["b"].remove(exp)

                elif symbol in locs and exp[1] in locs:
                    locs[exp[0]] = [(locs[symbol][0] + locs[exp[1]][0]) / 2, (locs[symbol][1] + locs[exp[1]][1])/2]
                    if exp[0] in refsD:
                        del refsD[exp[0]]
                    expD[symbol]["b"].remove(exp)

                elif symbol in locs and exp[0] in locs:
                    locs[exp[1]] = [(locs[symbol][0] + locs[exp[0]][0]) / 2, (locs[symbol][1] + locs[exp[0]][1])/2]
                    if exp[1] in refsD:
                        del refsD[exp[1]]
                    expD[symbol]["b"].remove(exp)

    

print("before")
for i in range(25):       
    print(f"loop: {i}")
    print(len(refsD))
    print(f"len locs: {len(locs)}")
    update()
    getLocs()

print("ok")

for i in refsD:
    if f in refsD[i]:
        if len(refsD[i]["b"]) > 1:
            print(i)
            print(refsD[i])
            for symb in refsD[i]["b"]:
                if len(expD[symb]["b"]) > 1:
                    print(symb)
                    print(expD[symb]["b"])


delKeys = []
for i in expD:

    entry = expD[i]
    if "f" in entry and len(entry["f"]) == 0 and "b" not in entry:
        delKeys.append(i)

    if "b" in entry and len(entry["b"]) == 0 and "f" not in entry:
        delKeys.append(i)

    if "b" in entry and "f" in entry and len(entry["b"]) == 0 and len(entry["f"]) == 0:
        delKeys.append(i)


for i in delKeys:
    del expD[i]


for i in expD:
    entry = expD[i]

    # print(i,entry)
    if i in locs:
        print(i, entry)

    if "b" in entry:
        for j in entry["b"]:
            if j[0] in locs and j[1] in locs:
                print("both are known")
                print(f"{j[0]}: {locs[j[0]]}")
                print(f"{j[1]}: {locs[j[1]]}")
            if i in locs and j[1] in locs:
                print("both are known")
                print(f"{i}: {locs[i]}")
                print(f"{j[1]}: {locs[j[1]]}")
            if j[0] in locs and i in locs:
                print("both are known")
                print(f"{i}: {locs[i]}")
                print(f"{j[0]}: {locs[j[0]]}")




