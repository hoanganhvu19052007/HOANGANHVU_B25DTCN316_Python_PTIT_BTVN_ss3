a = [] 

n = int(input("Nhập số lượng phần tử: "))

if n == 0:
    print("Không có số lớn nhất")
else:
    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i + 1}: "))
        a.append(x)

    max_value = a[0]
    max_index = 0

    for i in range(1, n):
        if a[i] > max_value:
            max_value = a[i]
            max_index = i

    print("Số lớn nhất:", max_value)
    print("Vị trí:", max_index)
