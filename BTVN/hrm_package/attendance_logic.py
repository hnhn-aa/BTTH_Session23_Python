      
def clock_in(attendance_book):
    print("\n--- CHẤM CÔNG VÀO (CLOCK-IN) ---")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    
    # Kiểm tra trùng mã nhân viên
    for record in attendance_book:
        if record["id"] == emp_id:
            print(f"Lỗi: Mã nhân viên {emp_id} đã tồn tại trong hệ thống!")
            return
            
    name = input("Nhập tên nhân viên: ").strip()
    clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()
    
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (clock_in_time, None)
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {clock_in_time}!")


def clock_out(attendance_book):
    print("\n--- CHẤM CÔNG RA (CLOCK-OUT) ---")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    
    # Tìm kiếm nhân viên
    for record in attendance_book:
        if record["id"] == emp_id:
            # Kiểm tra xem đã chấm công vào chưa hoặc đã chấm công ra trước đó chưa
            if record["times"][1] is not None:
                print(f"Cảnh báo: Nhân viên {emp_id} đã chấm công ra trước đó rồi!")
                return
                
            clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()
            
            old_clock_in = record["times"][0]
            
            record["times"] = (old_clock_in, clock_out_time)
            
            print(f"Thành công: Nhân viên {emp_id} đã chấm công ra lúc {clock_out_time}!")
            return
            
    print(f"Lỗi: Không tìm thấy nhân viên có mã {emp_id}!")

    