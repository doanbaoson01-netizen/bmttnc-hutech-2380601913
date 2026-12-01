def countApperance(lst):
    countDict = {}
    for item in lst:
        if item in countDict:
            countDict[item] += 1
        else: countDict[item] = 1
    return countDict

input_str = input("Enter a list of words separated by space: ")
word_list = input_str.split()
numberOfApperance = countApperance(word_list)
print("Number of apperance for each element is: ", numberOfApperance)