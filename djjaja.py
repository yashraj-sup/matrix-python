A=[[1,2],[-5,0]]
count_positive=0
count_negative=0
count_zero=0
for i in range (2):
    for j in range(2):
        if A[i][j]>0:
            count_positive+=1
            print("positive:",count_positive)
        elif A[i][j]<0:
            count_negative+=1
            print("negative:",count_negative)
        else: 
            count_zero+=1
            print("zero:",count_zero)


