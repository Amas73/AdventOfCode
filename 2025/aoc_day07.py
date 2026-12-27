fn = "data_test_day_07.txt"
#fn = "data_day_07.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

tot1 = 0
tot2 = 0

def active_splitters(l,str):
  lst = [i for i, v in enumerate(str) if v == '^']
  return [x for x in lst if x in l]

def remove_split_lasers(l,s):
  lst = [x for x in l if x not in s]
  # print(''.join([str(x) for x in l]))
  # print(''.join([str(x) for x in lst]))
  return lst

def add_split_lasers(s):
  lst = []
  for x in s:
    lst.append(x-1)
    lst.append(x+1)
  return list(set(lst))

def combine_lasers(l1,l2):
  for x in l2:
    l1.append(x)
  return list(set(l1))

def row_display(r,l,s):
  rw = [x for x in r]
  for n in l:
    rw[n] = '|'
  for n in s:
    rw[n] = '^'
  for x in rw:
    print(x,end='')
  #print()

#################  PART ONE  #################
lasers = [data[0].index('S')]
for row in data[1:]:
  splitters=[]
  if '^' in row:
    splitters = active_splitters(lasers,row)
    remaining_lasers = remove_split_lasers(lasers, splitters)
    additional_lasers = add_split_lasers(splitters)
    lasers = combine_lasers(remaining_lasers, additional_lasers)
    tot1 += len(splitters)
  print(row_display(row,lasers,splitters))


#################  PART TWO  #################



#################  PRINT  #################
print(f"Part 1: ", tot1)
print(f"Part 2: ", tot2)