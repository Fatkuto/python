try:
    a = float(input())
    b = float(input())
    c = float(input())

    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        print("Không hợp lệ")
    else:
        is_equilateral = (abs(a - b) < 1e-9) and (abs(b - c) < 1e-9)
        is_isosceles = (abs(a - b) < 1e-9) or (abs(b - c) < 1e-9) or (abs(a - c) < 1e-9)
        is_right = (
            abs(a**2 + b**2 - c**2) < 0.0001
            or abs(a**2 + c**2 - b**2) < 0.0001
            or abs(b**2 + c**2 - a**2) < 0.0001
        )

        if is_equilateral:
            print("Đều")
        elif is_right and is_isosceles:
            print("Vuông cân")
        elif is_right:
            print("Vuông")
        elif is_isosceles:
            print("Cân")
        else:
            print("Thường")
except ValueError:
    print("Cần nhập số")