import os
os.chdir('./2026')

fn = "data_test_day_02.txt"
fn = "data_day_02.txt"

data = open(fn).readline()

wp = 'roygbv'

tot1 = 0
lp = 0
for x in instr:
  cp = wp.find(x)
  d = cp - lp
  if d <= 0:
    d += 6
  lp = cp
  tot1 += d

print(f"part 1: {tot1}")  

cnts = {}
for x in wp:
  cnts[x] = data.count(x)

adj = 1
tot = 0
for x in list(cnts.values())[:0:-1]:
  if x > 0:
    tot += adj
    adj = 1
  else:
    adj +=1

tot2 = 6 * len(data) - tot
print(f"part 2: {tot2}")  
