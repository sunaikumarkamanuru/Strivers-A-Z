# find the largest number in the array
def bruteforce(arr):    # time complexity: O(n logn)
    arr.sort()
    return arr[-1]
if __name__== "__main__":
    arr1 = [2,5,1,3,0]
    arr2 = [8,10,5,7,9]
    print("The Largest number in arr1: ", bruteforce(arr1))
    print("The Largest number in arr2: ", bruteforce(arr2))
    
    
def optimal(arr):         # time complexity: O(n), as we are iterating the array only once
    max = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > max:
            max = arr[i]
    return max
if __name__ == "__main__":
    arr1 = [2,5,1,3,0]
    arr2 = [8,10,5,7,9]
    print("The largest number in optimal arr1: ", optimal(arr1))
    print("The largest number in optimal arr2: ", optimal(arr2))
    
    
# Find Second Smallest and Second Largest Element in an array
def bruteforce(arr):
    arr.sort()
    if len(arr)<2:
        return None
    return arr[1], arr[-2]
if __name__ == "__main__":
    arr1 = [1,2,7,4,7,5]
    arr2 = [1]
    print("Find Second Smallest and Second Largest Element in an array1: ",bruteforce(arr1))
    print("Find Second Smallest and Second Largest Element in an array2: ",bruteforce(arr2))