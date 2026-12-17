## Things I learned during AoC 2025

  - Day 1: reduce 
  - Day 2: reduce can take an initializer
  - Day 6: I finally understood the reason that one might want to nest a
           function inside another function -- it's for scoping. All the
           variables local to the outer function are visible to the inner
           function. This idea is used in closures, but I didn't see the
           utility outside of closures.

## Notes On Individual Days

### Day 1

  - So short I didn't have functions for part 1 and part 2

### Day 2

  - Very weird looking code using reduce.
  - I did like that part 2 directly called part 1.

### Day 3

  - Getting challenging fast.
  - A grid class was not needed, as there is no graph manipulation. You just
    need to be able to calculate expected points, and see if they exist in the
    set of all points.
  - For part 1, I went row by row. In each row, I checked every point to see if
    it could make any squares with the remaining points on that row.
  - Part 2 was similar, but every point in the grid had to be checked with
    every other point. I had problems double counting squares for a while, but
    eventually was able to specify each square uniquely as a tuple, and I kept
    a running set of tuples for each point until I figured out how many total
    squares that point was involved in.

### Day 4

  - I genuinely did not have a clue when I looked at the problem. I thought
    there would be some clever solution involving co-prime list indexes, but I
    couldn't see it. So for part 1, I solved it using brute force.

  - I knew that the substring would require all the letters that were present
    in the larger string; so there was a minimum size to start with. Then I
    generated every possible substring of size 1, 2, 3, etc. and checked
    whether it could generate the target string. This worked for small target
    strings.

  - For part 2, brute force wouldn't even work on the example. I did come up
    with this algorithm:

    - Create a dictionary of the indexes of every letter. The keys are the
      letters, and the values are a list of indexes.
    - The smallest possible answer N is the number of letters. The largest
      possible answer N is the length of the string.
    - For every possible N, starting at the smallest, apply

      `lambda x: x % n`

      to every element in the list of indexes of every letter in the
      dictionary of indexes. Eliminate duplicates. If every letter has a
      unique set of modded indexes, and those sets don't overlap, that is the
      N we are seeking.

  - Why this works: Say the substring is length 16. All the letters (say A, B,
    C) will appear in the substring at least once. Every occurrence of A past
    the substring will be at the same index it appears in the substring, mod
    16. No two letters can occupy the same spot in the substring. If two
    letters need to occupy the same spot, then N is not the answer.

  - I have left the brute-force methods for part 1 even though the method in
    part 2 would solve those as well.

### Day 5

  - I used closures to create appropriate functions, then put the functions in
    a list; then used itertools.product to produce every possible permutation,
    with repeats.
  - I used an overly clever reduce() on each list of 3 button presses and kept
    track of what the results were; they were mostly zeros.
  - For part 2, I iterated over the list of resulting numbers to see if
    any button produced any new number. When new numbers stop appearing, we
    were done, and I then added up the numbers.
  - I had to modify the functions so that they would do nothin if the result
    were more than 4 digits.

### Day 6

  - Create an adjacency dictionary.
  - Corners have only two adjacent nodes. Edges have 3. From this, we can
    construct the entire perimeter in order. And from that, we can find the
    centers of two opposite edges. And from that, we can construct the line
    joining the two (using a pathfinding algorithm). I did this, and got the
    correct answer -- but DOH! It was the not the most straighforward method
    and it completely left out the things I needed to do to solve part 2.
  - For real, the first edge of the perimeter can be used to construct the
    entire grid, using an arbitrary corner as (0, 0). Then, there are 4
    possible rotations, and mirror images, for a total of 8 possible
    orientations. For each orientation, map 1 to (47, 30) and determine
    delta-x and delta-y, which are added to the coordinates of 2 and 3. If
    those match the correct coordinates, add delta-x and delta-y to the
    coordinates of 2026.
