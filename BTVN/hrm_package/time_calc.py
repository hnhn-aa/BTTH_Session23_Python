      
from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n" + "="*15 + " KẾT QUẢ ĐÁNH GIÁ VI PHẠM " + "="*15)
    
    limit_in_str = "10:00"
    limit_in_time = datetime.strptime(limit_in_str, "%H:%M")
    
    has_checked = False
    
    for record in attendance_book:
        emp_id = record["id"]
        name = record["name"]
        clock_in_str, clock_out_str = record["times"]
        
        if clock_in_str and clock_out_str:
            has_checked = True
            
            try:
                time_in = datetime.strptime(clock_in_str, "%H:%M")
                time_out = datetime.strptime(clock_out_str, "%H:%M")
            except ValueError:
                print(f"{emp_id} - {name} | Lỗi: Dữ liệu giờ giấc không hợp lệ (Vào: '{clock_in_str}', Ra: '{clock_out_str}'). Phải có dạng HH:MM!")
                continue
            
            # 1. Kiểm tra đi muộn quá 90 phút (sau 10:00)
            if time_in > limit_in_time:
                print(f"{emp_id} - {name} | Vi phạm: Đến muộn quá 90 phút (Vào lúc: {clock_in_str}).")
            else:
                # 2. Tính tổng thời gian làm việc
                work_duration = time_out - time_in
                total_seconds = work_duration.total_seconds()
                total_hours = total_seconds / 3600
                
                if total_hours < 9:
                    print(f"{emp_id} - {name} | Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Làm được: {total_hours:.1f}h).")
                else:
                    print(f"{emp_id} - {name} | Hợp lệ: Hoàn thành ca làm việc ({total_hours:.1f}h).")
                    
        elif clock_in_str and not clock_out_str:
            has_checked = True
            print(f"{emp_id} - {name} | Bỏ qua: Nhân viên đang trong ca làm việc (Chưa có giờ ra).")
            
    if not has_checked:
        print("Không có dữ liệu nhân viên nào để đánh giá.")
        
    print("=" * 56)

    