# here me out
# interpret each row string as a binary string and convert to an int (stupidly big ints)
# for each pair of ints, AND them together  and then count the number of ones in the result
# then [number of ones] choose 2 should give the number of rectangles you can make from those two rows
# if int size was a problem could just AND a window at a time


# fuuuuuuuuck this does rectangles, my day and idea is ruined
# fine, num ones now needs to just hunt for all pairs of ones a distance j - i apart
# is it better to first find max gap between 1s in a string and then only compare with rows with distance greater than that, probably



# This is stupidly slow, will revisit

def numSquares(b, i, j):
    b = bin(b)[2:].ljust(strLen, "0")
    # h = highestOneGap((bin(b)[2:]).ljust(strLen, "0"))
    gaps = 0
    for m in range(len(b)):
        for n in range(m+1, len(b)):
            if b[m] == "1" and b[n] == "1" and (n - m) == j - i:
                gaps += 1
   # print((bin(b)[2:]).ljust(strLen, "0"))
    # print(j-i)
    return gaps

def highestOneGap(s):
    #brute
    bgap = 0
    for i in range(len(s)):
        for j in range(i+1,len(s)):
            if s[i] == "1" and s[j] == "1" and (j-i) > bgap:
                bgap = j - i
    return bgap

with open("test.txt") as f:
    dataRaw = [line.strip() for line in f]


strLen = len(dataRaw[0])

data = list(map(lambda x: x.replace("#","1"), dataRaw))
data = list(map(lambda x: int(x.replace(".","0"),2), data))

cum = 0
for i in range(len(data)):
    for j in range(i+1, len(data)):
        # print(bin(data[i]))
        # print(bin(data[j]))
        # print(bin(data[i] & data[j]))
        foo = numSquares(data[i] & data[j], i,j)
        cum += foo
        # print(int((foo * (foo + 1))/2), end=" ")

print(cum)







