mang = []
start = [0,0,0,0]
stop = [1,1,1,1]
a = ["pseudo element"] + start
n = 4

while True :
    i = n
    while a[i] == 1 :
        a[i] = 0
        i = i - 1
    if ( i == 0 ) :    
        break
    else :
        a[i] = 1
    print(a)
