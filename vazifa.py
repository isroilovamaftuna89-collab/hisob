summa = int(input("Buyurtma summasini kiriting: "))
masofa = float(input("Masofani kiriting (km): "))

if masofa < 0:
    print("Masofa noto'g'ri")
elif summa >= 200000:
    print("Yetkazib berish bepul")
elif masofa <= 5:
    print("Yetkazib berish narxi: 10000 so'm")
else:
    print("Yetkazib berish narxi: 20000 so'm")