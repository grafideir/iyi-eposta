# İyi E-posta

Claude'un resmî ve iş e-postalarını amacına, alıcısına ve tonuna göre, isteği ilk paragrafa koyarak ve bilgi uydurmadan yazması için bir skill. / A Claude skill for work emails that fit their purpose, reader and tone, put the ask up front and never invent details.

[Türkçe](#türkçe) · [English](#english)

---

## Türkçe

İyi E-posta, Claude bir iş ya da resmî e-posta yazdığında, cevapladığında veya düzelttiğinde devreye girer: talep, hatırlatma ve takip, şikâyet, özür, ret, kötü haber, teşekkür, başvuru, tanışma, bilgi verme, toplantı isteği. Yazmadan önce e-postanın amacını, alıcısını, tonunu ve elindeki gerçekleri belirler; isteği tek cümleye indirip ilk paragrafa koyar. Konu satırını özgül yazar ("4821 no'lu sipariş: değişim talebi"), "en kısa sürede" yerine takvim tarihi, "müsait olduğunuzda" yerine somut saat seçenekleri verir. Türkçe hitap ve kapanışı alıcıya göre seçer (Sayın Ad Soyad, Ad Hanım/Bey, sen/siz), "Umarım bu e-posta sizi iyi bulur" ve "çekinmeden ulaşabilirsiniz" gibi boş kalıpları atar. Şikâyette sıfat yerine olgu ve son tarih, özürde sorumluluk, retçe net bir hayır yazar. Kullanıcının vermediği tarih, numara, tutar ya da sözü (ör. bir indirim) e-postaya koymaz; yerine `[yer tutucu]` bırakır ve neyin doldurulacağını söyler. Taslağı kontrol eden küçük bir betik içerir.

[Doğal Yaz](https://github.com/grafideir/dogal-yaz), [Türkçe İmla](https://github.com/grafideir/turkce-imla) ve [Özet Ustası](https://github.com/grafideir/ozet-ustasi) ile birlikte kullanmak için tasarlandı: İyi E-posta e-postanın yapısına, isteğine, tonuna ve hitabına, diğerleri üslubuna, yazımına ve uzun zincirlerin özetine bakar.

### İçerik

```
iyi-eposta/
├── SKILL.md                 iş akışı, konu satırı, gövde ilkeleri, ton tablosu, son kontrol
├── references/
│   ├── turler.md            12 e-posta türü için kalıp ve örnek
│   ├── hitap.md             Türkçe ve İngilizce hitap, sen/siz, kapanış, imza
│   └── hatalar.md           16 e-posta hatası, önce/sonra örnekli
└── scripts/
    └── eposta_kontrol.py    konu, uzunluk, boş kalıp, sen/siz, ek, yer tutucu ve istek yeri kontrolü
tests/                       skill'li ve skill'siz karşılaştırma (bkz. tests/SONUC.md)
```

### claude.ai'ye kurulum
1. [Son sürüm sayfasından](https://github.com/grafideir/iyi-eposta/releases/latest) `iyi-eposta.zip` dosyasını indir. Açmana gerek yok.
2. claude.ai'de **Ayarlar → Yetenekler (Capabilities) → Skills** bölümünü aç.
3. **Skill yükle** ile zip dosyasını seç.

Sürüm sayfasında zip yoksa: repoyu indir, içindeki `iyi-eposta` klasörünü zip'le ve onu yükle.

### Claude Code'a kurulum
Tüm projelerde kullanmak için:
```bash
git clone https://github.com/grafideir/iyi-eposta.git
mkdir -p ~/.claude/skills
cp -r iyi-eposta/iyi-eposta ~/.claude/skills/
```
Sadece bir projede kullanmak için `iyi-eposta` klasörünü o projedeki `.claude/skills/` içine kopyala.

Betiği tek başına da kullanabilirsin:
```bash
python3 iyi-eposta/scripts/eposta_kontrol.py taslak.txt
```

### Test
Altı e-posta isteği (talep, hatırlatma, "sert olsun" denen şikâyet, özür, ret, toplantı isteği) skill'li ve skill'siz yazıldı. Skill'siz taslaklarda 14 hata sayıldı, skill'lilerde 0. En önemlileri: özür e-postasında kullanıcının vermediği bir %10 indirim ve "önlem aldık" sözü, şikâyette kullanıcının belirtmediği bir zarar için tazminat tehdidi, iki talepte "en kısa sürede" ve ikinci paragrafa saklanmış istek. Skill'li taslaklar %44 daha kısa, ama daha çok yer tutucu içeriyor (kullanıcının doldurması gereken tarih ve saatler). İki set de aynı model tarafından yazıldı, bu yüzden sayım kör bir ölçüm değil. Ayrıntı: [tests/SONUC.md](tests/SONUC.md).

### Lisans
MIT, bkz. [LICENSE](LICENSE).

---

## English

İyi E-posta ("good email") loads whenever Claude writes, answers or edits a work or formal email: requests, reminders and follow-ups, complaints, apologies, refusals, bad news, thank-yous, applications, introductions, announcements and meeting requests. Before writing, it pins down the purpose, the recipient, the tone and the facts at hand, reduces the ask to one sentence and puts it in the first paragraph. It writes specific subject lines, gives calendar dates instead of "as soon as possible" and concrete time slots instead of "whenever you're free". It picks the Turkish greeting and sign-off for the recipient (Sayın + full name, first name + Hanım/Bey, formal or informal "you") and drops filler such as "I hope this email finds you well" and "don't hesitate to contact me". Complaints get facts and a deadline instead of adjectives, apologies take responsibility, refusals say no clearly. It never adds a date, number, amount or promise (such as a discount) the user didn't give; it leaves a `[placeholder]` and says what to fill in. It includes a small script that checks a draft. The skill's instructions are in Turkish and cover English emails too.

It's designed to work alongside [Doğal Yaz](https://github.com/grafideir/dogal-yaz), [Türkçe İmla](https://github.com/grafideir/turkce-imla) and [Özet Ustası](https://github.com/grafideir/ozet-ustasi): İyi E-posta handles an email's structure, ask, tone and greeting; the others handle style, spelling and summarizing long threads.

### Install on claude.ai
1. Download `iyi-eposta.zip` from the [latest release](https://github.com/grafideir/iyi-eposta/releases/latest). No need to unzip it.
2. On claude.ai, open **Settings → Capabilities → Skills**.
3. Choose **Upload skill** and pick the zip.

If the release has no zip, download the repo, zip the inner `iyi-eposta` folder and upload that.

### Install in Claude Code
```bash
git clone https://github.com/grafideir/iyi-eposta.git
mkdir -p ~/.claude/skills
cp -r iyi-eposta/iyi-eposta ~/.claude/skills/
```

The script also works on its own:
```bash
python3 iyi-eposta/scripts/eposta_kontrol.py draft.txt
```

### Test
Six email requests (a request, a reminder, a complaint the user asked to be "harsh", an apology, a refusal, a meeting request) were written with and without the skill. We counted 14 problems without the skill and 0 with it. The most serious: the apology offered a 10% discount and a "we've taken measures" promise the user never gave, the complaint threatened a damages claim for a loss the user never mentioned, and two requests said "as soon as possible" and hid the ask in the second paragraph. Emails with the skill were 44% shorter but had more placeholders (dates and time slots for the user to fill in). Both sets were written by the same model, so the count isn't a blind measurement. Details: [tests/SONUC.md](tests/SONUC.md).

### License
MIT, see [LICENSE](LICENSE).
