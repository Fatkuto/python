def tong_hieu(a,b):
    """Tra ve tong va hieu cua a,b theo thu tu."""
    return a+b,a-b
a=int(input())
b=int(input())
tong,hieu=tong_hieu(a,b)
print(tong)
print(hieu)