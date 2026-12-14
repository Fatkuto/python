so_thung=int(input("Số thùng: "))
so_vo=int(input("Số vỏ: "))
so_thung_day=so_vo//so_thung
so_le=so_vo%so_thung
print(so_thung_day,so_le)
if(so_le>0):
    print(True)
else:
    print(False)