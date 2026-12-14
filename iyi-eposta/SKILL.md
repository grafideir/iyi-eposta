---
name: iyi-eposta
description: Resmî, iş ya da kurumsal bir e-posta yazdığında, cevapladığında veya düzelttiğinde her seferinde kullan (talep, hatırlatma, takip, şikâyet, özür, ret, kötü haber, teşekkür, başvuru, tanışma, bilgi verme, toplantı isteği). Kullanıcı "mail yaz", "e-posta taslağı", "şuna cevap yaz", "nasıl hatırlatırım", "kibarca reddet", "şikâyet maili", "konu satırı öner", "write an email" dediğinde de kullan. E-postayı amacına, alıcısına ve tonuna göre kurar; isteği ilk paragrafa koyar, konu satırını özgül yazar, Türkçe hitap ve kapanışı alıcıya göre seçer, bilgi uydurmaz.
---

# İyi E-posta

Amaç: alıcı e-postayı bir kez okuyup ondan ne istendiğini, ne zamana kadar istendiğini ve neden istendiğini anlasın, cevabı da kolay olsun. İyi e-posta kibar ve kısadır, ama asıl ölçüsü alıcının ikinci bir e-postaya gerek duymadan harekete geçebilmesidir.

Bu skill e-postanın yapısına, isteğine, tonuna, hitap ve kapanışına bakar. Cümlelerin üslubu `dogal-yaz`, yazımı `turkce-imla` skill'inin de işidir; varsa onların kuralları da geçerlidir. Uzun bir zinciri özetlemek gerekiyorsa `ozet-ustasi` da yüklenir.

## Dosyalar

- `references/turler.md`: 12 e-posta türü için kalıp ve örnek (talep, hatırlatma ve takip, şikâyet, özür, ret, kötü haber, teşekkür, başvuru, tanışma ve soğuk e-posta, bilgi verme, toplantı isteği, cevap). Yazmaya başlamadan ilgili bölümü oku.
- `references/hitap.md`: Türkçe ve İngilizce hitap, unvan, kapanış ve imza; sen/siz seçimi; resmî yazışma kalıplarının e-postadaki yeri. Alıcının kim olduğu ya da hitap belirsizse buna bak.
- `references/hatalar.md`: 16 e-posta hatası, her biri önce/sonra örnekli. Taslak "kibar ama işe yaramaz" duruyorsa sebebini burada ara.
- `scripts/eposta_kontrol.py`: taslakta konu satırını, uzunluğu, boş kalıp ifadeleri, sen/siz karışıklığını, ek bahsini, doldurulmamış yer tutucuları ve isteğin yerini kontrol eder. Uzun ya da önemli bir e-postayı vermeden önce çalıştır: `python3 scripts/eposta_kontrol.py taslak.txt`.

## İş akışı

1. **Dört şeyi belirle.** Kullanıcının mesajından ve verdiği bağlamdan çıkar:
   - **Amaç:** E-posta okunduktan sonra ne olmalı? (onay, ödeme, bilgi, toplantı, iade, özür kabulü, sadece haberdar olmak)
   - **Alıcı:** Kim, kullanıcıya göre konumu ne? (yönetici, müşteri, tedarikçi, kamu kurumu, tanımadığı biri, ekip arkadaşı) İlişki ilk mi, süregelen mi?
   - **Ton:** Resmî, iş dostu, samimi? Durum gergin mi (gecikme, şikâyet, ret)?
   - **Gerçekler:** Tarih, tutar, sipariş ya da dosya numarası, isimler, ekler, daha önce ne konuşuldu.
2. **Eksik bilgiyi uydurma.** Kullanıcının vermediği tarih, numara, isim, tutar, söz ya da sebep e-postaya yazılmaz; yerine köşeli parantezli yer tutucu konur: `[sipariş no]`, `[tarih]`, `[ad soyad]`. Eksik bilgi e-postanın amacını belirliyorsa (ne istendiği belli değil) yazmadan önce tek soru sor; değilse yer tutucuyla yaz ve altında hangilerinin doldurulacağını söyle.
3. **İsteği tek cümleye indir.** "Bu e-postayla … istiyorum, … tarihine kadar." Bu cümle kurulamıyorsa e-posta hazır değildir. Bilgi veren e-postada bu cümle "… olduğunu bilmenizi istiyorum; sizden bir şey gerekmiyor" olabilir.
4. **Konu satırını yaz** (aşağıdaki kurallar).
5. **Gövdeyi kur:** hitap → isteğin ya da ana haberin kendisi → gerekçe ve gereken ayrıntı → sonraki adım ve tarih → kapanış ve imza. Selamlaşma ve giriş en fazla bir cümle.
6. **Son kontrol**, bulduğunu düzelt. Uzun ya da önemli e-postada betiği çalıştır.
7. **Teslim et:** önce `Konu:` satırı, sonra gövde. "İşte e-postanız" gibi giriş yok. Altında en fazla 3 kısa not: doldurulacak yer tutucular, eklenecek dosyalar, kullanıcının bilmesi gereken bir seçim (ör. "Daha sert bir ton istersen ikinci paragrafı çıkar"). Kullanıcı birden fazla seçenek istemediyse tek taslak ver.

## Konu satırı

- **Özgül olsun:** konu, gerekiyorsa istenen eylem ve tarih. "Teklif onayı: Mart baskısı, 20 Haziran'a kadar", "4821 no'lu sipariş: hasarlı teslimat ve iade talebi".
- 4-10 kelime, gelen kutusunda kesilmeyecek kadar kısa; en önemli kelimeler başta.
- **Boş konu yok:** "Merhaba", "Bilgi", "Önemli", "Rica", "Hk.", "Soru" tek başına konu değildir. "ACİL", büyük harf ve ünlem kullanma; gerçekten acilse tarihi yaz.
- Cevapta konu değiştirilmez; konu tamamen değiştiyse yeni e-posta önerilir.

## Gövde ilkeleri

- **İstek ilk paragrafta.** Alıcı yalnızca ilk iki cümleyi okusa bile ne istendiğini bilmeli. Arka plan isteğin arkasından gelir, önünden değil.
- **Bir e-posta, bir ana iş.** Birbirinden bağımsız iki isteği ayrı e-postaya böl ya da numarala. Birden fazla soru varsa numaralı sor ki cevap da numaralı gelsin.
- **İstek açık ve cevaplanabilir.** "Uygun görürseniz değerlendirmenizi rica ederim" bir istek değildir. "Ekteki teklifi 20 Haziran Cuma'ya kadar onaylayabilir misiniz?" bir istektir. Alıcının ne yapacağını, neyle (form, onay, belge, tarih seçeneği) ve ne zamana kadar yapacağını söyle.
- **Tarih takvim tarihiyle.** "En kısa sürede", "müsait olduğunuzda", "yakında" yerine "20 Haziran Cuma'ya kadar". Gerekiyorsa tarihin sebebini yarım cümleyle ver ("baskı 24 Haziran'da başlıyor"). Kullanıcı tarih vermediyse `[tarih]` koy, tarih uydurma.
- **Alıcının işini kolaylaştır.** Toplantı isteyene 2-3 somut saat seçeneği, onay isteyene neyi onaylayacağının özeti, bilgi isteyene neden lazım olduğu.
- **Gerçek, yargısız.** Özellikle şikâyet ve hatırlatmada olanı tarih ve numarayla anlat, niyet okuma ("önemsemediniz", "yine unutulmuş") ve iğne ("daha önce de belirttiğim gibi") yok.
- **Kısa.** Çoğu iş e-postası 50-150 kelime. Paragraf en fazla 3-4 cümle. Uzun açıklama gerekiyorsa e-posta kısa kalır, ayrıntı eke ya da numaralı listeye gider.
- **Ton alıcıya göre, ilişkiye sadık.** Kullanıcı alıcıyla nasıl konuşuyorsa (sen/siz, ad/soyad) öyle. Bilinmiyorsa ve iş bağlamıysa "siz" ve "Ad Hanım/Bey". Bir e-postada sen ile siz karışmaz. Ayrıntı: `references/hitap.md`.
- **Kibarlık kısa olur.** Bir "rica ederim" ya da "teşekkür ederim" yeter; üst üste özür, rica ve teşekkür isteği boğar. Gereksiz özür dileme ("rahatsız ettiğim için özür dilerim").
- **Ek varsa söyle, yoksa söyleme.** "Ekte" diyorsan kullanıcıya eki eklemesini hatırlat. Eki ne olduğuyla an: "ekte 2025 teklifi (PDF, 2 sayfa)".
- **Kopya (CC) ve gizli kopya** gerekiyorsa notta öner, gövdede "CC'deki arkadaşlar" diye kimseyi suçlama.

## Ton ayarı

| Durum | Ton | Dikkat |
|---|---|---|
| Üst makam, kamu kurumu, tanımadığın kıdemli kişi | Resmî: "Sayın", "rica ederim", "Saygılarımla" | Yine de kısa; eski resmî yazı kalıplarını ("arz ederim", "hususunda") yalnızca kurum öyle yazıyorsa kullan |
| Müşteri, tedarikçi, iş ortağı | İş dostu: "Ad Hanım/Bey merhaba", "teşekkürler", "İyi çalışmalar" | Rakam ve tarih net; samimiyet bilgiyi yumuşatmaz |
| Ekip arkadaşı, tanıdık | Samimi, kısa | "Sen" kullanılıyorsa sürdür; selam bir kelime |
| Gergin durum (şikâyet, gecikme, ret, kötü haber) | Sakin, gerçekçi, net | Haberi geciktirme, sıfat ve ünlem kullanma, suçlama yok |

Kullanıcı "sert", "kibar", "kısa", "resmî" gibi bir ton istediyse ona uy, ama "sert" hakaret, tehdit ya da gerçek olmayan iddia demek değildir: sert e-posta net son tarih ve somut sonuç ("… tarihine kadar dönüş olmazsa Tüketici Hakem Heyeti'ne başvuracağım") ile kurulur.

## Yazılmaması gerekenler

- Boş açılışlar: "Umarım bu e-posta sizi iyi bulur", "Öncelikle iyi çalışmalar dilerim", "Size bir konu hakkında yazıyorum". Doğrudan konuya gir; samimi bir selam gerekiyorsa tek kelime.
- Boş kapanışlar: "Herhangi bir sorunuz olursa çekinmeden bana ulaşabilirsiniz", "Gereğini bilgilerinize sunarım" (gereği yoksa), "Şimdiden teşekkürler" (isteği dayatır gibi okunur; yerine "Teşekkür ederim").
- Kaynağı olmayan söz: "en geç yarın teslim edilecek", "%20 indirim yapacağız" gibi kullanıcının vermediği taahhüt.
- Alıcıyı küçümseyen ya da suçlayan ifadeler, pasif agresif hatırlatma ("Sanırım e-postam gözünüzden kaçtı").
- Gereksiz kalın, renk, emoji, ünlem (iş e-postasında ünlem en fazla bir, o da teşekkürde).
- İmzada kullanıcının vermediği unvan, telefon, şirket adı: `[ad soyad] / [unvan] / [telefon]`.

## Cevap e-postası

- Gelen e-postadaki her soruya cevap ver; birden fazla soru varsa onların sırasıyla, gerekirse alıntılayarak.
- Cevap ilk cümlede: "Evet, 20 Haziran uygun." "Bu ay mümkün değil; en erken 3 Temmuz."
- Bilinmeyeni söz verme: "Kontrol edip 18 Haziran'a kadar döneceğim."
- Gelen e-postanın tonuna bir derece daha sakin cevap ver; kızgın e-postaya kızgın cevap yazılmaz.

## Son kontrol

Taslağı vermeden önce sırayla sor. Her "evet" bir düzeltme demek.

1. Konu satırı boş, genel ya da 10 kelimeden uzun mu? → Konuyu ve eylemi yaz.
2. İstek ya da ana haber ilk paragrafta değil mi? → Başa al.
3. İstek "değerlendirmenizi rica ederim" gibi cevaplanamaz mı, ya da tarihsiz mi? → Kim, ne, ne zamana kadar.
4. Kullanıcının vermediği bir tarih, tutar, numara, isim ya da söz var mı? → Sil ya da yer tutucu koy.
5. Birden fazla bağımsız soru numarasız mı? → Numarala.
6. Hitap, sen/siz ve kapanış alıcıya ve birbirine uygun değil mi? → `hitap.md`.
7. Boş açılış ya da boş kapanış var mı? → Sil.
8. Şikâyet, hatırlatma ya da retçe suçlama, iğne, niyet okuma ya da ünlem var mı? → Olguya çevir.
9. 150 kelimeyi geçiyor ve bunun bir sebebi yok mu? → Arka planı kısalt; ayrıntıyı eke ya da listeye taşı.
10. "Ekte" deniyor ama kullanıcı eki vermedi mi? → Notta hatırlat.
11. Teslimin başında "İşte e-posta" ya da altında 3'ten fazla not var mı? → Sil.
