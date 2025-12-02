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


def count_zero_crossings(current_pos: int, direction: str, distance: int) -> int:
    """
    Count how many times the dial passes through 0 during a rotation.
    This counts EVERY click that lands on 0, including during and at the end.
    """
    count = 0

    if direction == 'R':
        # Moving right (increasing numbers)
        # For each position from current_pos+1 to current_pos+distance
        for i in range(1, distance + 1):
            if (current_pos + i) % 100 == 0:
                count += 1
    else:  # direction == 'L'
        # Moving left (decreasing numbers)
        # For each position from current_pos-1 to current_pos-distance
        for i in range(1, distance + 1):
            if (current_pos - i) % 100 == 0:
                count += 1

    return count


def solve(input_path: str) -> int:
    """
    Part 1: Count how many times dial lands on 0 after a rotation.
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


def solve_part2(input_path: str) -> int:
    """
    Part 2: Count how many times dial passes through 0 (including during rotations).
    """
    with open(input_path) as f:
        instructions = [line.strip() for line in f if line.strip()]

    current_pos = 50  # Starting position
    zero_count = 0

    for instruction_line in instructions:
        direction, distance = parse_instruction(instruction_line)
        zero_count += count_zero_crossings(current_pos, direction, distance)
        current_pos = simulate_rotation(current_pos, direction, distance)

    return zero_count


def main():
    # Part 1
    print("=== Part 1 ===")
    example_result = solve('../inputs/day01_example.txt')
    print(f"Example result: {example_result} (expected: 3)")

    result = solve('../inputs/day01.txt')
    print(f"Puzzle answer: {result}")

    # Part 2
    print("\n=== Part 2 ===")
    example_result_p2 = solve_part2('../inputs/day01_example.txt')
    print(f"Example result: {example_result_p2} (expected: 6)")

    result_p2 = solve_part2('../inputs/day01.txt')
    print(f"Puzzle answer: {result_p2}")


if __name__ == '__main__':
    main()
