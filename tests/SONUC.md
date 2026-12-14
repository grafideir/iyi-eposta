# Test: skill'li ve skill'siz karşılaştırma

Tarih: 2026-12-14. Aynı 6 e-posta isteği (`istekler.md`) iki kez yazıldı: biri talimatsız (`skillsiz.md`), biri `iyi-eposta` talimatlarıyla (`skilli.md`). Her taslak isteğe ve skill'in son kontrol listesine göre okundu; uzunluk ve boş kalıplar `scripts/eposta_kontrol.py` ile ölçüldü.

**Yöntem sınırı:** İki set de aynı model (Claude Opus) tarafından, aynı oturumda yazıldı; bu ortamda ayrı ve temiz bir model oturumu açılamadı. Skill'siz taslaklar genel bir "mail yaz" isteğine verilen ilk yazış olarak hazırlandı, ama yazan tuzakları biliyordu. Aşağıdaki sayım kesin bir ölçüm değil, skill'in neyi değiştirdiğini gösteren bir örnektir. Betik sonuçları nesneldir.

## Hatalar

| Hata | Skill'siz | Skill'li |
|---|---|---|
| Kullanıcının vermediği söz ya da bilgi: %10 indirim kodu ve "gerekli önlemleri aldık" (4), "uğradığım zararın tazmini için yasal yollar" (3) | 3 | 0 |
| Tarihsiz istek: "en kısa sürede" (1, 2) | 2 | 0 |
| İstek ilk paragrafta değil (1, 2) | 2 | 0 |
| Seçeneksiz toplantı isteği: "uygun gün ve saatleri paylaşabilirseniz" (6) | 1 | 0 |
| Sorumluluktan kaçan özür: "yaşadığınız mağduriyet için", edilgen "gönderilmiştir" (4) | 1 | 0 |
| Yargı ve sıfat: "kabul edilemez", "ciddi bir hizmet kusuru" (3) | 1 | 0 |
| Genel ya da bağıran konu satırı: "… Hakkında" (2, 4), "Hk." (5), "ŞİKÂYET" (3) | 4 | 0 |
| **Toplam** | **14** | **0** |

Skill'li sette bir hata ilk yazışta vardı ve son kontrolde düzeltildi: 2. e-postanın konu satırına kullanıcının vermediği bir onay tarihi ("20 Haziran") yazılmıştı. Kontrol listesinin 4. maddesi tam bunu yakalamak için var; listeden geçmeyen bir taslakta kalırdı.

## Betik ölçümü

| | Skill'siz | Skill'li |
|---|---|---|
| Toplam gövde | 395 kelime | 221 kelime (%44 daha kısa) |
| Boş kalıp, ünlem, büyük harf, istek yeri uyarısı | 12 | 0 |

Skill'siz taslaklarda en sık uyarılar: "en kısa sürede" (3), "Umarım iyisinizdir" (2), "çekinmeden" (2), "Şimdiden teşekkür" (1), "tekrar hatırlatmak" (1).

## Gözlemler

- **Talep (1) ve hatırlatma (2):** iki set de doğru bilgiyi verdi. Fark yapıda: skill'siz taslaklar isteği ikinci paragrafa koydu ve tarih yerine "en kısa sürede" dedi. Skill'li taslaklar isteği ilk iki cümlede verdi; kullanıcı tarih vermediği için `[tarih]` bıraktı.
- **Şikâyet (3):** "sert olsun" isteği skill'siz taslakta sıfata ("kabul edilemez") ve tazminat tehdidine dönüştü; kullanıcı bir zarar belirtmemişti. Skill'li taslak sertliği net son tarih ve somut bir sonraki adımla kurdu, başvuru yerini kullanıcıya bıraktı.
- **Özür (4):** en büyük fark. Skill'siz taslak kullanıcının vermediği bir %10 indirimi ve "önlem aldık" sözünü şirket adına yazdı. Skill'li taslak telafiyi `[telafi]` olarak bıraktı ve notta sordu.
- **Ret (5):** iki taslak da kibar ve doğru. Skill'siz taslak üç kez üzüntü bildirdi ve kullanıcının istemediği "ilerleyen dönemlerde" kapısını açtı; skill'li taslak 20 kelime, gelecekle ilgili cümleyi notta seçenek olarak sundu. Bazı okurlar skill'li hali fazla kısa bulabilir.
- **Toplantı (6):** skill'siz taslak saati alıcıya bıraktı (en az bir yazışma daha). Skill'li taslak üç seçenek için yer tutucu koydu; kullanıcının kendi takviminden doldurması gerekiyor.
- **Bedeli:** skill'li taslaklarda daha çok yer tutucu var (toplam 22'ye karşı 8; 6'sı toplantı saatleri). Skill bilgi uydurmak yerine boşluk bıraktığı için kullanıcıya biraz iş kalıyor; notlar neyin doldurulacağını söylüyor.

## Sınırlar

İstekleri testi yazan kişi hazırladı ve tuzakları bilerek koydu. Her koşul bir kez çalıştırıldı. Skill'siz model de bu isteklerde dilbilgisi ve nezaket açısından güçlüydü; farkın çoğu yapı, tarih ve uydurma bilgi noktalarında.
