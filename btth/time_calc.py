from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM (FLEX-TIME) ---")
    fmt = "%H:%M"
    limit_time = datetime.strptime("10:00", fmt)
    
    for emp in attendance_book:
        t_in_str, t_out_str = emp["times"]
        
        # Chỉ đánh giá những người đã chấm công ra
        if t_out_str is None:
            continue
            
        t_in = datetime.strptime(t_in_str, fmt)
        t_out = datetime.strptime(t_out_str, fmt)
        
        # 1. Kiểm tra mốc 10:00 (vượt quá 90 phút muộn)
        if t_in > limit_time:
            print(f"{emp['id']} - Vi phạm: Đến muộn quá 90 phút (> 10:00).")
        else:
            # 2. Kiểm tra tổng thời gian làm việc (Giờ ra - Giờ vào)
            duration = t_out - t_in
            total_hours = duration.total_seconds() / 3600
            
            if total_hours < 9:
                print(f"{emp['id']} - Vi phạm: Về sớm ({total_hours:.1f}h/9h).")
            else:
                print(f"{emp['id']} - Hợp lệ: Đã làm {total_hours:.1f}h.")