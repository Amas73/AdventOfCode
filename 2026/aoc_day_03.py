import os
os.chdir('./2026')

fn = "data_test_day_03.txt"
fn = "data_day_03.txt"

data = [x.strip('\n') for x in open(fn).readlines()]
h = len(data)
w = len(data[0])

def has_tree(x,y):
  return data[y][x] == '#'

def is_tree_sqr(x1, y1, s):
  if not has_tree(x1 + s, y1):
    return False
  if not has_tree(x1 + s, y1 + s):
    return False
  return has_tree(x1, y1 + s)
  
def is_rotated_tree_sqr(x1, y1, rx, ry):
  if x1 - ry >= 0 and x1 + rx < w and y1 + ry + rx < h:
    # print("Hi")
    if not has_tree(x1 + rx, y1 + ry):
      return False
    if not has_tree(x1 - ry, y1 + rx):
      return False
    return has_tree(x1 + rx - ry, y1 + ry + rx)
  return False

mx_size = min(h,w)

tot1 = 0
for sz in range(1, mx_size + 1):
  for b in range(h - sz):
    for a in range(w - sz):
      if has_tree(a,b):
        tot1 += is_tree_sqr(a, b, sz)

print(f"part 1: {tot1}")

tot2 = 0
for b in range(h-1):
  for a in range(w-1):
    if has_tree(a,b):
      for rb in range(h - b):
        for ra in range(1, w - a):
          if rb == ra == 0:
            break
          # print(a, b, ra, rb,end=' ')
          r = is_rotated_tree_sqr(a, b, ra, rb)
          # print(r)
          tot2 += r
print(f"part 2: {tot2}")
