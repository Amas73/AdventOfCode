from pathlib import Path
import re
from collections import defaultdict
from math import isqrt

fn = "data_test_day_06.txt"
fn = "data_day_06.txt"

CONNECTION_PATTERN = re.compile(r"(\d+)\-(.+)")

def get_connections(filename):
  text = filename.read_text().splitlines()
  return [(int(node), [int(x) for x in neighbours.split(',')])
          for node, neighbours in CONNECTION_PATTERN.findall('\n'.join(text))]

def get_adjacency(connections):
  adjacency = defaultdict(set)
  for node, neighbours in connections:
    for neighbour in neighbours:
      adjacency[node].add(neighbour)
      adjacency[neighbour].add(node)
  return adjacency

def build_grid(adjacency):
  node_count = len(adjacency)
  size = isqrt(node_count)
  if size * size != node_count:
    raise ValueError(f"Expected a square grid, found {node_count} nodes")

  corner = min(node for node, neighbours in adjacency.items()
           if len(neighbours) == 2)
  corner_neighbours = list(adjacency[corner])

  coordinates = {
    corner: (0, 0),
    corner_neighbours[0]: (1, 0),
    corner_neighbours[1]: (0, 1)
  }

  while len(coordinates) < node_count:
    placed_node = False

    for node in adjacency:
      if node in coordinates:
        continue

      candidate_sets = []
      for neighbour in adjacency[node]:
        if neighbour not in coordinates:
          continue

        row, column = coordinates[neighbour]
        candidate_sets.append({
          (row - 1, column),
          (row + 1, column),
          (row, column - 1),
          (row, column + 1)
        })

      if not candidate_sets:
        continue

      candidates = set(candidate_sets[0])
      for candidate_set in candidate_sets[1:]:
        candidates &= candidate_set

      candidates = {
        coordinate for coordinate in candidates
        if 0 <= coordinate[0] < size
        and 0 <= coordinate[1] < size
        and coordinate not in coordinates.values()
      }

      if len(candidates) == 1:
        coordinates[node] = candidates.pop()
        placed_node = True

    if not placed_node:
      raise ValueError("Not enough connections to place every node")

  if len(coordinates) != node_count:
    raise ValueError("Not every node could be placed in the grid")

  positions = {coordinate: node for node, coordinate in coordinates.items()}
  for node, neighbours in adjacency.items():
    row, column = coordinates[node]
    for neighbour in neighbours:
      neighbour_row, neighbour_column = coordinates[neighbour]
      if abs(row - neighbour_row) + abs(column - neighbour_column) != 1:
        raise ValueError(
                         f"Connection {node}-{neighbour} is not orthogonal"
        )

  return [
    [positions[(row, column)] for column in range(size)]
    for row in range(size)
  ]

def main():
  folder = Path(__file__).parent
  connections = get_connections(folder / fn)
  adjacency = get_adjacency(connections)
  grid = build_grid(adjacency)

  middle_x = len(grid) // 2
  middle_y = len(grid[0]) // 2
  print(f"Part 1: {grid[middle_x][middle_y]}")
  
if __name__ == "__main__":
  main()
