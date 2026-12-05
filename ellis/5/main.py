# Narrow search space:
#   must start with [A] or [0->A] with A != 0
# Update a list of seen numbers and prune

# whats  even the point of optimising there are only 729 possibilities
# ok maybe for part 2 lol
import math
from time import perf_counter

def readInstructions(path):
    with open(path) as f:
        instructions = f.read().strip().split(" ")
    return instructions



#this definitely did not need to be a class
class Processor:
    def __init__(self, instructions):
        self.decoded = [self.decode(ins) for ins in instructions]

    def decode(self,ins):
        ins = ins[1:-1]
        if ins == "oct":
            return lambda x: int(oct(x)[2:])
        if ins == "bksp":
            return lambda x: x // 10

        if len(ins) == 1:
            return lambda x: int(ins) if x == 0 else 10*x + int(ins)  

        if ins[0] == "*":
            return lambda x: x * int(ins[1])

        if ins[0] == "/":
            return lambda x: x // int(ins[1])

        if len(ins) == 4: #teehee
            return lambda x: int(str(x).replace(ins[0],ins[-1]))



instructions = readInstructions("input.txt")
foo = Processor(instructions)

bar = foo.decoded[0]
total = []
totalIns = 0
for i in range(len(foo.decoded)):
    f = foo.decoded[i]
    for j in range(len(foo.decoded)):
        s = foo.decoded[j]
        for k in range(len(foo.decoded)):
            t = foo.decoded[k]
            print(f"{t(s(f(0)))}: {instructions[i]}{instructions[j]}{instructions[k]}")
            total.append(t(s(f(0))))
            totalIns += 1
print(f"total ins: {totalIns}")
print(set(sorted(total)))

count = 0
for i in set(total):
    count += i
print(count)

print(instructions)
print(foo.decoded[0](0))
print(foo.decoded[3](foo.decoded[1](foo.decoded[0](0))))


# part 2
# what is the stopping condition? think we deffo need to prune and recurse
# oh or this is just "memoryless"? you only care about the number not how you got there
# same would have been applicable above also
def sentinel(func, input):
    # apply func and if more than four digits return input else return func value
    r = func(input)
    return r if r == 0 or math.log(r,10) < 4 else input 



seen = set([0])
cum = 0
new = seen.copy()

start = perf_counter()
while True: # sry
    computed = set()
    for num in new:
        for ins in foo.decoded:
            result = sentinel(ins,num)
            computed.add(result)
    new = computed.difference(seen)
    if len(new) == 0:
        break
    for i in new:
        cum += i
    seen.update(new)


print(cum)
end = perf_counter()
print(end - start)
#whatever, it worked
