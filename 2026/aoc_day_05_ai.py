import re
from itertools import product
from pathlib import Path


MAX_DISPLAY = 9999
BUTTON_PATTERN = re.compile(r"\[([^\]]+)\]")


def parse_buttons(filename):
    text = filename.read_text()
    return BUTTON_PATTERN.findall(text)


def make_button(text):
    if text.isdigit():
        return lambda display: int(text) if display == 0 else int(str(display) + text)

    if text.startswith("*"):
        factor = int(text[1:])
        return lambda display: display * factor

    if text.startswith("/"):
        divisor = int(text[1:])
        return lambda display: display // divisor

    replacement = re.fullmatch(r"(\d+)->(\d+)", text)
    if replacement:
        old, new = replacement.groups()
        return lambda display: int(str(display).replace(old, new))

    if text == "oct":
        return lambda display: int(oct(display)[2:], 10)

    if text == "bksp":
        return lambda display: int(str(display)[:-1] or "0")

    raise ValueError(f"Unknown button: {text}")


def part_one(buttons):
    displays = set()

    for sequence in product(buttons, repeat=3):
        display = 0
        for button in sequence:
            display = button(display)
        displays.add(display)

    return sum(displays)


def part_two(buttons):
    reachable = set()
    pending = [0]

    while pending:
        display = pending.pop()
        if display in reachable:
            continue

        reachable.add(display)

        for button in buttons:
            next_display = button(display)
            if next_display <= MAX_DISPLAY and next_display not in reachable:
                pending.append(next_display)

    return sum(reachable)


def main():
    folder = Path(__file__).parent
    text_buttons = parse_buttons(folder / "data_day_05.txt")
    buttons = [make_button(button) for button in text_buttons]

    print(f"Part 1: {part_one(buttons)}")
    print(f"Part 2: {part_two(buttons)}")


if __name__ == "__main__":
    main()
