def solve(n):
    rows = []
    for width in range(n, 0, -1):
        rows.append("*" * width)
    return "\n".join(rows)
if __name__ == "__main__":
    print(solve(3))
