room_count = int(input("Nhập số lượng phòng học: "))

# Kiểm tra số phòng
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:

    # Duyệt 
    for room in range(1, room_count + 1):

        print(f"\nPhòng {room}")

        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("Sơ đồ chỗ ngồi:")

        for row in range(row_count):
            print("*" * seat_count)