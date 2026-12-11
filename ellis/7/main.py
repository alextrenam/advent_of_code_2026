# are all instructions necessary? is it better to find SHOVEL and work backwards?
# for now lets just work out the locations of everything

with open("input.txt") as f:
    data = [line.strip() for line in f]

locations = {}
betweens = {}
froms = {}


for line in data:
    print(line)
    split = line.split(" ")
    if len(split[0]) == 1:
        print(split[0])
    if split[2] == "at":
        coords = list(map(int,split[3].split(",")))
        locations[split[0]] = (coords[0],coords[1])
        continue

    if split[2] == "between":
        foo = split[3]
        bar = split[5]
        if len(set([foo,bar,split[0]])) == 1:
            print(foo,bar,split[0])
            print("uh oh")
            exit()
        if foo in locations and bar in locations:
            x1, y1 = locations[foo]
            x2, y2 = locations[bar]
            locations[split[0]] = ((x1+x2) / 2, (y1 + y2) / 2)
        else:
            betweens[split[0]] = (foo,bar)


    if split[3] == "from":

        x1, y1 = list(map(int, split[2].split(",")))
        if split[4] in locations:
            x2, y2 = locations[split[4]]
            locations[split[0]] = (x1+x2, y1+y2)
        else:
            froms[split[0]] = [split[4], (x1,y1)]

while "SHOVEL" not in locations:
    print(f"bet len: {len(betweens)}")
    toDelete = []
    for line in betweens:
        print(line)
        foo = betweens[line][0]
        bar = betweens[line][1]
        if foo in locations and bar in locations:
            x1, y1 = locations[foo]
            x2, y2 = locations[bar]
            locations[line] = ((x1+x2)/2, (y1+y2)/2)
            toDelete.append(line)
            continue

        if foo in locations and line in locations: #X hack
            x1, y1 = locations[line]
            x2, y2 = locations[foo]
            locations[bar] = (2*x1 - x2, 2*y1 - y2)
            toDelete.append(line)
            print(line, foo, bar)
            if bar == "X":
                exit()
            continue

        if bar in locations and line in locations: #X hack
            x1, y1 = locations[line]
            x2, y2 = locations[bar]
            locations[foo] = (2*x1 - x2, 2*y1 - y2)
            toDelete.append(line)
            continue



    for d in toDelete:
        del betweens[d]

    
    toDelete = []
    print(f"from len: {len(froms)}")
    for line in froms:
        foo = froms[line][0]
        if foo in locations and line in locations:
            print("both known")
            toDelete.append(line)
            continue
        if foo in locations:
            print("normal one")
            x1, y1 = locations[foo]
            x2, y2 = froms[line][1]
            locations[line] = (x1+x2, y1+y2)
            toDelete.append(line)
            continue


        if line in locations:
            print("other one")
            print(line,foo, froms[line][1])
            x1, y1 = locations[line]
            x2, y2 = froms[line][1]
            locations[foo] = (x1-x2, y1-y2)
            toDelete.append(line)
            continue


    for d in toDelete:
        del froms[d]
            

print(locations)
# gross but worked

print(locations["SHOVEL"])


for key in betweens:
    if key == betweens[key][0] or key == betweens[key][1]:
        print(key, betweens[key])

# ffs part 2 is dastardly
# X is only referenced as something that something else is between
# when doing a pass, should check whether 2 of the 3 in a between have known locations
# either fked something up or stuck in a dependency chain


# RHTC is between QNCRK and X
# RHTC is between WFFG and QNCRK
# so in fact WFFG = X but something is wrong still
# also feels cheap bc i looked inside input

# am i writing a linker??

# i think i should try to rewrite
