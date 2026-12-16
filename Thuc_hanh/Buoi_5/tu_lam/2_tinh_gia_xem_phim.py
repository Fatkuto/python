def tinh_gia_xem_phim(tuoi,gia_goc=80000):
    if tuoi<12:
        gia_ve=gia_goc*0.5
    elif tuoi>=60:
        gia_ve=gia_goc*0.7
    else:
        gia_ve=gia_goc
        print("Gia ve goc la:" +gia_goc)
        tuoi=int(input())
        gia_goc=int(input())
        print("Gia ve la:" +str(gia_ve))
    return gia_ve
# em làm sai rùi