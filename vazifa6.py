print("========== MAHALLIY DO'KON ==========")

narx1 = float(input("1-mahsulot narxi: "))
son1 = int(input("1-mahsulot soni: "))

narx2 = float(input("2-mahsulot narxi: "))
son2 = int(input("2-mahsulot soni: "))

narx3 = float(input("3-mahsulot narxi: "))
son3 = int(input("3-mahsulot soni: "))

jami = narx1 * son1 + narx2 * son2 + narx3 * son3

qqs = jami * 12 / 100

print("\n========== DO'KON CHEKI ==========")
print("1-mahsulot:", narx1 * son1, "so'm")
print("2-mahsulot:", narx2 * son2, "so'm")
print("3-mahsulot:", narx3 * son3, "so'm")
print("----------------------------------")
print("Jami summa:", jami, "so'm")
print("QQS (12%):", qqs, "so'm")
print("==================================")
print("Xaridingiz uchun rahmat!")