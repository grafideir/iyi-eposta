#!/usr/bin/env python3
"""E-posta taslağını hızlıca kontrol eder.

Kullanım:
    python3 eposta_kontrol.py taslak.txt
    cat taslak.txt | python3 eposta_kontrol.py -

Taslağın ilk satırı "Konu:" (ya da "Subject:") ile başlıyorsa konu satırı
olarak okunur. Betik yalnızca uyarı verir; her uyarının düzeltilmesi
gerekmez, ama her biri için "bilerek mi?" diye sorulmalıdır.
"""

import re
import sys

BOS_KALIPLAR = [
    # Türkçe açılış
    r"umar[ıi]m bu e-?posta",
    r"umar[ıi]m iyisinizdir",
    r"öncelikle iyi çalışmalar",
    r"size bir konu hakkında yazıyorum",
    r"rahats[ıi]z etti[ğg]im için",
    # Türkçe kapanış
    r"çekinmeden",
    r"herhangi bir sorunuz olursa",
    r"şimdiden teşekkür",
    r"gereğini bilgilerinize",
    r"bilgilerinize sunar[ıi]m",
    # Pasif agresif
    r"daha önce de belirtti[ğg]im gibi",
    r"daha önce de yazm[ıi]şt[ıi]m",
    r"tekrar hatırlatmak",
    r"gözünüzden kaçm[ıi]ş",
    r"gözünüzden kaçt[ıi]",
    # Belirsiz istek ve tarih
    r"en kısa sürede",
    r"müsait oldu[ğg]unuzda",
    r"uygun bir zamanda",
    r"değerlendirmenizi rica",
    r"gereğinin yapılmasını",
    # Sorumluluktan kaçan özür
    r"mağduriyet oluştuysa",
    r"yaşandıysa özür",
    r"yaşanan aksaklık",
    # İngilizce
    r"i hope this (e-?mail|message) finds you",
    r"do not hesitate",
    r"don't hesitate",
    r"thanks in advance",
    r"at your earliest convenience",
    r"as per my last",
    r"just following up",
]

BOS_KONULAR = {"merhaba", "selam", "bilgi", "önemli", "rica", "soru", "acil",
               "hk", "hk.", "hello", "hi", "question", "info", "urgent", ""}

SEN = r"\b(sen|seni|sana|senin|sende|senden|seninle)\b|\b(mısın|misin|musun|müsün)\b|\b\w+(yor|ır|ir|ur|ür|ar|er|acak|ecek|malı|meli)(sun|sın|sin|sün)\b"
SIZ = r"\b(siz|sizi|size|sizin|sizde|sizden|sizinle)\b|\b(mısınız|misiniz|musunuz|müsünüz)\b|\b\w+(sınız|siniz|sunuz|sünüz)\b"


def say(desen, metin):
    return len(re.findall(desen, metin, flags=re.IGNORECASE))


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    yol = sys.argv[1]
    metin = sys.stdin.read() if yol == "-" else open(yol, encoding="utf-8").read()
    satirlar = metin.strip().splitlines()
    uyarilar = []

    # Konu satırı
    konu = None
    if satirlar and re.match(r"^\s*(konu|subject)\s*:", satirlar[0], re.I):
        konu = satirlar[0].split(":", 1)[1].strip()
        govde = "\n".join(satirlar[1:]).strip()
    else:
        govde = metin.strip()
        uyarilar.append("Konu satırı yok (ilk satır 'Konu:' ile başlamıyor).")
    if konu is not None:
        konu_kelime = len(konu.split())
        temiz = re.sub(r"^(re|fw|fwd|ynt|ilt)\s*:\s*", "", konu, flags=re.I).strip()
        if temiz.lower().strip("!. ") in BOS_KONULAR:
            uyarilar.append(f"Konu satırı boş ya da genel: '{konu}'.")
        if konu_kelime > 10:
            uyarilar.append(f"Konu satırı uzun: {konu_kelime} kelime (öneri: 4-10).")
        if "!" in konu or re.search(r"\b[A-ZÇĞİÖŞÜÂÎÛ]{4,}\b", konu):
            uyarilar.append("Konu satırında ünlem ya da büyük harfle yazılmış kelime var.")

    # Uzunluk
    kelime = len(re.findall(r"\w+", govde))
    paragraflar = [p for p in re.split(r"\n\s*\n", govde) if p.strip()]
    if kelime > 150:
        uyarilar.append(f"Gövde {kelime} kelime (çoğu iş e-postası 50-150). Gerekçesi var mı?")
    for i, p in enumerate(paragraflar, 1):
        cumle = len(re.findall(r"[.!?…]+(\s|$)", p))
        if cumle > 4:
            uyarilar.append(f"{i}. paragraf {cumle} cümle (öneri: en fazla 3-4).")

    # Boş kalıplar
    for desen in BOS_KALIPLAR:
        m = re.search(desen, govde, flags=re.IGNORECASE)
        if m:
            uyarilar.append(f"Boş ya da belirsiz kalıp: '{m.group(0)}'.")

    # Ünlem
    unlem = govde.count("!")
    if unlem > 1:
        uyarilar.append(f"{unlem} ünlem var (iş e-postasında en fazla bir).")

    # Sen/siz
    sen, siz = say(SEN, govde), say(SIZ, govde)
    if sen and siz:
        uyarilar.append(f"Sen ve siz birlikte geçiyor olabilir (sen: {sen}, siz: {siz}). Kaba bir sayımdır, elle bak.")

    # Ek
    if re.search(r"\b(ekte|ek ?te|eklerde|ekteki|ekli|attached|attachment)\b", govde, re.I):
        uyarilar.append("Ekten söz ediliyor: dosyanın gerçekten eklendiğinden emin ol.")

    # Yer tutucular
    tutucular = sorted(set(re.findall(r"\[[^\]\n]{1,40}\]", metin)))
    if tutucular:
        uyarilar.append("Doldurulacak yer tutucular: " + ", ".join(tutucular))

    # İsteğin yeri
    ilk = paragraflar[1] if len(paragraflar) > 1 and len(paragraflar[0].split()) <= 6 else (paragraflar[0] if paragraflar else "")
    istek = r"\?|rica|bekliyorum|gönder|ilet|onayla|istiyorum|gerekiyor|could you|can you|please|would you"
    if paragraflar and not re.search(istek, ilk, re.I) and re.search(istek, govde, re.I):
        uyarilar.append("İlk paragrafta istek ya da soru yok, ama sonra var: isteği başa almayı düşün.")

    print(f"Konu: {konu if konu is not None else '-'}")
    print(f"Gövde: {kelime} kelime, {len(paragraflar)} paragraf")
    if uyarilar:
        print(f"\n{len(uyarilar)} uyarı:")
        for u in uyarilar:
            print(f"- {u}")
    else:
        print("\nUyarı yok.")


if __name__ == "__main__":
    main()
