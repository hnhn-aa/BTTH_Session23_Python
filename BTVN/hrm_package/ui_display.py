      
from tabulate import tabulate

def display_records(attendance_book):
    print("\n" + "="*20 + " BẢNG CHẤM CÔNG VÀO / RA " + "="*20)
    
    table_data = []
    for record in attendance_book:
        clock_in = record["times"][0]
        clock_out = record["times"][1] if record["times"][1] is not None else "[Đang làm việc]"
        
        table_data.append([
            record["id"],
            record["name"],
            clock_in,
            clock_out
        ])
        
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    
    print(tabulate(table_data, headers=headers, tablefmt="grid", stralign="center"))
    print("=" * 65)

    