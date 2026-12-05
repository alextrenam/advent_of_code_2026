#triple for loop feels bad but a lot faster than my other shit lol



from time import perf_counter
with open("input.txt") as f:
    data = [line.strip() for line in f]

nCols = len(data[0])
nRows = len(data)
squareCount = 0
start = perf_counter()
for ri in range(nRows):
    for ci in range(nCols):
        if data[ri][ci] == ".":
            continue
        for l in range(1,min(nCols-ci, nRows - ri)):
            if data[ri][ci + l] == "." or data[ri + l][ci] == "." or data[ri+l][ci+l] == "#":
                continue
            squareCount += 1
end = perf_counter()


print(squareCount)


print(end - start)


def squaresWithCorner(cx, cy):
    pass





