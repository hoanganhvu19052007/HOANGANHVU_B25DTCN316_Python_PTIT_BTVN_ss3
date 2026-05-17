a = []

n = int(input("Nhập số lượng phần tử: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

elif n == 1:
    print("Không có số lớn thứ 2")

else:
    for i in range(n):
        x = float(input(f"Nhập phần tử thứ {i + 1}: "))
        a.append(x)

    print(a)

    max1 = a[0]
    for x in a:
        if x > max1:
            max1 = x

    max2 = None
    for x in a:
        if x != max1:
            if max2 is None or x > max2:
                max2 = x

    if max2 is None:
        print("Không có số lớn thứ 2 (tất cả phần tử giống nhau)")
    else:
        print("Số lớn thứ 2 là:", max2)
