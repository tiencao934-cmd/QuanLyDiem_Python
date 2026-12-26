import sys
import os

# Thêm thư mục src vào đường dẫn để import được main.py
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))
from main import tinh_diem_tb, xep_loai

assert tinh_diem_tb(8, 7) == 7.5
assert tinh_diem_tb(9, 9) == 9.0
assert xep_loai(8.5) == "Gioi"
assert xep_loai(7.0) == "Kha"
assert xep_loai(5.5) == "Trung binh"
assert xep_loai(4.0) == "Yeu"

print("Tat ca cac phep kiem tra deu thanh cong!")
