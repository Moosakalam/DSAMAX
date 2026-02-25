a= [7,4,10,8,3,1]

for i in range(len(a)):
    min = i
    for j in range (i,len(a)):
        if a[min] > a[j]:
            min = j 
    temp = a[min]
    a[min] = a[i]
    a[i] = temp
print(a)
    
# selection sort work by creating an partitioned array where each element is compared from the complete array where if we find min we assign that index as min and at the end of the array we swap the min
# with the index of i pushing the smallest to the partitioned array 
