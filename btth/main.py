from ui_display import display_records
from attendance import clock_in, clock_out
from time_calc import evaluate_flex_time

def main():
    attendance_book = [
        {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
        {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)},
        {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
    ]

    while True:
        print("\n==== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ====")
        print("1. Xem bảng chấm công")
        print("2. Chấm công Vào")
        print("3. Chấm công Ra")
        print("4. Đánh giá vi phạm")
        print("5. Thoát")
        print("="*45)
        
        choice = input("Chọn chức năng: ")
        
        if choice == "1":
            display_records(attendance_book)
        elif choice == "2":
            clock_in(attendance_book)
        elif choice == "3":
            clock_out(attendance_book)
        elif choice == "4":
            evaluate_flex_time(attendance_book)
        elif choice == "5":
            print("Kết thúc chương trình")
            break
        else:
            print("Vui lòng chọn từ 1 đến 5")

if __name__ == "__main__":
    main()