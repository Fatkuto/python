is_member_str = input().strip()
is_paid_str = input().strip()
is_admin_str = input().strip()

valid_values = {"True", "False"}

if is_member_str not in valid_values or is_paid_str not in valid_values or is_admin_str not in valid_values:
    print("Dữ liệu không hợp lệ")
else:
    is_member = (is_member_str == "True")
    is_paid = (is_paid_str == "True")
    is_admin = (is_admin_str == "True")

    if (is_member and is_paid) or is_admin:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")