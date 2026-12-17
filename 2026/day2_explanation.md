# Day 2: Robot Waypoint Distance

The [Day 2 script](day2_2026.py) calculates the total distance traveled by
the robot as it follows its color program.

## Reading the input

The program is read from `day2_2026_puzzle_input.txt`. `Path(__file__)`
locates the input file next to the script, and `splitlines()` returns its
contents as a list of strings. The puzzle input contains one line, so the
list has one item containing the full program.

To try the example input instead, comment out the puzzle input line in
`get_the_data()` and uncomment the test input line.

## Representing the repeating colors

The waypoint colors repeat in this order:

```python
colors = 'roygbv'
```

Each color's position in this string gives it an index: red is `0`, orange
is `1`, yellow is `2`, green is `3`, blue is `4`, and violet is `5`. The
robot starts at red, so `current_color_index` starts at `0`.

## Calculating each move

For each instruction, `colors.index(next_color)` finds the instructed
color's index. The distance is the number of steps forward around the
six-color cycle:

```python
distance = (next_color_index - current_color_index) % len(colors)
```

The `%` operator wraps the difference around the end of the sequence. For
example, moving from violet (index `5`) to orange (index `1`) gives
`(1 - 5) % 6`, which is `2`.

If the next color is the same as the current color, that calculation gives
`0`. The robot must keep moving until it reaches the *next* waypoint of that
color, one full cycle later, so the script changes that distance to `6`.

After adding each move to `total_distance`, the script updates the current
color to the instructed color. This is important because the following move
starts from the robot's new position.

## Checking the example

With the test program `obbvb`, the moves are:

| Instruction | Move | Distance |
| --- | --- | ---: |
| `o` | red to orange | 1 |
| `b` | orange to blue | 3 |
| `b` | blue to the next blue | 6 |
| `v` | blue to violet | 1 |
| `b` | violet to blue | 5 |

The total is `1 + 3 + 6 + 1 + 5 = 16`.

The same function also gives the puzzle's other example totals: `roygbv`
travels `11`, `vbgyor` travels `30`, and `vvvvvv` travels `35`.

For the provided puzzle input, the total distance is **3701**.

## Running

From the repository root in PowerShell:

```powershell
py .\2026\day2_2026.py
```
