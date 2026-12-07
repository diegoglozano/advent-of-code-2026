with open("data/day_03.txt") as f:
    data = f.read().splitlines()

N_ROWS = len(data)
N_COLS = len(data[0])
print(f"{N_ROWS=}")
print(f"{N_COLS=}")

total_squares = 0
for i in range(N_ROWS):
    for j in range(N_COLS):
        if data[i][j] == "#":
            to_cover = min(
                N_ROWS - i,
                N_COLS - j,
            ) - 1
            for x in range(1, to_cover + 1):
                if (data[i][j + x] == "#") and (data[i + x][j] == "#") and (data[i + x][j + x] == "#"):
                    total_squares += 1
            print(f"{i},{j}")
            print(to_cover)

print(f"{total_squares=}")
