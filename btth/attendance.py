def clock_in(attendance_book):
    print("\n--- CHẤM CÔNG VÀO ---")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    
    # Kiểm tra trùng mã
    if any(emp["id"] == emp_id for emp in attendance_book):
        print(f"Lỗi: Mã {emp_id} đã tồn tại!")
        return

    name = input("Nhập tên nhân viên: ")
    time_in = input("Nhập giờ vào (HH:MM): ")
    
    # Thêm dictionary mới với tuple (giờ vào, None)
    attendance_book.append({"id": emp_id, "name": name, "times": (time_in, None)})
    print(f"Thành công: Đã ghi nhận {emp_id} vào lúc {time_in}")

def clock_out(attendance_book):
    print("\n--- CHẤM CÔNG RA ---")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    
    for emp in attendance_book:
        if emp["id"] == emp_id:
            if emp["times"][1] is not None:
                print(f"Lỗi: {emp_id} đã chấm công ra rồi!")
                return
            
            time_out = input("Nhập giờ ra (HH:MM): ")
            # Xử lý Tuple: Tạo tuple mới để ghi đè (vì tuple cũ không sửa được)
            time_in = emp["times"][0]
            emp["times"] = (time_in, time_out)
            print(f"Thành công: {emp_id} đã ra lúc {time_out}")
            return
            
    print(f"Lỗi: Không tìm thấy mã {emp_id}")