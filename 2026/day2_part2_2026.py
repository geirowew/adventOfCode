# Day2 - 2026 Advent of code
# source: https://adventofcode.com/2026

import os
from collections import Counter
from pathlib import Path


def clear_console():
    """Clear the terminal and display the puzzle heading."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print('< .... AoC 2026 Day 2, part 2 .... >')
    print()
    return


def process_the_data(theData):
    """Return the distance traveled by greedily choosing the furthest move."""
    colors = 'roygbv'
    current_color_index = 0
    total_distance = 0
    program = ''.join(theData)
    invalid_colors = set(program) - set(colors)
    if invalid_colors:
        raise ValueError(f"Program contains unknown color(s): {', '.join(sorted(invalid_colors))}")

    remaining_colors = Counter(program)

    for _ in range(len(program)):
        for distance in range(len(colors), 0, -1):
            next_color_index = (current_color_index + distance) % len(colors)
            next_color = colors[next_color_index]

            if remaining_colors[next_color] > 0:
                total_distance += distance
                remaining_colors[next_color] -= 1
                current_color_index = next_color_index
                break

    return total_distance


def get_the_data():
    """Read the program as a list of lines."""
    input_path = Path(__file__).with_name('day2_2026_test_puzzle_input.txt')
    #input_path = Path(__file__).with_name('day2_2026_puzzle_input.txt')
    return input_path.read_text(encoding='utf-8').splitlines()


def start_the_engine():
    """Read the input, calculate the result, and print it."""
    theData = get_the_data()
    
    result = process_the_data(theData)
    
    print('Total robot travel distance with rearranged program -> ', result, '\n')
    return 


#let's start
if __name__ == '__main__':
    clear_console()
    start_the_engine()