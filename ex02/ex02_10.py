def reverseString(stringable):
    return stringable[::-1]

inputStr = input("Enter a string: ")
print("The inverse of", inputStr, "is:", reverseString(inputStr))