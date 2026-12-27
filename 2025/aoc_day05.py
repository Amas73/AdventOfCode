fn = "data_test_day_05.txt"
fn = "data_day_05.txt"

data = [x.strip('\n') for x in open(fn).readlines()]
gap_idx = [x for x in range(len(data)) if data[x] == ''][0]

ranges = [[int(n) for n in x.split('-')] for x in data[:gap_idx]]
ingredients = data[gap_idx + 1:]

tot1 = 0
tot2 = 0

#################  PART ONE  #################
def inRange(num,low,hi):
  return (num >= low and num <= hi)

def checkRanges(val):
  tot = 0
  for x,y in ranges:
    tot += inRange(val,x,y)
  return (tot>0)
  
for n in ingredients:
  tot1 += checkRanges(int(n))

#################  PART TWO  #################
def joinRanges(range_lst):
  range_lst.sort()
  fresh = []
  fresh.append(range_lst[0])
  cnt = 0
  for x,y in range_lst[1:]:
    found = False
    for n in range(len(fresh)):
      if x<=fresh[n][0] and y>=fresh[n][0]:
        fresh[n][0] = x
        found = True
      if x<=fresh[n][1] and y>=fresh[n][1]:
        fresh[n][1] = y
        found = True
      if x>=fresh[n][0] and y<=fresh[n][1]:
        found = True
    if not found:
      if not [x,y] in fresh:
        fresh.append([x,y])
    else:
      cnt += 1
  return (fresh,(cnt>0))

rngs = ranges.copy()
while True:
  rngs, loop_again = joinRanges(rngs)
  if not loop_again:
    break

rngs.sort()
for x,y in rngs:
  print(x,",",y,": ",y-x+1)
  tot2 += y-x+1


#################  PRINT  #################
print(f"Part 1: ", tot1)
print(f"Part 2: ", tot2)