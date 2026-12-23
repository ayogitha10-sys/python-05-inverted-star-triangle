# 05 · Inverted star triangle

Build n rows, removing one star per row. Separate the rows with newlines.

**Try first** — What will `solve(3)` return? Write your guess before opening the solution.

<details>
<summary>Solution and line-by-line walkthrough</summary>

```python
def solve(n):
    rows = []
    for width in range(n, 0, -1):
        rows.append("*" * width)
    return "\n".join(rows)
if __name__ == "__main__":
    print(solve(3))
```

**Returned value** — `'***\n**\n*'`

1. `def solve(n):` — Define a function called solve. Its inputs are n.
2. `rows = []` — Collect each row as a separate string.
3. `for width in range(n, 0, -1):` — Count down from n, stopping before zero.
4. `rows.append("*" * width)` — Repeat the star width times and save the row.
5. `return "\n".join(rows)` — Insert a line break between adjacent rows.
6. `if __name__ == "__main__":` — Run the example only when this file is launched directly.
7. `print(solve(3))` — Call solve with the example values and display what it returns.

</details>

## Practice

1. Predict `solve(1)`.
2. What would range(1, n + 1) change?

<details>
<summary>Check your answers</summary>

1. `'*'`
2. The triangle would grow from one star to n.

</details>

## Run it

With Python 3.10 or newer, run `python solution.py` in this folder. Change the last line to try your own input. Run `python test_solution.py` to check both examples.

[Original practice link](https://www.geeksforgeeks.org/problems/inverted-right-angletriangle-1605691171--104349/1)

This is a standalone learning exercise. Online judges may use a different function signature or input format.
