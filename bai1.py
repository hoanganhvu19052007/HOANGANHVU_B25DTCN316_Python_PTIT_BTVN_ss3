a = [] 

n = int(input("Nhập số lượng phần tử: "))

for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    a.append(x)

number_list = []

for i in a:
    if i > 10:
        number_list.append(i)

if len(number_list) > 0:
    for i in number_list:
        print(i)
else:
    print("Không có phần tử nào lớn hơn 10")
