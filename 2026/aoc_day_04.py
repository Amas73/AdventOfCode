import os

os.chdir('./2026')

fn = "data_test_day_04.txt"
fn = "data_test_day_04b.txt"
fn = "data_day_04.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

def shortest_instruction(barcode_str):
  l = len(barcode_str)
  for x in range(1, l + 1):
    seq = [None] * x
    valid = True
    for n, v in enumerate(barcode_str):
      if v == '?':
        continue
      pos = n % x
      if seq[pos] is None:
        seq[pos] = v
      elif seq[pos] != v:
        valid = False
        break
    if valid:
      return x
  return l

tot1 = 0
for barcode in data:
  tot1 += shortest_instruction(barcode)

print(f"part 1: {tot1}")

barcode = ''.join(data)
print(f"part2: {shortest_instruction(barcode)}")