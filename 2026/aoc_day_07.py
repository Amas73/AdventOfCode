from pathlib import Path
import re
from unittest import case

LOCATION_PATTERN = re.compile(r"(\w+) is (.+)")
SIGN_MAP = str.maketrans({"+": "-", "-": "+"})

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
  match re.search(r"(at|from|between|sub_diff|add_diff)", locations[locale])[0]:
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
    case "sub_diff":
      reference, target = locations[locale].strip(" sub_diff ").split(" to ")
      return [x - y for x, y in zip(get_coordinates(reference), get_coordinates(target))]
    case "add_diff":
      reference, target = locations[locale].strip(" add_diff ").split(" to ")
      return [x + y for x, y in zip(get_coordinates(reference), get_coordinates(target))]

def reverse_coordinates():
  tmp_locations = locations.copy()
  for locale, location in locations.items():
    match re.search(r"(at|from|between)", location)[0]:
      case "at":
        pass
      case "from":
        new_locale = re.search(r"\w+$", location).group()
        new_location = location.replace(locale, new_locale).translate(SIGN_MAP)
        tmp_locations[new_locale] = new_location
      case "between":
        new_locale1, new_locale2 = re.findall('[A-Z]+', location)
        tmp_locations[new_locale1] = f"sub_diff {locale} to {new_locale2}"
        tmp_locations[new_locale2] = f"add_diff {new_locale1} to {locale}"
  locations.update(tmp_locations)

def main():
  config = PART_CONFIG["test"]
  config = PART_CONFIG["prod"]
  folder = Path(__file__).parent
  global locations
  locations = get_locations(folder / config["filename"])
  print(f"part 1: {get_coordinates("SHOVEL")}")

  reverse_coordinates()
  print(f"part 2: {get_coordinates("X")}")

if __name__ == "__main__":
  main()
