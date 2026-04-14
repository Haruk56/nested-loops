start = int(input("Enter the starting number"))
end = int(input("Enter the ending number"))
for i in range(start,end+1):
    flag = 0
    for j in range(2,i):
        if i % j == 0 :
            flag = 1
            break
    if flag == 0 : 
        print(i)
    