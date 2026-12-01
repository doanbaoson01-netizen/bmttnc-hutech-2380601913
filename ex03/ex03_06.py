def removeElement(dictionary, key):
    if key in dictionary:
        del dictionary[key]
        return True
    else: return False

myDict = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
keyToDelete = 'b'
result = removeElement(myDict, keyToDelete)
if result:
    print("Element has been removed: ", myDict)
else: print("Element was not found.")