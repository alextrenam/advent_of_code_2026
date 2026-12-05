#triple for loop feels bad but a lot faster than my other shit lol



from time import perf_counter
with open("input.txt") as f:
    data = [line.strip() for line in f]
nCols = len(data[0])
nRows = len(data)


def p1():
    squareCount = 0
    start = perf_counter()
    for ri in range(nRows):
        for ci in range(nCols):
            if data[ri][ci] == ".":
                continue
            for l in range(1,min(nCols-ci, nRows - ri)):
                if data[ri][ci + l] == "." or data[ri + l][ci] == "." or data[ri+l][ci+l] == ".":
                    continue
                squareCount += 1
    end = perf_counter()


    print(squareCount)


    print(end - start)


def p2():
    #not happy with it
    squareCount = 0
    start = perf_counter()
    for ri in range(nRows):
        for ci in range(nCols):
            if data[ri][ci] == ".":
                continue
            for l in range(1,min(nCols-ci, nRows - ri)):
                for m in range(min(ci+1, nRows - ri - l)):
                    if data[ri+m][ci + l] == "." or data[ri + l][ci-m] == "." or data[ri+l+m][ci+l-m] == ".":
                        continue
                    squareCount += 1
    end = perf_counter()


    print(squareCount)


    print(end - start)

p1()
p2()

