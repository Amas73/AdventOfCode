import os
os.chdir('./2026')

fn = "data_test_day_01.txt"
fn = "data_day_01.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

cnts = {}
for x in data:
  if str(x) in cnts:
    cnts[str(x)] += 1
  else:
    cnts[str(x)] = 1

sorted_cnts = dict(sorted(cnts.items(), key=lambda x: x[1], reverse=True))


tot1 = 1
for x in (list(sorted_cnts.keys())[:3]):
  tot1 *= int(x)

print(f"part 1: {tot1}")  

tot2 = 1
for x in (list(sorted_cnts.keys())[-3:]):
  tot2 *= int(x)

print(f"part 2: {tot2}")  
