def display_records(attendance_book):
    print("\n" + "="*60)
    print(f"{'Mã NV':<7} | {'Tên Nhân Viên':<20} | {'Giờ Vào':<8} | {'Giờ Ra':<15}")
    print("-" * 60)
    
    for emp in attendance_book:
        clock_in = emp["times"][0]
        clock_out = emp["times"][1] if emp["times"][1] is not None else "[Đang làm việc]"
        print(f"{emp['id']:<7} | {emp['name']:<20} | {clock_in:<8} | {clock_out:<15}")
    
    print("="*60)