import os
from math import ceil
from itertools import product
import re

os.chdir('./2026')

fn = "data_test_day_04.txt"
# fn = "data_day_04.txt"

data = [x.strip('\n') for x in open(fn).readlines()]
valid_colours = 'roygbv'

barcode = data[0]
l = len(barcode)

for x in range(1, len(barcode)):
  seq = barcode[0:x]
  new_barcode = seq*ceil(l/len(seq))
  if new_barcode[:l] == barcode:
    instruction_cnt = x
    break


codes = barcode.replace('?','')
match = barcode.replace('?','.')
coll = []
for t in product(codes,l):
  c = ''.join(t)
  if re.match(match, c):
    if c not in coll:
      coll.append(c)

tot1 = 0
print(f"part 1: {tot1}")

tot2 = 0
print(f"part 2: {tot2}")
