#stumped 
from time import perf_counter
import itertools
# 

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



def compare(a,b):
    for i in range(len(a)):
        if a[i] == "?":
            continue
        if a[i] != b[i % len(b)]:
            return False
    # print("MATCHING!")
 
    return True

#brute?
start = perf_counter()
count = 0
for i in data:
    print(i)
    foo = []
    bar = set()
    for idx, c in enumerate(i):
        if c != "?":
            foo.append((c,idx))
            bar.add(c)
    if len(bar) in [0,1]: #early exit
        # print(i,"1", end="\n")
        count += 1
        continue
    
    flag = False
    for l in range(2,len(i)+1):
        print(l)
        for j in itertools.product(list(bar),repeat=l):
            flag = compare(i,j)
            if flag == True:
                count += l
                # print(i, l, "".join(j))
                break
        if flag == True:
            break


print(count)
end = perf_counter()
print(end-start) #slow

def compare2(a,b):
    for i in range(len(a)):
        if a[i] == "?" or b[i] == "?":
            continue
        if a[i] != b[i]:
            return False
    return True

#can not brute force for part 2 rip lol
#i have seen the light, let me cook

start = perf_counter()
count = 0
data = ["".join(data)]
# print(data)
for i in data:
    for l in range(1,len(i)+1):
        violation = False
        # print(f"l: {l}")
        if len(i) % l != 0:
            i += "?" * (l - (len(i)) % l) #pad
        for m in range(l):
            temp = None
            for c in range(1,len(i) // l):
                if i[c*l+m] == "?":
                    continue
                if temp == None:
                    temp = i[c*l+m]
                    continue
                if i[c*l+m] != temp:
                    violation = True
                    break
                
            if violation == True:
                break

        if violation == False:
            # print(i, l)
            count += l
            break

print(count)

end = perf_counter()
print(end-start)
#it works but at 10 seconds...
#down to ~0.035 with early pruning
# you cant make me clean my code up



            
            
        


    
    



        
