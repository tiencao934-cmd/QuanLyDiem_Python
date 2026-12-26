import csv

def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2

def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"

if __name__ == "__main__":
    with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        danh_sach = []
        for dong in reader:
            ma = dong["ma_sv"]
            ten = dong["ho_ten"]
            diem1 = float(dong["diem_python"])
            diem2 = float(dong["diem_cSDL"])
            diem_tb = tinh_diem_tb(diem1, diem2)
            loai = xep_loai(diem_tb)
            sinh_vien = [ma, ten, diem_tb, loai]
            danh_sach.append(sinh_vien)

    print("Danh sach sinh vien:")
    for sv in danh_sach:
        print(sv[0], sv[1], round(sv[2], 2), sv[3])

    diem_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv[2] > diem_cao_nhat[2]:
            diem_cao_nhat = sv

    print("Sinh vien co diem cao nhat:")
    print(diem_cao_nhat[0], diem_cao_nhat[1], round(diem_cao_nhat[2], 2))
