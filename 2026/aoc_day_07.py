from pathlib import Path
import re

LOCATION_PATTERN = re.compile(r"(\w+) is (.+)")

PART_CONFIG = {
  "test" : {
    "filename": "data_test_day_07.txt"
  },
  "prod": {
    "filename": "data_day_07.txt"
  }
}

def get_locations(filename):
  text = filename.read_text()
  return dict(LOCATION_PATTERN.findall(text))

def get_coordinates(locale):
  match re.search(r"(at|from|between)", locations[locale])[0]:
    case "at":
      return [int(x) for x in re.search(r"(\d+),(\d+)", locations[locale])[0].split(",")]
    case "from":
      offset, reference = locations[locale].split(" from ")
      offset = [int(x) for x in offset.split(",")]
      return [sum(x) for x in zip(get_coordinates(reference), offset)]
    case "between":
      reference1, reference2 = locations[locale].strip(" between ").split(" and ")
      coords1 = get_coordinates(reference1)
      coords2 = get_coordinates(reference2)
      return [(x + y) // 2 for x, y in zip(coords1, coords2)]
  


def main():
  config = PART_CONFIG["test"]
  config = PART_CONFIG["prod"]
  folder = Path(__file__).parent
  global locations
  locations = get_locations(folder / config["filename"])
  print(f"part 1: {get_coordinates("SHOVEL")}")
  print(f"part 2: {get_coordinates("X")}")

if __name__ == "__main__":
  main()
