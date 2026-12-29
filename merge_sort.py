def merge_sort(arr):
    if len(arr)>1:
        mid=len(arr)//2
        left=arr[:mid]
        right=arr[mid:]

        left=merge_sort(left)
        right=merge_sort(right)

        result=[]
        while left and right:
            if left[0]<right[0]:
                result.append(left.pop(0))
            else:
                result.append(right.pop(0))

        result.extend(left)
        result.extend(right)
        return result
    return arr

arr=[12,43,55,22,11,4,32]

print("Original arr: ",arr)

arr=merge_sort(arr)
print("After Sorting :",arr)



