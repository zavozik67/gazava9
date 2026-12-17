n = int(input("Введите n: "))

matrix = [[0] * n for _ in range(n)]
r, c = n // 2, n // 2
matrix[r][c] = 1
num = 2

dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]
direction = 0
step = 1

while num <= n * n:
    for _ in range(2):
        for _ in range(step):
            nr, nc = r + dr[direction], c + dc[direction]
            if 0 <= nr < n and 0 <= nc < n:
                r, c = nr, nc
                matrix[r][c] = num
                num += 1
                if num > n * n:
                    break
        direction = (direction + 1) % 4
        if num > n * n:
            break
    step += 1

for row in matrix:
    for val in row:
        print(f"{val:3}", end=" ")
    print()