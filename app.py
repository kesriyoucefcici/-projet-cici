from wilayas import WILAYAS

# الهرم تاع المسؤولين
def afficher_hierarchie():
    print("=== منصة تسيير ومراقبة - 69 ولاية ===")
    print("👑 الرئيس: يشوف 69 ولاية كاملة")
    print("")
    print("الولايات:")
    for code, nom in WILAYAS:
        print(f"{code} - {nom}")
    print("")
    print("والي بوسعادة (68) -> يشوف غير بوسعادة")
    print("مير بوسعادة -> يشوف غير بلدية بوسعادة")
    print("النائب -> مراقبة فقط")

if _name_ == "_main_":
    afficher_hierarchie()
