fn = "data_test_day_03.txt"
fn = "data_day_03.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

def maxAndPosInList(lst, strt, end):
  mx = 0
  pos = 0
  for n in range(strt,end):
    #print(lst," ",n," ",strt,"-",end)
    if int(lst[n]) > mx:
      mx = int(lst[n])
      pos = n
  return (mx, pos)

def maxNDigits(num_str, n_digits):
  dg = []
  p=0
  for x in range(n_digits):
    v,p = maxAndPosInList(num_str,p,len(num_str)-n_digits+x+1)
    dg.append(v)
    p += 1
  #print(int(''.join([str(x) for x in dg])))
  return int(''.join([str(x) for x in dg]))

tot1 = 0
tot2 = 0

for x in data:
  tot1 += maxNDigits(str(x),2)
  tot2 += maxNDigits(str(x),12)
  
print(f"Part 1: ", tot1)
print(f"Part 2: ", tot2)
