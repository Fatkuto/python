try:
    age = int(input())
    if age < 0:
        print("Tuổi không hợp lệ")
    else:
        print(f"Chào bạn, bạn {age} tuổi!")
except ValueError:
    print("Cần nhập số nguyên")