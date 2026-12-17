symbol = input("Символ: ")
height = int(input("Высота: "))
width = int(input("Ширина: "))

i = 0
while i < height:
    j = 0
    while j < width:
        if i == 0 or i == height - 1 or j == 0 or j == width - 1:
            print(symbol, end="")
        else:
            print(" ", end="")
        j += 1
    print()
    i += 1