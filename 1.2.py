def is_palindrome(text):
    text = text.lower().replace(" ", "")
    stack = []

    for char in text:
        stack.append(char)

    reversed_text = ""

    while stack:
        reversed_text += stack.pop()

    return text == reversed_text


print(is_palindrome("Racecar"))