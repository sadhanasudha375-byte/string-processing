# String Processing Project

# Get two strings from the user
string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

# 1. Check substring presence
substring = input("Enter substring to check: ")

if substring in string1:
    print("Substring is present.")
else:
    print("Substring is not present.")

# 2. Compare two strings
if string1 == string2:
    print("Strings are equal.")
else:
    print("Strings are not equal.")

# 3. Reverse the string
reversed_string = string1[::-1]
print("Reversed String:", reversed_string)

# 4. Check palindrome
if string1 == reversed_string:
    print("Palindrome")
else:
    print("Not a Palindrome")

# 5. Character frequency
character = input("Enter character to count: ")
frequency = string1.count(character)
print("Frequency:", frequency)