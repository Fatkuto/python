import random
def may():
    return random.choice(["keo", "bua", "bao"])
def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "hoa"
    elif (
        (nguoi == "keo" and may == "bao")
        or (nguoi == "bao" and may == "bua")
        or (nguoi == "bua" and may == "keo")
    ):
        return "thang"
    else:
        return "thua"
nguoi = input().strip()
if nguoi not in ("keo", "bua", "bao"):
    print("Ko hop le")
else:
    may = may()
    print(f"may: {may}")
    print(xac_dinh_ket_qua(nguoi, may))