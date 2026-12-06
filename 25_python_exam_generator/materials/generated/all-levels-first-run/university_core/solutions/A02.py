def is_mirror(text, left, right):
    if left >= right:
        return True
    if text[left] != text[right]:
        return False
    return is_mirror(text, left + 1, right - 1)

text = 'abcda'
result = is_mirror(text, 0, len(text) - 1)
print(result)
