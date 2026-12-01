def sumOfEven(lst):
    sum = 0
    for num in lst:
        if num % 2 == 0:
            sum+=num
    return sum

input_list = input("Enter a list of number separated by ',': ")
numbers = list(map(int, input_list.split(',')))
totalSumofEven = sumOfEven(numbers)
print("The sum of all even numbers in the list is: ", totalSumofEven)   