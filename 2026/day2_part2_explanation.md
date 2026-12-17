# Day 2, Part 2: Rearranging the Robot Program

The [Part 2 script](day2_part2_2026.py) rearranges the existing instructions
so that on every move the robot takes the furthest available step.

## Counting the remaining instructions

The input is read from `day2_2026_puzzle_input.txt`, just as in Part 1.
`Counter(program)` records how many instructions of each color are still
available. For example, `rybryb` becomes:

```python
{'r': 2, 'y': 2, 'b': 2}
```

The order in the original program no longer matters; only how many of each
color remain matters.

## Choosing the furthest move

The colors form a repeating sequence, `roygbv`. Starting from the robot's
current color, the script checks possible distances from `6` down to `1`.
For each distance, it finds the color at that waypoint:

```python
next_color_index = (current_color_index + distance) % len(colors)
next_color = colors[next_color_index]
```

The modulo operator wraps the index around the six-color sequence. The first
color found with at least one remaining instruction is the best available
move, because distances are being checked from largest to smallest.

The script adds that distance to `total_distance`, uses up one instruction
of that color, and updates the robot's current color. It repeats this once
for every instruction in the original program.

## Walking through `rybryb`

The greedy choices are:

| Move | Current color | Chosen instruction | Distance |
| ---: | --- | --- | ---: |
| 1 | red | red | 6 |
| 2 | red | red | 6 |
| 3 | red | blue | 4 |
| 4 | blue | blue | 6 |
| 5 | blue | yellow | 4 |
| 6 | yellow | yellow | 6 |

The rearranged program is `rrbbyy`, and the total is
`6 + 6 + 4 + 6 + 4 + 6 = 32`.

The script also matches the other examples: `vrvbvg` gives `33`,
`groovyyoyo` gives `55`, and `roygbvroygbvroygbv` gives `103`.

For the provided puzzle input, the total distance is **6091**.

## Running

From the repository root in PowerShell:

```powershell
py .\2026\day2_part2_2026.py
```
