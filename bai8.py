arr = []
n = 0

while True:
    print("\n================== MENU ===================")
    print("1. Nhập số phần tử và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố và tính tổng")
    print("6. Nhập vào một số và thống kê số lần xuất hiện")
    print("7. Thêm một phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("============================================")
    
    choice = input("Lựa chọn của bạn: ")

    if choice == '1':
        arr = []
        n = int(input("Nhập số phần tử: "))
        for i in range(n):
            x = int(input(f"Nhập phần tử thứ {i}: "))
            arr.append(x)

    elif choice == '2':
        print("Mảng hiện tại:", arr)

    elif choice == '3':
        tong = 0
        print("Các phần tử chẵn:", end=" ")
        for x in arr:
            if x % 2 == 0:
                print(x, end=" ")
                tong += x
        print("\nTổng các số chẵn =", tong)

    elif choice == '4':
        if len(arr) == 0:
            print("Mảng rỗng!")
        else:
            print("Giá trị lớn nhất:", max(arr))
            print("Giá trị nhỏ nhất:", min(arr))

    elif choice == '5':
        print("Các số nguyên tố:", end=" ")
        tong = 0
        for x in arr:
            if x > 1:
                is_prime = True
                for i in range(2, int(x**0.5) + 1):
                    if x % i == 0:
                        is_prime = False
                        break
                if is_prime:
                    print(x, end=" ")
                    tong += x
        print("\nTổng các số nguyên tố =", tong)

    elif choice == '6':
        num = int(input("Nhập số cần thống kê: "))
        count = 0
        for x in arr:
            if x == num:
                count += 1
        print(f"Số {num} xuất hiện {count} lần")

    elif choice == '7':
        value = int(input("Nhập giá trị cần thêm: "))
        pos = int(input(f"Nhập vị trí (0 -> {len(arr)}): "))
        if 0 <= pos <= len(arr):
            arr.insert(pos, value)
            print("Mảng sau khi thêm:", arr)
        else:
            print("Vị trí không hợp lệ!")

    elif choice == '8':
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ!")
