import random

print(" Oyunun amacı A K P rakamlarını sırası ile dikine ya da yatay, tersine ya da düz bir şekilde yazmak; aynanda Turuncu (T) Beyaz (B) Mavi (M) renklerini de benzer şekilde yazarak puan kazanmayı hedeflemektir. \n Hem harfleri hem renkleri denk getirmek ekstradan puan sağlar. \n Oyuncu kendi sırasındayken a satır sütun harf renk formatında yazmalıdır, örn:a13AT; tablonun 1. satırının 3. sütünuna Turuncu rengine A harfini yazar")
print("")
zorluk0 = input("Zorluk girmek için 'Kolay', 'Orta', 'Zor' girin: ").lower()
if zorluk0 == "kolay":
    zorluk = 27
elif zorluk0 == "orta":
    zorluk = 54
elif zorluk0 == "zor":
    zorluk = 81

def tablo():
    print(f'''
    *  *  *  *  *  *  *
    *  {aij[0][0]}  |  {aij[0][1]}  |  {aij[0][2]}  *
    *  -  :  -  :  -  *
    *  {aij[1][0]}  |  {aij[1][1]}  |  {aij[1][2]}  *
    *  -  :  -  :  -  *
    *  {aij[2][0]}  |  {aij[2][1]}  |  {aij[2][2]}  *
    *  *  *  *  *  *  *
    ''')

aij = [
    ["o", "o", "o"],
    ["o", "o", "o"],
    ["o", "o", "o"]
]
bij = [
    ["o", "o", "o"],
    ["o", "o", "o"],
    ["o", "o", "o"]
]
b = "b"
a = "a"
A, K, P = "A", "K", "P"
T, B, M = "T", "B", "M"
AT, AB, AM = "\033[33mA\033[0m", "A", "\033[34mA\033[0m"
KT, KB, KM = "\033[33mK\033[0m", "K", "\033[34mK\033[0m"
PT, PB, PM = "\033[33mP\033[0m", "P", "\033[34mP\033[0m"
aiAT, aiAB, aiAM = "\033[33mA\033[0m", "A", "\033[34mA\033[0m"
aiKT, aiKB, aiKM = "\033[33mK\033[0m", "K", "\033[34mK\033[0m"
aiPT, aiPB, aiPM = "\033[33mP\033[0m", "P", "\033[34mP\033[0m"
tablo()
i, j, aihrc, aihrd = "", "", "", ""
toplamskor = 0
toplamaiskor = 0

tur = True

while "o" in aij[0] or "o" in aij[1] or "o" in aij[2]:
    if tur:
        while True:
            girdi = input("Girdi: ")
            if len(girdi) == 5:
                matrisa = girdi[0].lower()
                satir = girdi[1]
                sutun = girdi[2]
                harf = girdi[3].upper()
                renk = girdi[4].upper()
                if harf != A and harf != K and harf != P:
                    print("Hatalı girdi!")
                elif renk != T and renk != B and renk != M:
                    print("Hatalı girdi!")
                elif matrisa != a:
                    print("Hatalı girdi!")
                elif satir != "1" and satir != "2" and satir != "3":
                    print("Hatalı girdi!")
                elif sutun != "1" and sutun != "2" and sutun != "3":
                    print("Hatalı girdi!")
                elif aij[int(girdi[1]) - 1][int(girdi[2]) - 1] != "o":
                    print("Hatalı girdi! Kare Dolu.")
                else:
                    satir = int(satir) - 1
                    sutun = int(sutun) - 1
                    break
            else:
                print("Hatalı girdi!")

        # yesil = "\033[32m"
        turuncu = "\033[33m"
        mavi = "\033[34m"

        hr = ""
        if harf == A:
            if renk == T:
                hr = AT
            elif renk == M:
                hr = AM
            else:
                hr = AB
        if harf == K:
            if renk == T:
                hr = KT
            elif renk == M:
                hr = KM
            else:
                hr = KB
        if harf == P:
            if renk == T:
                hr = PT
            elif renk == M:
                hr = PM
            else:
                hr = PB

        i = satir
        j = sutun
        aij[i][j] = hr
        bij[i][j] = hr
        skor = 0

        if (aij[i][0] == AT or aij[i][0] == AB or aij[i][0] == AM) and (
                aij[i][1] == KT or aij[i][1] == KB or aij[i][1] == KM) and (
                aij[i][2] == PT or aij[i][2] == PB or aij[i][2] == PM):
            skor += 10
        elif (aij[0][j] == AT or aij[0][j] == AB or aij[0][j] == AM) and (
                aij[1][j] == KT or aij[1][j] == KB or aij[1][j] == KM) and (
                aij[2][j] == PT or aij[2][j] == PB or aij[2][j] == PM):
            skor += 10
        elif (aij[i][2] == AT or aij[i][2] == AB or aij[i][2] == AM) and (
                aij[i][1] == KT or aij[i][1] == KB or aij[i][1] == KM) and (
                aij[i][0] == PT or aij[i][0] == PB or aij[i][0] == PM):
            skor += 10
        elif (aij[2][j] == AT or aij[2][j] == AB or aij[2][j] == AM) and (
                aij[1][j] == KT or aij[1][j] == KB or aij[1][j] == KM) and (
                aij[0][j] == PT or aij[0][j] == PB or aij[0][j] == PM):
            skor += 10

        if (aij[i][0] == AT or aij[i][0] == KT or aij[i][0] == PT) and (
                aij[i][1] == AB or aij[i][1] == KB or aij[i][1] == PB) and (
                aij[i][2] == AM or aij[i][2] == KM or aij[i][2] == PM):
            skor += 10
        elif (aij[0][j] == AT or aij[0][j] == KT or aij[0][j] == PT) and (
                aij[1][j] == AB or aij[1][j] == KB or aij[1][j] == PB) and (
                aij[2][j] == AM or aij[2][j] == KM or aij[2][j] == PM):
            skor += 10
        elif (aij[i][2] == AT or aij[i][2] == KT or aij[i][2] == PT) and (
                aij[i][1] == AB or aij[i][1] == KB or aij[i][1] == PB) and (
                aij[i][0] == AM or aij[i][0] == KM or aij[i][0] == PM):
            skor += 10
        elif (aij[2][j] == AT or aij[2][j] == KT or aij[2][j] == PT) and (
                aij[1][j] == AB or aij[1][j] == KB or aij[1][j] == PB) and (
                aij[0][j] == AM or aij[0][j] == KM or aij[0][j] == PM):
            skor += 10

        tablo()
        toplamskor = skor + toplamskor
        print(f"Oyuncu skor: {toplamskor}")
        print(f"AI skor: {toplamaiskor}")
        tur = not tur

    else:
        print("tst")
        zorluk = 7200
        ucc = 3
        aiyirmi, aiyirmii, aiyirmij = "", "", ""
        aiskord = 1
        aiskoron = 0
        aiskoryirmi = 0
        for n in range(0, zorluk):
            ilkharf, ikinciharf, ucuncuharf = "", "", ""
            ilki, ilkj, ikincii, ikincij, ucuncui, ucuncuj = 0, 0, 0, 0, 0, 0
            for m in range(0, ucc):
                while True:
                    zar0 = random.randint(0, 2)
                    zar1 = random.randint(0, 2)
                    zar2 = random.randint(0, 2)
                    zar3 = random.randint(0, 2)
                    testc = b

                    harflib = ("A", "K", "P")
                    renklib = ("T", "B", "M")

                    aigirdi = f"{testc}{zar0}{zar1}{harflib[zar2]}{renklib[zar3]}"
                    # print(aigirdi)
                    aimatrisa = aigirdi[0]
                    aisatir = aigirdi[1]
                    aisutun = aigirdi[2]
                    aiharf = aigirdi[3]
                    airenk = aigirdi[4]
                    aisatir = int(aisatir)
                    aisutun = int(aisutun)
                    if aij[aisatir][aisutun] == "o":
                        break

                turuncu = "\033[33m"
                mavi = "\033[34m"

                aihr = ""
                aihrd = ""
                if aiharf == A:
                    if airenk == T:
                        aihr = aiAT
                    elif airenk == M:
                        aihr = aiAM
                    else:
                        aihr = aiAB
                elif aiharf == K:
                    if airenk == T:
                        aihr = aiKT
                    elif airenk == M:
                        aihr = aiKM
                    else:
                        aihr = aiKB
                elif aiharf == P:
                    if airenk == T:
                        aihr = aiPT
                    elif airenk == M:
                        aihr = aiPM
                    else:
                        aihr = aiPB

                i = aisatir
                j = aisutun
                bij[i][j] = aihr

                if m == 0:
                    ilkharf = aihr
                    ilki = i
                    ilkj = j
                elif m == 1:
                    ikinciharf = aihr
                    ikincii = i
                    ikincij = j
                elif m == 2:
                    ucuncuharf = aihr
                    ucuncui = i
                    ucuncuj = j

                aiskor = 0

                if (bij[i][0] == AT or bij[i][0] == AB or bij[i][0] == AM) and (
                        bij[i][1] == KT or bij[i][1] == KB or bij[i][1] == KM) and (
                        bij[i][2] == PT or bij[i][2] == PB or bij[i][2] == PM):
                    aiskor += 10
                elif (bij[0][j] == AT or bij[0][j] == AB or bij[0][j] == AM) and (
                        bij[1][j] == KT or bij[1][j] == KB or bij[1][j] == KM) and (
                        bij[2][j] == PT or bij[2][j] == PB or bij[2][j] == PM):
                    aiskor += 10
                elif (bij[i][2] == AT or bij[i][2] == AB or bij[i][2] == AM) and (
                        bij[i][1] == KT or bij[i][1] == KB or bij[i][1] == KM) and (
                        bij[i][0] == PT or bij[i][0] == PB or bij[i][0] == PM):
                    aiskor += 10
                elif (bij[2][j] == AT or bij[2][j] == AB or bij[2][j] == AM) and (
                        bij[1][j] == KT or bij[1][j] == KB or bij[1][j] == KM) and (
                        bij[0][j] == PT or bij[0][j] == PB or bij[0][j] == PM):
                    aiskor += 10

                if (bij[i][0] == AT or bij[i][0] == KT or bij[i][0] == PT) and (
                        bij[i][1] == AB or bij[i][1] == KB or bij[i][1] == PB) and (
                        bij[i][2] == AM or bij[i][2] == KM or bij[i][2] == PM):
                    aiskor += 10
                elif (bij[0][j] == AT or bij[0][j] == KT or bij[0][j] == PT) and (
                        bij[1][j] == AB or bij[1][j] == KB or bij[1][j] == PB) and (
                        bij[2][j] == AM or bij[2][j] == KM or bij[2][j] == PM):
                    aiskor += 10
                elif (bij[i][2] == AT or bij[i][2] == KT or bij[i][2] == PT) and (
                        bij[i][1] == AB or bij[i][1] == KB or bij[i][1] == PB) and (
                        bij[i][0] == AM or bij[i][0] == KM or bij[i][0] == PM):
                    aiskor += 10
                elif (bij[2][j] == AT or bij[2][j] == KT or bij[2][j] == PT) and (
                        bij[1][j] == AB or bij[1][j] == KB or bij[1][j] == PB) and (
                        bij[0][j] == AM or bij[0][j] == KM or bij[0][j] == PM):
                    aiskor += 10
                if aiskor == 10:
                    aioni = ilki
                    aionj = ilkj
                    aion = ilkharf
                    aiskoron = aiskor
                elif aiskor == 20:
                    aiyirmii = ilki
                    aiyirmij = ilkj
                    aiyirmi = ilkharf
                    aiskoryirmi = aiskor
                elif m == (ucc - 1):
                    aihrc = aihr

                if m == 2:
                    bij[ilki][ilkj] = "o"
                    bij[ikincii][ikincij] = "o"
                    bij[ucuncui][ucuncuj] = "o"


        aiskorf = 0

        if aiskoryirmi == 20:
            i = aiyirmii
            j = aiyirmij
            aij[i][j] = aiyirmi
            bij[i][j] = aiyirmi
        elif aiskoron == 10:
            i = aioni
            j = aionj
            aij[i][j] = aion
            bij[i][j] = aion
        elif aiskord == 1:
            aij[i][j] = aihrc
            bij[i][j] = aihrc

        if (aij[i][0] == AT or aij[i][0] == AB or aij[i][0] == AM) and (
                aij[i][1] == KT or aij[i][1] == KB or aij[i][1] == KM) and (
                aij[i][2] == PT or aij[i][2] == PB or aij[i][2] == PM):
            aiskorf += 10
        elif (aij[0][j] == AT or aij[0][j] == AB or aij[0][j] == AM) and (
                aij[1][j] == KT or aij[1][j] == KB or aij[1][j] == KM) and (
                aij[2][j] == PT or aij[2][j] == PB or aij[2][j] == PM):
            aiskorf += 10
        elif (aij[i][2] == AT or aij[i][2] == AB or aij[i][2] == AM) and (
                aij[i][1] == KT or aij[i][1] == KB or aij[i][1] == KM) and (
                aij[i][0] == PT or aij[i][0] == PB or aij[i][0] == PM):
            aiskorf += 10
        elif (aij[2][j] == AT or aij[2][j] == AB or aij[2][j] == AM) and (
                aij[1][j] == KT or aij[1][j] == KB or aij[1][j] == KM) and (
                aij[0][j] == PT or aij[0][j] == PB or aij[0][j] == PM):
            aiskorf += 10

        if (aij[i][0] == AT or aij[i][0] == KT or aij[i][0] == PT) and (
                aij[i][1] == AB or aij[i][1] == KB or aij[i][1] == PB) and (
                aij[i][2] == AM or aij[i][2] == KM or aij[i][2] == PM):
            aiskorf += 10
        elif (aij[0][j] == AT or aij[0][j] == KT or aij[0][j] == PT) and (
                aij[1][j] == AB or aij[1][j] == KB or aij[1][j] == PB) and (
                aij[2][j] == AM or aij[2][j] == KM or aij[2][j] == PM):
            aiskorf += 10
        elif (aij[i][2] == AT or aij[i][2] == KT or aij[i][2] == PT) and (
                aij[i][1] == AB or aij[i][1] == KB or aij[i][1] == PB) and (
                aij[i][0] == AM or aij[i][0] == KM or aij[i][0] == PM):
            aiskorf += 10
        elif (aij[2][j] == AT or aij[2][j] == KT or aij[2][j] == PT) and (
                aij[1][j] == AB or aij[1][j] == KB or aij[1][j] == PB) and (
                aij[0][j] == AM or aij[0][j] == KM or aij[0][j] == PM):
            aiskorf += 10

        tablo()
        toplamaiskor = toplamaiskor + aiskorf
        print(f"AI skor: {toplamaiskor}")
        print(f"Oyuncu skor: {toplamskor}")

        tur = not tur
if toplamskor > toplamaiskor:
    print("Kazandın!")
elif toplamskor < toplamaiskor:
    print("Kaybettin!")
elif toplamskor == toplamaiskor:
    print("Berabere!")