def txn_sum(string):
    s=0
    for  i in str(string):
        s+=int(i)
    return s

st = input("Enter an string : ")
print(txn_sum(st))
