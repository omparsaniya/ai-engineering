# HERE ARE TYPES OF SORTING AND SERACHING WE ARE GOING TO PERFORM USING USER DEFINED FUNCTIONS AND IMPLEMENTING THERE TIME AND SPACE COMPLEXCITY
#1. BUBBLE SORT 
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(0,len(arr)-i-1):
            if (arr[j]>arr[j+1]):
                arr[j],arr[j+1]=arr[j+1],arr[j]
    print('Sorted array using bubble sort is :',arr)
    print("time complexity of bubble sort is O(n^2) and space complexity is O(1)")
#2 . SELECTION SORT
def selection_sort(arr):
    for i in range(len(arr)):
        min=i
        for j in range(i+1,len(arr)):
            if (arr[j]<arr[min]):
                min=j
        arr[i],arr[min]=arr[min],arr[i]
    print('Sorted array using selection sort is :',arr)
    print("time complexity of selection sort is O(n^2) and space complexity is O(1)")

#3. INSERTION SORT
def insertion_sort(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and key<arr[j]:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    print('Sorted array using insertion sort is :',arr)
    print("time complexity of insertion sort is O(n^2) and space complexity is O(1)")

#4. MERGE SORT
def merge_sort(arr):
    if len(arr)>1:
        mid=len(arr)//2
        L=arr[:mid]
        R=arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i=j=k=0

        while i<len(L) and j<len(R):
            if L[i]<R[j]:
                arr[k]=L[i]
                i+=1
            else:
                arr[k]=R[j]
                j+=1
            k+=1

        while i<len(L):
            arr[k]=L[i]
            i+=1
            k+=1

        while j<len(R):
            arr[k]=R[j]
            j+=1
            k+=1
    print('Sorted array using merge sort is :',arr)
    print("time complexity of merge sort is O(nlogn) and space complexity is O(n)") 
#5. QUICK SORT
def quick_sort(arr):
    if len(arr)<=1:
        return arr
    else:
        pivot=arr[0]
        less_than_pivot=[x for x in arr[1:] if x<=pivot]
        greater_than_pivot=[x for x in arr[1:] if x>pivot]
        return quick_sort(less_than_pivot)+[pivot]+quick_sort(greater_than_pivot)
    print('Sorted array using quick sort is :',arr)
    print("time complexity of quick sort is O(nlogn) and space complexity is O(logn)")

#6. LINEAR SEARCH
def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            print('Element found at index:',i)
            return
    print('Element not found')
    print("time complexity of linear search is O(n) and space complexity is O(1)")
#7. BINARY SEARCH
def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            print('Element found at index:',mid)
            return
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid-1
    print('Element not found')
    print("time complexity of binary search is O(logn) and space complexity is O(1)")
#8. JUMP SEARCH
def jump_search(arr,target):
    n=len(arr)
    step=int(n**0.5)
    prev=0
    while arr[min(step,n)-1]<target:
        prev=step
        step+=int(n**0.5)
        if prev>=n:
            print('Element not found')
            return
    for i in range(prev,min(step,n)):
        if arr[i]==target:
            print('Element found at index:',i)
            return
    print('Element not found')
    print("time complexity of jump search is O(sqrt(n)) and space complexity is O(1)")
#9. EXPONENTIAL SEARCH
def exponential_search(arr,target):
    if arr[0]==target:
        print('Element found at index: 0')
        return
    i=1
    while i<len(arr) and arr[i]<=target:
        i*=2
    binary_search(arr[:min(i,len(arr))],target)
    print("time complexity of exponential search is O(logn) and space complexity is O(1)")

#10. INTERPOLATION SEARCH
def interpolation_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high and target>=arr[low] and target<=arr[high]:
        pos=low+((target-arr[low])*(high-low)//(arr[high]-arr[low]))
        if arr[pos]==target:
            print('Element found at index:',pos)
            return
        if arr[pos]<target:
            low=pos+1
        else:
            high=pos-1
    print('Element not found')
    print("time complexity of interpolation search is O(loglogn) and space complexity is O(1)")
#11. FIBONACCI SEARCH
def fibonacci_search(arr,target):
    fib2=0
    fib1=1
    fib=fib2+fib1
    while fib<len(arr):
        fib2=fib1
        fib1=fib
        fib=fib2+fib1
    offset=-1
    while fib>1:
        i=min(offset+fib2,len(arr)-1)
        if arr[i]<target:
            fib=fib1
            fib1=fib2
            fib2=fib-fib1
            offset=i
        elif arr[i]>target:
            fib=fib2
            fib1=fib1-fib2
            fib2=fib-fib1
        else:
            print('Element found at index:',i)
            return
    if fib1 and arr[offset+1]==target:
        print('Element found at index:',offset+1)
        return
    print('Element not found')
    print("time complexity of fibonacci search is O(logn) and space complexity is O(1)")

#12. COUNTING SORT
def counting_sort(arr):
    max_element=max(arr)
    count=[0]*(max_element+1)
    for i in arr:
        count[i]+=1
    index=0
    for i in range(len(count)):
        while count[i]>0:
            arr[index]=i
            index+=1
            count[i]-=1
    print('Sorted array using counting sort is :',arr)
    print("time complexity of counting sort is O(n+k) and space complexity is O(k) where k is the range of the input")

#13. RADIX SORT
def radix_sort(arr):
    max_element=max(arr)
    exp=1
    while max_element//exp>0:
        counting_sort_for_radix(arr,exp)
        exp*=10
    print('Sorted array using radix sort is :',arr)
    print("time complexity of radix sort is O(nk) and space complexity is O(n+k) where k is the range of the input")

#14. COUNTING SORT FOR RADIX
def counting_sort_for_radix(arr,exp):
    n=len(arr)
    output=[0]*n
    count=[0]*10
    for i in range(n):
        index=(arr[i]//exp)%10
        count[index]+=1
    for i in range(1,10):
        count[i]+=count[i-1]
    for i in range(n-1,-1,-1):
        index=(arr[i]//exp)%10
        output[count[index]-1]=arr[i]
        count[index]-=1
    for i in range(n):
        arr[i]=output[i]

#15. BUCKET SORT
def bucket_sort(arr):
    bucket=[]
    for i in range(len(arr)):
        bucket.append([])
    for j in arr:
        index_b=int(10*j)
        bucket[index_b].append(j)
    for i in range(len(arr)):
        bucket[i]=sorted(bucket[i])
    k=0
    for i in range(len(arr)):
        for j in range(len(bucket[i])):
            arr[k]=bucket[i][j]
            k+=1
    print('Sorted array using bucket sort is :',arr)
    print("time complexity of bucket sort is O(n+k) and space complexity is O(n+k) where k is the number of buckets")
#16. SHELL SORT
def shell_sort(arr):
    n=len(arr)
    gap=n//2
    while gap>0:
        for i in range(gap,n):
            temp=arr[i]
            j=i
            while j>=gap and arr[j-gap]>temp:
                arr[j]=arr[j-gap]
                j-=gap
            arr[j]=temp
        gap//=2
    print('Sorted array using shell sort is :',arr)
    print("time complexity of shell sort is O(nlogn) and space complexity is O(1)")
#17. TIM SORT
def tim_sort(arr):
    arr.sort()
    print('Sorted array using tim sort is :',arr)
    print("time complexity of tim sort is O(nlogn) and space complexity is O(n)")
#18. HEAP SORT
def heap_sort(arr):
    n=len(arr)
    for i in range(n//2-1,-1,-1):
        heapify(arr,n,i)
    for i in range(n-1,0,-1):
        arr[i],arr[0]=arr[0],arr[i]
        heapify(arr,i,0)
    print('Sorted array using heap sort is :',arr)
    print("time complexity of heap sort is O(nlogn) and space complexity is O(1)")
def heapify(arr,n,i):
    largest=i
    l=2*i+1
    r=2*i+2
    if l<n and arr[l]>arr[largest]:
        largest=l
    if r<n and arr[r]>arr[largest]:
        largest=r
    if largest!=i:
        arr[i],arr[largest]=arr[largest],arr[i]
        heapify(arr,n,largest)
#THIS SORTING IS THE SORTING DONE FOR TREE IN DATA STRUCTURE





size=int(input('enter the size of array'))
arr=[]
for i in range(size):
    arr.append(int(input('enter the element \n')))
quick_sort(arr)
