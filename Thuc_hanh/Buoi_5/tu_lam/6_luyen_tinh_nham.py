import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    return a, b, a + b
def Cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    return 0
a, b, dap_an = tao_cau_hoi()
print(f"Tính: {a} + {b} = ?")
tra_loi = int(input())
diem = Cau_tra_loi(tra_loi, dap_an)
if diem > 0:
    print("Dung")
else:
    print(f"Sai,Dap an la {dap_an}.")
print(f"Diem: {diem}")