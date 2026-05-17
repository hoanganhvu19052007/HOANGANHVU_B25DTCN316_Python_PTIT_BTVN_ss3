import datetime
n = int(input("Nhập vào để kiểm tra ký tự số: "))
number_list = []
if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    for i in range(n):
        number_list.append(input(f"Nhập phần tử thứ {i + 1}: "))
    digit_list = []
    for i in number_list:
        if i.isdigit():
            digit_list.append(i)
    
    if len(digit_list) > 0:
        for d in digit_list:
            print(d)
    else:
        print("Không có ký tự số")