fn = "data_test_day_02.txt"
fn = "data_day_02.txt"

data = [[n for n in x.strip('\n').split(',')] for x in open(fn).readlines()][0]

def patternExistsIn(num):
  exists = False
  for x in range(len(num)//2):
    cnt = num.count(num[:x+1])
    if cnt * (x+1) == len(num):
      exists = True
  return exists

tot1 = 0
tot2 = 0

for x in data:
  st,en = x.split("-")
  for n in range(int(st),int(en)+1):
    s = str(n)
    if s[:len(s)//2] == s[len(s)//2:]:
      tot1 += n
    if patternExistsIn(str(n)):
      tot2 += n

print(f"Part 1: ", tot1)
print(f"Part 2: ", tot2)
