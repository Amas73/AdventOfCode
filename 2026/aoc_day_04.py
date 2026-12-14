import os
from math import ceil
from itertools import product
import re

os.chdir('./2026')

fn = "data_test_day_04.txt"
fn = "data_test_day_04b.txt"
# fn = "data_day_04.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

def get_codes(barcode_str):
  codes = barcode_str.replace('?','')
  tmp = ''
  for c in codes:
    if c not in tmp:
      tmp += c
  return tmp

def shortest_instruction(barcode_str, l):
  instruction_cnt = l
  for x in range(1, l):
    seq = barcode_str[0:x]
    new_barcode = seq * ceil(l / len(seq))
    if new_barcode[:l] == barcode_str:
      instruction_cnt = x
      break
  return instruction_cnt

def get_shortest(barcode_str):
  codes = get_codes(barcode_str)
  match = barcode_str.replace('?','.')
  l = len(barcode_str)
  short = l
  if len(codes) >= 1:
    for t in product(codes, repeat = l):
      c = ''.join(t)
      if re.match(match, c):
        short = min(short, shortest_instruction(c, l))
  else:
    short = 1
  return short

tot1 = 0
for barcode in data:
  shortest = get_shortest(barcode)
  tot1 += shortest

print(f"part 1: {tot1}")

barcode = ''.join(data)
tot2 = get_shortest(barcode)
print(f"part 2: {tot2}")
