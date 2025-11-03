n = 5
k = 3
start = [1,2,3]
stop = [3,4,5]
a = ["pseudo element"] + start

while (True) :
    i = k
    while (a[i] == n-k+i) :
        i = i - 1
    if ( i == 0) :
        break
    else :
        a[i] = a[i] + 1
        for j in range(i+1,k+1) :
            a[j] = a[j-1] + 1
    print(a)