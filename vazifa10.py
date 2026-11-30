
import json
import os

FAYL = "ombor.json"


def yuklash():
    if os.path.exists(FAYL):
        with open(FAYL, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def saqlash():
    with open(FAYL, "w", encoding="utf-8") as f:
        json.dump(ombor, f, ensure_ascii=False, indent=4)


def mahsulot_qoshish():
    nomi = input("Mahsulot nomi: ")
    narxi = float(input("Mahsulot narxi: "))
    soni = int(input("Mahsulot soni: "))

    if narxi < 0 or soni < 0:
        print("Narx va son manfiy bo'lishi mumkin emas!")
        return

    ombor.append({
        "nomi": nomi,
        "narxi": narxi,
        "soni": soni
    })

    saqlash()
    print("Mahsulot omborga qo'shildi!")


def hammasini_korish():
    if not ombor:
        print("Ombor bo'sh!")
        return

    print("\n--- OMBORDAGI MAHSULOTLAR ---")

    for i, mahsulot in enumerate(ombor, start=1):
        print(
            f"{i}. {mahsulot['nomi']} | "
            f"Narxi: {mahsulot['narxi']} so'm | "
            f"Soni: {mahsulot['soni']} dona"
        )


def sotish():
    hammasini_korish()

    nomi = input("\nSotiladigan mahsulot nomi: ")
    mahsulot = next(
        (m for m in ombor if m["nomi"].lower() == nomi.lower()),
        None
    )

    if mahsulot is None:
        print("Bunday mahsulot topilmadi!")
        return

    soni = int(input("Nechta sotiladi? "))

    if soni <= 0:
        print("Sotiladigan son 0 dan katta bo'lishi kerak!")
    elif soni > mahsulot["soni"]:
        print("Omborda buncha mahsulot yo'q!")
    else:
        mahsulot["soni"] -= soni
        saqlash()
        print("Mahsulot muvaffaqiyatli sotildi!")


ombor = yuklash()

while True:
    print("\n===== OMBOR HISOBI =====")
    print("1. Mahsulot qo'shish")
    print("2. Barcha mahsulotlarni ko'rish")
    print("3. Mahsulot sotish")
    print("0. Dasturni yopish")

    tanlov = input("Tanlovingiz: ")

    if tanlov == "1":
        mahsulot_qoshish()
    elif tanlov == "2":
        hammasini_korish()
    elif tanlov == "3":
        sotish()
    elif tanlov == "0":
        print("Dastur yopildi!")
        break
    else:
        print("Noto'g'ri tanlov!")
