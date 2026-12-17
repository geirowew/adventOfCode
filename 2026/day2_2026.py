# Day2 - 2026 Advent of code
# source: https://adventofcode.com/2026

import os
from pathlib import Path


def clear_console():
    """Clear the terminal and display the puzzle heading."""
    os.system('cls' if os.name == 'nt' else 'clear')
    print('< .... AoC 2026 Day 2, part 1 .... >')
    print()
    return


def process_the_data(theData):
    """Return the distance traveled while following the color program."""
    colors = 'roygbv'
    current_color_index = 0
    total_distance = 0
    program = ''.join(theData)

    for next_color in program:
        next_color_index = colors.index(next_color)
        distance = (next_color_index - current_color_index) % len(colors)

        """If the next color is the same as the current color, that calculation gives 0. 
           The robot must keep moving until it reaches the next waypoint of that color, 
           one full cycle later, so the script changes that distance to 6."""
        if distance == 0:
            distance = len(colors)

        total_distance += distance
        current_color_index = next_color_index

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
    
    print('Total robot travel distance -> ', result, '\n')
    return 


#let's start
if __name__ == '__main__':
    clear_console()
    start_the_engine()