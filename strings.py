def string_length(text):
    count = 0
    for char in text:
        count += 1
    return count


text = input("Enter a string: ")
print("Length of the string:", string_length(text))