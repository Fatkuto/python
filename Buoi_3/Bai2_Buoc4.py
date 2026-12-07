nam = int(input())
nhuan=(nam%400==0)or(nam % 4 == 0 and nam % 100 != 0)
if nhuan:
    print("nam nhuan")
else:
    print("nam ko nhuan")
    