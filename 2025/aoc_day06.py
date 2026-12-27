import math

fn = "data_test_day_06.txt"
fn = "data_day_06.txt"

data = [[n for n in x.strip('\n').split(' ') if n != ''] for x in open(fn).readlines()]

tot1 = 0
tot2 = 0

#################  PART ONE  #################
tot = []
for x in range(len(data[0])):
  t=int(data[0][x])
  match data[-1][x]:
    case '+':
      for n in data[1:-1]:
        t += int(n[x])
    case '*':
      for n in data[1:-1]:
        t *= int(n[x])
  tot.append(t)
tot1 = sum(tot)

#################  PART TWO  #################
data = [x.strip('\n') for x in open(fn).readlines()]
operators = data[-1]
tot = []
t =[]
for x in range(len(operators)-1,-1,-1):
  str = ''
  for s in data[:-1]:
    str += s[x]
  if str.strip(' ') != '':
    t.append(int(str))
  if (o := operators[x]) != ' ':
    match o:
      case '+':
        tot.append(sum(t))
      case '*':
        tot.append(math.prod(t))   
    t = []

tot2 = sum(tot)


#################  PRINT  #################
print(f"Part 1: ", tot1)
print(f"Part 2: ", tot2)