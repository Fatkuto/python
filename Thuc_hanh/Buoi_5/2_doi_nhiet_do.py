def doi_C_sang_F(do_C):
    return do_C * 9/5 + 32
do_C = float(input())
do_F = doi_C_sang_F(do_C)
print(f"{do_F:.1F}")