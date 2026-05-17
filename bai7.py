arr = []

n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Không phải dãy số fibonacci")

else:

    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(x)

    print(arr)

    if n == 1:
        print("Không phải dãy số fibonacci")
    else:
        is_fibo = True

        if arr[0] != 0 or arr[1] != 1:
            is_fibo = False
        else:
            for i in range(2, n):
                if arr[i] != arr[i-1] + arr[i-2]:
                    is_fibo = False
                    break
        if is_fibo:
            print("Là dãy số fibonacci")
        else:
            print("Không phải dãy số fibonacci")
