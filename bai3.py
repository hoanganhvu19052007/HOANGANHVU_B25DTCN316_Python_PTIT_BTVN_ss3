number_list = []

n = int(input("Nhập số lượng phần tử: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    for i in range(n):
       number = float(input(f"Nhập phần tử thứ {i + 1}: "))
       number_list.append(number)

    total = 0 
    for x in number_list:
        if x < 0:
            total += 1

    print(number_list)
    print(f"Số lượng phần tử âm là: {total}")

    

    
    