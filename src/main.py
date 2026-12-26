import csv

def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2

def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"

def doc_du_lieu(duong_dan):
    danh_sach = []
    try:
        with open(duong_dan, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for dong in reader:
                try:
                    ma_sv = dong["ma_sv"]
                    ho_ten = dong["ho_ten"]
                    diem_python = float(dong["diem_python"])
                    diem_csdl = float(dong["diem_cSDL"])
                    if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                        print(f"Diem khong hop le cho sinh vien {ma_sv}")
                        continue
                    diem_tb = tinh_diem_trung_binh(diem_python, diem_csdl)
                    loai = xep_loai(diem_tb)
                    danh_sach.append({
                        "ma_sv": ma_sv,
                        "ho_ten": ho_ten,
                        "diem_python": diem_python,
                        "diem_csdl": diem_csdl,
                        "diem_tb": diem_tb,
                        "xep_loai": loai
                    })
                except ValueError:
                    print(f"Du lieu diem loi o dong: {dong}")
    except FileNotFoundError:
        print(f"Khong tim thay tep du lieu: {duong_dan}")
    return danh_sach

def main():
    duong_dan = "data/sinhvien.csv"
    danh_sach = doc_du_lieu(duong_dan)
    if not danh_sach:
        return

    print("DANH SACH SINH VIEN:")
    for sv in danh_sach:
        print(f"{sv['ma_sv']} | {sv['ho_ten']} | Python: {sv['diem_python']} | CSDL: {sv['diem_csdl']} | TB: {round(sv['diem_tb'], 2)} | {sv['xep_loai']}")

    sv_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv["diem_tb"] > sv_cao_nhat["diem_tb"]:
            sv_cao_nhat = sv

    print(f"Tong so sinh vien: {len(danh_sach)}")
    print(f"Diem trung binh cao nhat: {round(sv_cao_nhat['diem_tb'], 2)}")
    print(f"Sinh vien dat ket qua cao nhat: {sv_cao_nhat['ma_sv']} - {sv_cao_nhat['ho_ten']}")

if __name__ == "__main__":
    main()
