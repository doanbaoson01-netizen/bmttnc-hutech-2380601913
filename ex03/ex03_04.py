def getFirstandLast(tuple):
    first_element = tuple[0]
    last_element = tuple[-1]
    return first_element, last_element 

input_tuple = input("Enter tuple, example (1, 2, 3): ")
first, last = getFirstandLast(input_tuple)
print("The first element: ", first)
print("The last element: ", last)