def phan_tich_lo_hang(tong_so,so_loi):
    so_dat=tong_so-so_loi
    ti_le_loi=so_loi/tong_so*100
    dat_yeu_cau=ti_le_loi<=5
    return so_dat,ti_le_loi,dat_yeu_cau
tong_so=int(input())
so_loi=int(input())
so_dat,ti_le_loi,dat_yeu_cau=phan_tich_lo_hang(tong_so,so_loi)
print(f"{ti_le_loi:.2f}%")
if dat_yeu_cau:
    print("Dat yeu cau")
else:
    print("Khong dat yeu cau")
