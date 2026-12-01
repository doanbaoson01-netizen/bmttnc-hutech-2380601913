def reverseList(lst):
    return lst[::-1]

input_list = input("Enter the list of numbers separated by a comma: ")
numbers = list(map(int, input_list.split(',')))
reversedNumbers = reverseList(numbers)
print("The reverse of list is: ", reversedNumbers)