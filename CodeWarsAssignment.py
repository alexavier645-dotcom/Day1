# Sum of positive|
def positive_sum(arr):
    sum = 0
    for num in arr:
        if num > 0: 
            sum += num 
    
    return sum


# Opposite number
def opposite(number):
    return -number


# Parse nice int from char problem
def get_age(age):
    num = int(age[0])
    return num


# Count of positives / sum of negatives
def count_positives_sum_negatives(arr):
    if  not arr:
        return []
    cnt_sum = 0
    neg_sum = 0
    for num in arr:
        if num > 0:
            cnt_sum += 1
        elif num < 0:
            neg_sum += num
    arr.append (cnt_sum)
    arr.append (neg_sum)
    return[cnt_sum, neg_sum]

