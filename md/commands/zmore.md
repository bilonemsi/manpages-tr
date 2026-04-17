---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


zmore - bzip2 ile sıkıştırılmış metnin ekranda görüntülenmesi için dosya inceleme aracı
zless - bzip2 ile sıkıştırılmış metnin ekranda görüntülenmesi için dosya inceleme aracı
## KULLANIM

* **zmore**

[ *isim ...* ]
* **zless**
[ *isim ...* ]
## ÖNBİLGİ


Aşağıdaki açıklama, **zless** ile **zmore** ve **less** ile **more** yer değiştirilerek okunabilir.

Ç.N.: Açıklamalar görme engelli ekranı ile uyumlu verilmeye çalışılmış görünüyor. Görme engelli ekranı: İşi bitince silinip tekrar kullanılmak üzere, üzerinde ısıtılarak kabartılar işlenmiş, kaydırılabilir reçine ekran kullanan bir daktilo. Buna "mekanik uçbirim" (hard-copy terminal) deniyor.
## AÇIKLAMA


**zmore**, sıkıştırılmış veya düz metin dosyaların bir elektronik uçbirimde (soft-copy terminal) birer birer taranmasını sağlayan bir araçtır. **zmore**, **bzip2** ile sıkıştırılmış dosyalarda çalışabildiği gibi ayrıca sıkıştırılmamış dosyalarda da çalışabilir. Bir dosya yoksa, **zmore**, aynı isimde *.gz*, *.z* veya *.Z* uzantılı bir dosya arar.

**zmore** normalde her gösterimden sonra duraklar, ekranın alt kısmında --Daha-- (veya --More--) yazdırır. Kullanıcı daha sonra bir satır başı yazarsa (enter), bir satır daha görüntülenir. Kullanıcı boşluk tuşuna basarsa, bir ekran dolusu metin "daha" görüntülenir. Diğer olasılıklar daha sonra sıralanır.

**zmore**, uçbirim özelliklerini belirlemek ve öntanımlı pencere boyutunu belirlemek için */etc/termcap* dosyasına bakar. 24 satır görüntüleyebilen bir uçbirimde öntanımlı pencere boyutu 22 satırdır. **zmore** durakladığında yazılabilen dizilimler ve etkileri aşağıdaki gibidir (*i*, öntanımlı değeri 1 olan isteğe bağlı bir tamsayı değişkendir):
*i*<boşluk>
: *i* satır daha gösterir (bir sayı olmaksızın boşluk tuşuna basılması metnin tam ekran ilerletilmesine sebep olur)

**^D**
: 11 satır daha gösterir. *i* belirtilmişse metin *i* satır ilerletilir.

**d**
: ^D (Ctrl-D) ile aynı.

*i*z
: *i* olmaksızın boşluk tuşuna basamakla aynı. *i* belirtilmişse yeni pencere boyutu olarak kullanılır. Geçerli dosyanın sonuna gelindiğinde pencere boyu gerisin geri öntanımlı değerine ayarlanır.

*i*s
: Metin *i* satır ilerletilip bir ekran dolusu metin görüntülenir.

*i*f
: Metin *i* ekran dolusu ilerletilip bir ekran dolusu metin görüntülenir.

**q veya Q**
: Geçerli dosyanın okunmasından çıkılır, (varsa) sonrakine geçilir.

**e veya q**
: Komut istemine --Daha-- (Sonraki dosya: *dosya*) basıldığında, bu komut girilirse, **zmore**'dan çıkılmasına sebep olur.

**s**
: Komut istemine --Daha-- (Sonraki dosya: *dosya*) basıldığında, bu komut girilirse, **zmore**'un sonraki dosyaya atlamasına ve devam etmesine sebep olur.

**=**
: Geçerli satır numarasını gösterir.

*i*/ifade
: Düzenli *ifade*'nin *i*'inci bölümünü arar. Bu şablonla eşleşme sağlanamazsa **zmore** (varsa) sonraki dosyaya gider. Aksi takdirde, ifadenin bulunduğu yerin iki satır öncesinden başlayan bir ekran dolusu metin görüntülenir. Kullanıcının sil ve geri sil karakterleri düzenli ifadeyi düzenlemekte kullanılabilir. İlk sütunu aşan geri silme işlemi arama komutunu iptal eder.

*i*n
: Girilen son düzenli ifadenin *i*'inci bölümü için arama yapar

**!komut**
: *komut* ile kabuk çağrılır. Komutun başındaki "!" karakterinin yerine önceki kabuk komutu konur. "\!" tuş dizilimi "!" ile değiştirilir.

**:q veya :Q**
: Geçerli dosyanın okunmasından çıkılır, (varsa) sonrakine geçilir. (q veya Q ile aynı)

**.**
: (nokta) Önceki komut yinelenir.
  Komutlar hemen etkili olur, yani bir satır başı (enter) yazmak gerekli değildir. Komut karakterinin girildiği ana kadar, kullanıcı sayısal girdiyi iptal etmek için satır silme karakterine basabilir. Ek olarak, kullanıcı --Daha-- istemini yeniden görüntülemek için silme karakterine basabilir.
  Çıktı uçbirime gönderilirken herhangi bir anda, kullanıcı çıkış tuşuna basabilir (normalde Ctrl-\). **zmore** çıktı göndermeyi durduracak ve olağan --Daha-- istemini görüntüleyecektir. Kullanıcı bu sırada yukarıdaki komutlardan birini normal şekilde girebilir. Ne yazık ki, çıkış sinyali oluştuğunda uçbirimin çıktı kuyruğunda bekleyen karakterin silinmesi nedeniyle bu yapıldığında bazı çıktılar kaybolur.
  Çıktının sürekli olabilmesi için uçbirim bu uygulama tarafından *noecho* kipine ayarlanır. / ve ! komutları hariç yazdıklarınız bu nedenle gösterilmez.
  Standart çıktı mekanik uçbirim değilse, **zmore**, her dosyadan önce bir başlık yazdırılması dışında, tıpkı **bzcat** gibi davranır.

## İLGİLİ DOSYALAR


*/etc/termcap* ―― Uçbirim veritabanı
## İLGİLİ BELGELER


**more**(1), **gzip**(1), **zdiff**(1), **zgrep**(1), **znew**(1), **zforce**(1), **gzexe**(1)
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
