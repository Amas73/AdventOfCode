fn = "data_test_day_01.txt"
fn = "data_day_01.txt"

data = [x.strip('\n') for x in open(fn).readlines()]
#data = ['R35','L585','L52','R12','L60','R100']

def sign(x):
  return (x > 0) - (x < 0)

dial = 50
zeros = 0
zeros_p2 = 0

for x in data:
  prev = dial
  turn = int(x.replace('L','-').replace('R',''))
  fullTurns = abs(turn)//100
  dial += sign(turn) * (abs(turn)%100)
  if dial < 0:
    if prev != 0:
      fullTurns += 1
    dial += 100
  elif dial >= 100:
    fullTurns += 1
    dial -= 100
  elif dial == 0 and prev != 0:
    fullTurns += 1
  zeros_p2 += fullTurns
  zeros += 1 if dial == 0 else 0

print(f"Part 1: ", zeros)
print(f"Part 2: ", zeros_p2)
