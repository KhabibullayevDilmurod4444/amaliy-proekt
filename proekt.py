mahsulotlar = {
                    "Coca-Cola"     :   25,
                    "Fuse-tea"      :   20,
                    "Olma"          :   15,
                    "Nok"           :   10,
                    "Alpen Gold"    :   35,
                    "Snickers"      :   5,
              }



while True:
    market = f"""
            1) Coca-cola    {mahsulotlar["Coca-Cola"]}
            2) Fuse-tea     {mahsulotlar["Fuse-tea"]}
            3) Olma         {mahsulotlar["Olma"]}
            4) Nok          {mahsulotlar["Nok"]}
            5) Alpen Gold   {mahsulotlar["Alpen Gold"]}
            6) Snickers     {mahsulotlar["Snickers"]}
    """
    print(market)
    tanlash = int(input("Menyulardan birini tanlang: "))
    if tanlash == 1:
        miqdor = int(input("Miqdorni kiriting:"))
        if miqdor > 0:
            if mahsulotlar["Coca-Cola"] >= miqdor:
                mahsulotlar["Coca-Cola"] -= miqdor
                print("""           SOTILDI!""")
            else:
                print("Bu mahsulot yetarli emas!")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif tanlash == 2:
        miqdor = int(input("Miqdorni kiriting:"))
        if miqdor > 0:
            if mahsulotlar["Fuse-tea"] >= miqdor:
                mahsulotlar["Fuse-tea"] -= miqdor
                print("""           SOTILDI!""")
            else:
                print("Bu mahsulot yetarli emas!")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif tanlash == 3:
        miqdor = float(input("Miqdorni kiriting:"))
        if miqdor > 0:
            if mahsulotlar["Olma"] >= miqdor:
                mahsulotlar["Olma"] -= miqdor
                print("""           SOTILDI!""")
            else:
                print("Bu mahsulot yetarli emas!")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif tanlash == 4:
        miqdor = float(input("Miqdorni kiriting:"))
        if miqdor > 0:
            if mahsulotlar["Nok"] >= miqdor:
                mahsulotlar["Nok"] -= miqdor
                print("""           SOTILDI!""")
            else:
                print("Bu mahsulot yetarli emas!")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif tanlash == 5:
        miqdor = int(input("Miqdorni kiriting:"))
        if miqdor > 0:
            if mahsulotlar["Alpen Gold"] >= miqdor:
                mahsulotlar["Alpen Gold"] -= miqdor
                print("""           SOTILDI!""")
            else:
                print("Bu mahsulot yetarli emas!")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    elif tanlash == 6:
        miqdor = int(input("Miqdorni kiriting:"))
        if miqdor > 0:
            if mahsulotlar["Snickers"] >= miqdor:
                mahsulotlar["Snickers"] -= miqdor
                print("""           SOTILDI!""")
            else:
                print("Bu mahsulot yetarli emas!")
        else:
            print("Miqdorni 0 dan katta son qilib kiriting!")
    else:
        print("Bunday mahsulot bizda yoq!")