def main():
    n = int(input("Enter the value of n: "))
    patterns = [
        pattern1, 
        pattern2, 
        pattern3, 
        pattern4, 
        pattern5, 
        pattern6, 
        pattern7,
        pattern8, 
        pattern10, 
        pattern11, 
        pattern12, 
        pattern13,
        pattern14,
        pattern15,
        pattern16,
        pattern17,
        pattern18,
        pattern19,
        pattern20,
        pattern21,
        pattern22
    ]

    for pattern in patterns:
        pattern(n)

def pattern1(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print("*", end="")
        print()

def pattern2(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print("*", end="")
        print()

def pattern3(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()

def pattern4(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(i, end="")
        print()

def pattern5(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            print("*", end="")
        print()

def pattern6(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            print(j, end="")
        print()

def pattern7(n):
    for i in range(1, n + 1):
        for j in range(1, (n - i) + 1):
            print(" ", end="")
        for k in range(1, 2 * i):
            print("*", end="")
        for l in range(1, (n - i) + 1):
            print(" ", end="")
        print()

def pattern8(n):
    for i in range(n, 0, -1):
        for j in range(1, (n - i) + 1):
            print(" ", end="")
        for k in range(1, 2 * i):
            print("*", end="")
        for l in range(1, (n - i) + 1):
            print(" ", end="")
        print()

def pattern10(n):
    for i in range(1, n * 2):
        if i <= n:
            for j in range(i):
                print("*", end="")
        else:
            for z in range(1, (n * 2 - i) + 1):
                print("*", end="")

        print()

def pattern11(n):
    for i in range(1, n + 1):
        if i % 2 != 0:
            pv = 1
        else:
            pv = 0
        for j in range(1, i + 1): 
            print(pv, end="")
            pv ^=1
        print()

def pattern12(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        for k in range(1, ((n - i) * 2 ) + 1):
            print(" ", end="")
        for l in range(i, 0, -1):
            print(l, end="")
        print()

def pattern13(n):
    pv = 1
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(pv, end=" ")
            pv += 1
        print()  

def pattern14(n):
    for i in range(1, n + 1):
        pv = "A"
        for j in range(1, i + 1):
            print(pv, end=" ")
            pv = chr(ord(pv) + 1)
        print()

def pattern15(n):
    for i in range(n, 0, -1):
        pv = "A"
        for j in range(i):
            print(pv, end=" ")
            pv = chr(ord(pv) + 1)
        print()

def pattern16(n):
    pv = "A"
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(pv, end=" ")
        pv = chr(ord(pv) + 1)
        print()

def pattern17(n):
    for i in range(1, n + 1):
        pv = "A"
        for j in range(1, n - i + 1):
            print(" ", end="")
        for k in range(1, 2 * i):
            print(pv, end="")
            if k < i:
                pv = chr(ord(pv) + 1)
            else:
                pv = chr(ord(pv) - 1)
        for l in range(1, n - i + 1):
            print(" ", end="")
        print()

def pattern18(n):
    for i in range(1, n + 1):
        pv = chr(ord("A") + n - i)
        for j in range(1, i + 1):
            print(pv, end="")
            pv = chr(ord(pv) + 1)
        print()
    print()

def pattern19(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            print("*", end="")
        for k in range(1, 2 * (n - i) + 1):
            print(" ", end="")
        for l in range(1, i + 1):
            print("*", end="")
        print()

    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print("*", end="")
        for k in range(1, 2 * (n - i) + 1):
            print(" ", end='')
        for k in range(1, i + 1):
            print("*", end="")
        print()
    
def pattern20(n):
    spaces = n * 2 - 2
    for i in range(1, n * 2):
        rowChange = i if i <= n else n * 2 - i
        for j in range(1, rowChange + 1):
            print("*", end="")
        for k in range(1, spaces + 1):
            print(" ", end="")
        for l in range(1, rowChange + 1):
            print("*", end="")
        if i < n:
            spaces -= 2
        elif i >= n:
            spaces += 2
        print()
    print()

def pattern21(n):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i == 1 or i == n or j == 1 or j == n:
                print("*", end="")
            else:
                print(" ", end="")
        print()

def pattern22(n):
    for i in range(2 * n - 1):
        for j in range(2 * n - 1):
            top = i
            left = j
            bottom = 2 * n - 2 - i
            right = 2 * n - 2 - j
            print(n - min(min(top, bottom), min(left, right)), end="")
        print()


main()