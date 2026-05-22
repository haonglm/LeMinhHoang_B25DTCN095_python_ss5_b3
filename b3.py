while True:
    Number_classrooms = int(input("nhập số lượng phòng học cần kiểm tra: "))
    
    if Number_classrooms <= 0:
        print("Số lượng phòng học không hợp lệ")
        exit()
    else:
        break
    
for i in range(1, Number_classrooms + 1):
    Number_row = int(input(f"nhập số hàng ghế của phòng {i}: "))
    Number_seats = int(input("nhập số ghế trên mỗi hàng: "))

    if Number_row > 10 or Number_seats > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break
        
    if Number_row <= 0 or Number_seats <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue
        
    print(f"sơ đồ chỗ ngồi phòng {i}:")
    for row in range(Number_row):
        for seats in range(Number_seats):
            print("*", end = "")
        print()
print("kiểm tra thành công!!!")
