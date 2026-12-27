fn = "data_test_day_04.txt"
fn = "data_day_04.txt"

data = [x.strip('\n') for x in open(fn).readlines()]

def rollClear(grid, pos):
  adj_rolls = 0
  a,b = pos
  for y in [-1,0,1]:
    for x in [-1,0,1]:
      if (x,y) != (0,0) and a+x >=0 and b+y >=0 and a+x < len(grid[0]) and b+y < len(grid):
        #print('checking: ',b+y,",",a+x)
        if grid[b+y][a+x] == '@':
          adj_rolls += 1
  return adj_rolls <4

tot1 = 0
tot2 = 0

for y in range(len(data)):
  for x in range(len(data[y])):
    img = data[y][x]
    if data[y][x] == '@':
      chk = rollClear(data,(x,y))
      if chk:
        img = 'x'
      tot1 += chk
    #print(img,end='')
  #print('')

def removeRolls(grid):
  tot = 0
  grd = grid.copy()
  for y in range(len(grid)):
    for x in range(len(grid[y])):
      if grid[y][x] == '@':
        chk = rollClear(grid,(x,y))
        if chk:
          grd[y] = grd[y][:x] + '.' + grd[y][x + 1:]
        tot += chk
      #print(img,end='')
    #print('')
  return (grd, tot)

dup_grid = data.copy()
while True:
  dup_grid, cnt = removeRolls(dup_grid)
  tot2 += cnt
  if cnt == 0:
    break
  
print(f"Part 1: ", tot1)
print(f"Part 2: ", tot2)
