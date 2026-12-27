import os
import re
from itertools import product

os.chdir('./2026')

fn = "data_test_day_05.txt"
# fn = "data_day_05.txt"

data = [x.strip('\n') for x in open(fn).readlines()][0].replace('[', '').replace(']', '').split(' ')

values = []
display = '0'
for x in product(data, repeat = 3):
  for v in x:
    func = re.match(r'\D*', v).group(0)
    if re.match:
      if func == '*':
        display = str(int(display) * int(re.search(r'\d+', v).group(0)))
      if func == '/':
        display = str(int(display) // int(re.search(r'\d+', v).group(0)))
      if func == '->':
        display = display.replace(re.search(r'\d+', v).group(0))
    


*
/
->
oct
bksp