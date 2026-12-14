try:
    age = int(input())
    if age < 0:
        print("Tuổi không hợp lệ")
    elif age >= 18:
        print("Trưởng thành")
    else:
        print("Chưa trưởng thành")
except ValueError:
    print("Cần nhập số nguyên")