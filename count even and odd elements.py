A=[[1,2],[3,4]]
count_even=0
count_odd=0
for i in range(2):
    for j in range(2):
        if A[i][j]%2==0:
            count_even+=1
        else
            count_odd+=1
print("Even elements:",count_even)
print("Odd elements:",count_odd)
