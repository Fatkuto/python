try:
    score = float(input())
    if score < 0 or score > 100:
        print("Điểm không hợp lệ")
    elif score >= 90:
        print("Xuất sắc")
    elif score >= 80:
        print("Giỏi")
    elif score >= 70:
        print("Khá")
    elif score >= 50:
        print("Trung bình")
    else:
        print("Yếu")
except ValueError:
    print("Cần nhập số")