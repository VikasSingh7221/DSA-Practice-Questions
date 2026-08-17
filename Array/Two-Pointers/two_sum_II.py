def twoSum(numbers, target):
    idx_list = []

    i = 0
    j = len(numbers) - 1

    while i < j:
        if (numbers[i] + numbers[j]) > target:
            j -= 1
        elif (numbers[i] + numbers[j]) < target:
            i += 1
        else:
            return [i + 1, j + 1]

    return [-1, -1]

numbers = [2,7,11,15]
target = 9
print(twoSum(numbers, target))