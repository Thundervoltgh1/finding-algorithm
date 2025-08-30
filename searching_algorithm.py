#linear search
arr=list(map(int,input("Enter the number").split()))
#map converts the entered number into an integer
print(arr)
key=int(input("Enter the key"))
#method 1
if key in arr:
    print("key exist")
#method 2
for i in arr:
    if i==key:
        print("key exist")
#binary search
def binary_search(arr1,low,high,key1):
    mid=(low+high)//2
    if low<=high:
        if arr1[mid]==key1:
            return mid
        elif arr1[mid]<key:
            pass

