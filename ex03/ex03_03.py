def tulpleCreatingFromList(lst):
    return tuple(lst)

input_list = input("Enter a list of numbers separated by comma ")
numbers = list(map(int, input_list.split(',')))
myTuple = tulpleCreatingFromList(numbers)
print("List: ", numbers)
print("Tuple from List: ", myTuple)