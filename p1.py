print("Tek bir harf girerek kelime bul. \n Oyunda büyük küçük harf önemlidir, her şeyi küçük harf ile yazın.")

zorluk = input("Herhangi bir tuşa basarak oyuna başlayınız. Kolay mod için \"kolay\" zor mod için \"zor\" yazınız hile açmak için \"hile\" yazınız.\n")


ileri = 15
geri = 15

if zorluk == "kolay":
    ileri = ileri + 5
    geri = geri - 5
elif zorluk == "zor":
    ileri = ileri - 5
    geri = geri + 5
else:
    ileri = ileri + 0
    geri = geri + 0

giris = bool(zorluk)

if giris == False or True:

    def ilerle(hareket):
        global ileri, geri
        ileri = ileri - hareket
        geri = geri + hareket
    def gerile(hareket):
        global ileri, geri
        ileri = ileri + hareket
        geri = geri - hareket

    def ilergec():
        progress = ["Mağlubiyet"] + ["_"] * geri + ["Konum"] + ["_"] * ileri + ["Zafer"]
        print(*progress)

    setcik = {"hukuk", "adalet", "cehape", "kedi", "antalya", "manavgat", "side", "dana", "tavuk", "döner", "beyti", "pide", "lahmacun", "dürüm", "kebap", "güveç", "mantar", "drone", "acayip", "karides"  }

    roundx = 0

    while ileri != 0 and geri != 0:

        kelime = setcik.pop()
        if zorluk == "hile":
            print(kelime)
        roundx = roundx + 1

        print(f"{roundx}. kelime:")

        girdi = []

        for x in kelime:
            girdi.append("_")
        while "_" in girdi:
            print(*girdi)
            harf = input("Harf giriniz:")

            harfkontrol = 0
            for y in harf:
                harfkontrol = harfkontrol + 1
            if harfkontrol != 1:
                print("Eyvah! Hatalı girdi, tek harf giriniz")
                gerile(1)
                ilergec()
                continue

            if harf in kelime:
                sira = 0
                for x in kelime:
                    if x == harf:
                        girdi[sira] = harf
                    sira = sira + 1
                print("Süper!")
                ilerle(1)
                ilergec()
            else:
                print("Eyvah!")
                gerile(1)
                ilergec()
    if ileri == 0:
        print("\n")
        print(":) KAZANDIN")
    elif geri == 0:
        print("\n")
        print(":( KAYBETTİN")
    else:
        print("KOD HATASI")