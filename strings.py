def string_length(text):
    count = 0
    for char in text:
        count += 1
    return count


text = input("Enter a string: ")
print("Length of the string:", string_length(text))

#second quention is reverse the string


def reverse_string(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text


text = input("Enter a string: ")
print("Reversed string:", reverse_string(text))