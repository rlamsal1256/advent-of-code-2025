#!/usr/bin/env python3
"""
Advent of Code 2025 - Day 1
Circular dial simulation with modular arithmetic
"""

def parse_instruction(line: str) -> tuple[str, int]:
    """Parse instruction like 'R83' into direction and distance."""
    direction = line[0]
    distance = int(line[1:])
    return direction, distance


def simulate_rotation(current_pos: int, direction: str, distance: int) -> int:
    """
    Simulate one rotation on the circular dial (0-99).
    L = left/lower numbers, R = right/higher numbers.
    Wraps around: 0-1 = 99, 99+1 = 0.
    """
    if direction == 'L':
        new_pos = (current_pos - distance) % 100
    elif direction == 'R':
        new_pos = (current_pos + distance) % 100
    else:
        raise ValueError(f"Invalid direction: {direction}")

    return new_pos


def solve(input_path: str) -> int:
    """
    Solve the puzzle: count how many times dial lands on 0.
    """
    with open(input_path) as f:
        instructions = [line.strip() for line in f if line.strip()]

    current_pos = 50  # Starting position
    zero_count = 0

    for instruction_line in instructions:
        direction, distance = parse_instruction(instruction_line)
        current_pos = simulate_rotation(current_pos, direction, distance)

        if current_pos == 0:
            zero_count += 1

    return zero_count


def main():
    # Test with example input
    example_result = solve('../inputs/day01_example.txt')
    print(f"Example result: {example_result} (expected: 3)")

    # Solve actual puzzle
    result = solve('../inputs/day01.txt')
    print(f"Puzzle answer: {result}")


if __name__ == '__main__':
    main()
