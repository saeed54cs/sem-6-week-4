def check_perfect_number(n):
    s = 0
    for i in range(1, n):
        if n % i == 0:
            s += i

    if s == n:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


num = int(input("Enter a number: "))
check_perfect_number(num)
