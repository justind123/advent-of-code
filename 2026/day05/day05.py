from pathlib import Path

INPUT = Path(__file__).parent / 'input.txt'

def read_lines(filename):
    file = open(filename)
    lines = file.read().splitlines()
    return lines

def part1():
    line = read_lines(INPUT)[0]
    instructions = line.split(' ')

    buttons = []
    for instruction in instructions:
        buttons.append(parse_button(instruction))

    seen = set()
    explore3(0, 3, buttons, seen)

    print(sum(seen))

def parse_button(token):
    token = token[1: -1]

    instruction = None
    if '*' in token:
        instruction = ('mul', int(token[-1]))
    elif '/' in token:
        instruction = ('div', int(token[-1]))
    elif '->' in token:
        instruction = ('replace', token[0], token[-1])
    elif 'oct' in token:
        instruction = ('oct',)
    elif 'bksp' in token:
        instruction = ('bksp',)
    else:
        instruction = ('append', token[-1])

    return instruction

def apply_button(instruction, value):
    if instruction[0] == 'append':
        value = str(value) + instruction[1]
    elif instruction [0] == 'mul':
        value *= instruction[1]
    elif instruction[0] == 'div':
        value //= instruction[1]
    elif instruction[0] == 'replace':
        value = str(value).replace(instruction[1], instruction[2])
    elif instruction[0] == 'oct':
        value = oct(int(value))[2:]
    elif instruction[0] == 'bksp':
        if len(str(value)) == 1:
            value = 0
        else:
            value = str(value)[0: -1]

    return int(value)

def explore3(value, pressesLeft, buttons, seen):
    seen.add(value)

    if pressesLeft == 0:
        return

    for button in buttons:
        nextVal = apply_button(button, value)
        explore3(nextVal, pressesLeft - 1, buttons, seen)


def part2():
    line = read_lines(INPUT)[0]
    instructions = line.split(' ')

    buttons = []
    for instruction in instructions:
        buttons.append(parse_button(instruction))

    seen = set()
    exploreAll(0, buttons, seen)

    print(sum(seen))

def apply_button_capped(instruction, value):
    nextVal = apply_button(instruction, value)

    if nextVal > 9999:
        return value

    return nextVal

def exploreAll(value, buttons, seen):
    toVisit = [value]

    while toVisit:
        current = toVisit.pop()

        if current in seen:
            continue

        seen.add(current)

        for button in buttons:
            toVisit.append(apply_button_capped(button, current))

def main():
    part1()
    part2()

if __name__ == '__main__':
    main()