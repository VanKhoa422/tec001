def bubble_sort(l):
    for i in range(len(l)-1):
        for j in range(i+1, len(l)):
            if l[i]>l[j]:
                temp=l[i]
                l[i]=l[j]
                l[j]=temp
bubble_sort([5, 7, 9, 10])
def selection_sort(l):
    result=[]
    for i in range(len(l)):
        smallest_num=l[i]
        