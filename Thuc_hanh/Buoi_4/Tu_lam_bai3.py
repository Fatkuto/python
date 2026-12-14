try:
    year = int(input())
    if year < 1:
        print("Năm không hợp lệ")
    elif (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print("Năm nhuận")
    else:
        print("Không nhuận")
except ValueError:
    print("Cần nhập số nguyên")