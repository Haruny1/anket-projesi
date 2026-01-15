print("ANKET SİSTEMİNE HOŞ GELDİN")

anket_katil = input("Ankete katılmak ister misin? (e/h): ")

evet = 0
hayir = 0

if anket_katil == "e":
    cevap1 = input("Kursumuzun süresinden memnun musunuz? (e/h): ")
    if cevap1 == "e":
        evet += 1
    elif cevap1 == "h":
        hayir += 1

    cevap2 = input("Hocaların anlatımı yeterli mi? (e/h): ")
    if cevap2 == "e":
        evet += 1
    elif cevap2 == "h":
        hayir += 1

    cevap3 = input("Bu kursu başkalarına önerir misiniz? (e/h): ")
    if cevap3 == "e":
        evet += 1
    elif cevap3 == "h":
        hayir += 1

    print("\nAnket Sonuçları")
    print("Evet:", evet)
    print("Hayır:", hayir)
else:
    print("Anket iptal edildi.")