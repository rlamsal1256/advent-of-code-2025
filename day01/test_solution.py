"""
Tests for Day 1 solution
"""
import pytest
from solution import parse_instruction, simulate_rotation, solve


def test_parse_instruction():
    """Test instruction parsing."""
    assert parse_instruction('R83') == ('R', 83)
    assert parse_instruction('L12') == ('L', 12)
    assert parse_instruction('R1') == ('R', 1)
    assert parse_instruction('L99') == ('L', 99)


def test_simulate_rotation_right():
    """Test right rotations."""
    assert simulate_rotation(50, 'R', 10) == 60
    assert simulate_rotation(95, 'R', 10) == 5  # Wraps around
    assert simulate_rotation(99, 'R', 1) == 0   # Edge case


def test_simulate_rotation_left():
    """Test left rotations."""
    assert simulate_rotation(50, 'L', 10) == 40
    assert simulate_rotation(5, 'L', 10) == 95   # Wraps around
    assert simulate_rotation(0, 'L', 1) == 99    # Edge case


def test_example_input():
    """Test with the example input from the problem."""
    result = solve('../inputs/day01_example.txt')
    assert result == 3, f"Expected 3 but got {result}"


def test_manual_simulation():
    """Manually trace through first few example instructions."""
    pos = 50

    # R83: 50 + 83 = 133 % 100 = 33
    pos = simulate_rotation(pos, 'R', 83)
    assert pos == 33

    # L12: 33 - 12 = 21
    pos = simulate_rotation(pos, 'L', 12)
    assert pos == 21

    # R35: 21 + 35 = 56
    pos = simulate_rotation(pos, 'R', 35)
    assert pos == 56
