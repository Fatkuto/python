diem = float(input())
if not(0 <= diem <= 100):
    print("Diem ko hop le")
elif diem >= 90:
    print("Xuat sac")
elif diem >= 80:
    print("Gioi")
elif diem >= 70:
    print("Kha")
elif diem >= 50:
    print("Trung binh")
else:
    print("kem")
