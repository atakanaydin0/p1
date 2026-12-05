alfabe = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")
sayi = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")
semboller = ('"', "!", "'", "^", "+", "%", "&", "/", "(", ")", "=", "?", "-", "é", "#", "$", "{", "[", "]", "}", "\\", "_", "*", "@", "~", ".", ",", ":", ";", "<",
             ">", "|")

kaydirma = int(input("Kaydırma sayısı:"))
kelime = input("Kelime:")
yeni_kelime = []

for harf in kelime:
    buyuk_mu = harf.isupper()
    if harf in semboller:
        sira = semboller.index(harf)
        yeni_kelime.append(semboller[(sira + kaydirma) % len(semboller)])
    elif harf in sayi:
        sira = sayi.index(harf)
        int(harf)
        yeni_kelime.append(sayi[(sira + kaydirma) % len(sayi)])
    else:
        if buyuk_mu:
            harf = harf.lower()
            if harf in alfabe:
                sira = alfabe.index(harf)
                yeni_kelime.append(alfabe[(sira + kaydirma) % len(alfabe)].upper())
            else:
                yeni_kelime.append(harf)
        else:
            if harf in alfabe:
                sira = alfabe.index(harf)
                yeni_kelime.append(alfabe[(sira + kaydirma) % len(alfabe)])
            else:
                yeni_kelime.append(harf)
print(*yeni_kelime, sep="")