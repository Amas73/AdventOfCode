import os
import re
from itertools import product

os.chdir('./2026')

fn = "data_test_day_05.txt"
fn = "data_day_05.txt"

data = [x.strip('\n') for x in open(fn).readlines()][0].replace('[', '').replace(']', '').split(' ')

def multiply(disp, a):
  return str(int(disp) * int(a[0]))

def divide(disp, a):
  return str(int(disp) // int(a[0]))

def replace(disp, a):
  return disp.replace(str(a[0]), str(a[1]))

def octal(disp, _ = None):
  return oct(int(disp))[2:]

def bksp(disp, _ = None):
  if len(disp) == 1:
    return '0'
  return disp[:-1]  

def concat(disp, a):
  if disp == '0':
    return a[0]
  return disp + a[0]

operations = {
  '*': multiply,
  '/': divide,
  '->': replace,
  'oct': octal,
  'bksp': bksp
}

def apply_button(display, button):
  func = re.findall(r'\D+', button)
  if func and func[0] in operations:
    return operations[func[0]](display, re.findall(r'\d+', button))
  if not func:
    return concat(display, button)
  return display

values = []
for x in product(data, repeat = 3):
  display = '0'
  for v in x:
    display = apply_button(display, v)
  if int(display) not in values:
    values.append(int(display)) 

print(f"Part 1: {sum(values)}")

reachable = set()
visited = set()
stack = ['0']

while stack:
  display = stack.pop()
  if display in visited:
    continue

  visited.add(display)
  reachable.add(int(display))

  for button in data:
    next_display = apply_button(display, button)
    if int(next_display) <= 9999:
      stack.append(next_display)

print(f"Part 2: {sum(reachable)}")