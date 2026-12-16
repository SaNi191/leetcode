# Find the median of two sorted arrays


# Seen a pseudocode solution previously:
"""
Partition both arrays. 
- Look at the greatest of the left (lesser) partitions, if its less than the least of the right (greater) partitions, then you have split
- If odd, take the largest of the left; else get the mean of the two as median

log(n)
"""

arr1 = [1, 1, 2, 3]
arr2 = [3, 4, 5, 6]

m = len(arr1)
n = len(arr2)

mid = (m + n + 1)//2# left + right == mid, left partitions must have mid elements

# guess will be number of values in left partition from arr1
def binary_partition(guess, left, right):
    other = mid - guess
    i = guess - 1
    j = other - 1

    left1 = arr1[guess - 1] if guess > 0 else float('-inf')
    left2 = arr2[other - 1] if other > 0 else float('-inf')

    right1 = arr1[guess] if guess <= m else float('inf')
    right2 = arr2[other] if other <= n else float('inf')

    if max(left1, left2) <= min(right1, right2):
        return max(left1, left2) if m+n % 2 else (max(left1, left2) + min(right1, right2)) / 2

    if left1 <= left2:
        return binary_partition((guess + right + 1)//2, guess, right)
    else:
        return binary_partition((guess + left)//2, left, guess)

    
print(binary_partition(m//2, 0, m-1))
