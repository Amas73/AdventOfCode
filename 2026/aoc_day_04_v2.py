import os
from math import ceil
from itertools import product
import re

os.chdir('./2026')

fn = "data_test_day_04.txt"
# fn = "data_test_day_04b.txt"
# fn = "data_day_04.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

def get_codes(barcode_string):
  codes = barcode_string.replace('?','')
  tmp = ''
  for c in codes:
    if c not in tmp:
      tmp += c
  return tmp

def shortest_instruction(barcode_str):
  codes = get_codes(barcode_str)
  match = barcode_str.replace('?','.')
  l = len(barcode_str)
  cases = ['']
  instruction_cnt = l
  found = False
  for x in range(l):
    letter = barcode_str[x]
    for n, case in enumerate(cases):
      tmp_case = cases.pop(n)
      if letter != '?':
        cases.append(tmp_case + letter)
      else:
        for c in codes:
          cases.append(tmp_case + c)
    for case in cases:
      print(case)
      seq = case * ceil(l / len(case))
      if seq[:l] == barcode_str:
        found = True
        instruction_cnt = len(case)
        break
    if found:
      break 
  print(f"shortest seq: {case}, instruction_cnt: {instruction_cnt}")
  return instruction_cnt

tot1 = 0
for barcode in data:
  print(f"barcode: {barcode}")
  tot1 += shortest_instruction(barcode)

print(f"part 1: {tot1}")

barcode = ''.join(data)
tot2 = shortest_instruction(barcode)
print(f"part 2: {tot2}")
