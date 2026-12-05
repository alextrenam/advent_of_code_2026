f = open("input.txt")
data = read(f, String)
close(f)

for i in data
  print(i[1])
  end

println(typeof(data))
data = split(data, "\n")
pop!(data)

data = map((x) -> String.(split(x,"")), data)


for i in data
  println(i)
end
