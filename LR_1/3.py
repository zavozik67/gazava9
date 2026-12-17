text = input("Введите строку: ").lower().replace(" ", "")
left = 0
right = len(text) - 1
is_palindrome = True

while left < right:
    if text[left] != text[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1

print("Да, это палиндром" if is_palindrome else "Нет, это не палиндром")