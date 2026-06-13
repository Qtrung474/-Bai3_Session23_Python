"""
PHÂN TÍCH GIẢI PHÁP (ARCHITECTURE & CODE REVIEW)

1. Sơ đồ cấu trúc cây thư mục (Folder Tree):
   rikkei_aviation/
   |-- main.py
   |-- core/
   |   |-- __init__.py
   |   |-- logistics.py
   |   |-- manager.py
   |-- utils/
       |-- __init__.py
       |-- time_helper.py
       |-- file_helper.py

2. Tại sao nên hạn chế sử dụng 'from math import *'?
   - Gây ô nhiễm không gian tên (Namespace Pollution): Tải toàn bộ hàm, biến của thư viện vào bộ nhớ, gây khó khăn trong việc xác định nguồn gốc hàm.
   - Xung đột tên (Name Collision): Có thể ghi đè lên các hàm hoặc biến tự định nghĩa (ví dụ hàm ceil tự viết sẽ bị ghi đè), dẫn đến lỗi logic hoặc sập hệ thống.
   - Giải pháp: Nên sử dụng 'import math' hoặc import đích danh 'from math import ceil'.
"""

from core.logistics import display_schedule
from core.manager import add_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_folder

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Nhập lựa chọn của bạn: ")
        
        try:
            choice_int = int(choice)
            if choice_int < 1 or choice_int > 5:
                raise ValueError
        except ValueError:
            print("Lỗi: Vui lòng nhập lại từ 1-5!")
            continue
            
        if choice_int == 1:
            display_schedule(flights)
        elif choice_int == 2:
            add_flight(flights)
        elif choice_int == 3:
            calculate_eta(flights)
        elif choice_int == 4:
            create_folder()
        elif choice_int == 5:
            print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
            break

if __name__ == "__main__":
    main()