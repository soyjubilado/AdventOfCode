## Things I learned during AoC 2025

  - Day 1: reduce 
  - Day 2: reduce can take an initializer

## Notes On Individual Days

### Day 1

  - So short I didn't have functions for part 1 and part 2

### Day 2

  - Very weird looking code using reduce.
  - I did like that part 2 directly called part 1.

### Day 3

  - Getting challenging fast.
  - A grid class was not needed, as there is no
    graph manipulation. You just need to be able to
    calculate expected points, and see if they exist
    in the set of all points.
  - For part 1, I went row by row. In each row, I
    checked every point to see if it could make any
    squares with the remaining points on that row.
  - Part 2 was similar, but every point in the grid had
    to be checked with every other point. I had problems
    double counting squares for a while, but eventually
    was able to specify each square uniquely as a tuple,
    and I kept a running set of tuples for each point
    until I figured out how many total squares that
    point was involved in.