def tinh_diem_trung_binh(diem_1,diem_2,diem_3):
    return (diem_1+diem_2+diem_3)/3
def du_dieu_kien(diem_1,diem_2,diem_3):
    diem_tb=tinh_diem_trung_binh(diem_1,diem_2,diem_3)>=3
    return diem_tb>=5 and diem_1>=3 and diem_2>=3 and diem_3>=3
d1=float(input())
d2=float(input())
d3=float(input())
diem_tb=tinh_diem_trung_binh(d1,d2,d3)
print(f"diem trung binh la:{diem_tb:.2f}")
if du_dieu_kien(d1,d2,d3):
    print("Dat")
else:
    print("Khong Dat")
