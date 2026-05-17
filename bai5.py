n = int(input("Nhập vào để kiểm tra ký tự số: "))
number_list = []

if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

else:
    for i in range(n):
        number_list.append(input(f"Nhập phần tử thứ {i + 1}: "))

    print(number_list)

    total = 0
    found = False

    for x in number_list:
        if x.lstrip('-').isdigit():
            total += int(x)
            found = True

    if found:
        print(total)
    else:
        print("Không có phần tử nào là số")
