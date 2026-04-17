---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


more - ekranda dosya okumak için sayfalayıcı
## KULLANIM

* **more**

[*seçenekler*] **dosya**...
## AÇIKLAMA


**more**, dosya metninin her seferinde bir ekranlık bölümünü görüntüleyen bir araçtır. Bu sürüm özellikle ilkeldir. Kullanıcılar, **less**(1)'in daha fazla öykünme ve daha kapsamlı geliştirmeler sağladığını fark etmiş olmalıdır.
## SEÇENEKLER


Seçenekler ayrıca **MORE** ortam değişkeninden alınır (önlerinde tire (-) bulunduğundan emin olun), ancak komut satırı seçenekleri bunları geçersiz kılar.
**-d**, **--silent**
: Geçersiz bir tuşa basıldığında zili çalmak yerine "[Devam etmek için boşluk, çıkmak için 'q' tuşuna basın.]" istemini ve "[Talimatlar için 'h'ye basın.]" ifadesini gösterir.

**-l**, **--logical**
: **^L** (sayfa besle) içeren bir satırdan sonra duraklamaz.

**-e**, **--exit-on-eof**
: Dosya Sonunda Çık, uçbirimde çalışmıyorsa öntanımlı olarak etkindir.

**-f**, **--no-pause**
: Ekran satırları yerine mantıksal satırlar sayılır (yani, uzun satırlar katlanmaz).

**-p**, **--print-over**
: Sayfa kaydırılmaz. Bunun yerine, tüm ekran temizlenir ve ardından metin görüntülenir. Sayfa adı verilirse bu seçeneğin otomatik olarak etkinleştiği fark edilecektir.

**-c**, **--clean-print**
: Sayfa kaydırılmaz. Bunun yerine, her ekranı tepesinden aşağıya doğru, her satırın geri kalanını görüntülendiği gibi temizleyerek boyar.

**-s**, **--squeeze**
: Birden fazla boş satırı tek satıra sıkıştırır.

**-u**, **--plain**
: Altçizme yapılmaz. Bu seçenek, geriye uyumluluk adına sessizce yoksayılır.

**-n**, **--lines** *SAYI*
: Ekran başına satır sayısını belirler. *SAYI* onluk tabanda pozitif bir tamsayı olmalıdır. Bu seçenek uçbirim tarafından bildirilen satır sayısı gibi herhangi bir başka kaynaktan elde edilen değerleri geçersiz kılar.

*-SAYI*
: Sayısal seçenek; **--lines** *SAYI* ile aynı anlama gelir.

*+SAYI*
: Dosyayı *SAYI*ncı satırdan itibaren göstermeye başlar.

*+/DİZGE*
: Dosyayı göstermeye başlamadan önce dosyada *DİZGE* aranır.

**-h**, **--help**
: Kullanım bilgilerini gösterir ve çıkar.

**-V**, **--version**
: Sürüm bilgilerini gösterir ve çıkar.

## KOMUTLAR


Etkileşimli komutlar **vi**(1) tabanlıdır. Bazı komutlardan önce, aşağıdaki açıklamalarda k adı verilen bir ondalık sayı gelebilir. Aşağıdaki açıklamalarda ^X, Ctrl-X anlamına gelir.
**h** veya **?**
: Yardım; bu komutların özetini gösterir. Tüm komutlar unutulsa bile bu hatırlanmalıdır.

**BOŞLUK**
: Metnin sonraki k satırını gösterir. Ekran yüksekliği öntanımlıdır.

**z**
: Metnin sonraki k satırını gösterir. Ekran yüksekliği öntanımlıdır. k yeni öntanımlı olur.

**ENTER**
: Metnin sonraki k satırını gösterir. 1 öntanımlıdır. k yeni öntanımlı olur.

**d** veya **^D**
: k satır kaydırır. 11 satır öntanımlıdır. k yeni öntanımlı olur.

**q** veya **Q** ya da **^C**
: Çıkar.

**s**
: Metnin ileriye doğru k. satırına atlar. 1 öntanımlıdır.

**f**
: Metnin ileriye doğru k. ekranına atlar. 1 öntanımlıdır.

**b** veya **^B**
: Metnin geriye doğru k. ekranına atlar. 1 öntanımlıdır. Yalnızca dosyalarda çalışır, borularda çalışmaz.

**'**
: Son aramanın başladığı yere gider.

**=**
: Geçerli satır numarasını gösterir.

**/kalıp**
: Düzenli ifade için k. eşleşme aranır. 1 öntanımlıdır.

**n**
: Son düzenli ifade için k. eşleşme aranır. 1 öntanımlıdır.

**!komut** veya **:!komut**
: **komut** alt kabukta çalıştırılır.

**v**
: Geçerli satırda metin düzenleyiciyi başlatır. Metin düzenleyicinin adı varsa **VISUAL** yoksa **EDITOR** ortam değişkeninden alınır. İkisi de tanımlı değilse öntanımlı olarak **vi**(1) kullanılır.

**^L**
: Ekranı tazeler.

**:n**
: Sonraki k. dosyaya gider. 1 öntanımlıdır.

**:p**
: Önceki k. dosyaya gider. 1 öntanımlıdır.

**:f**
: Geçerli dosya ismini ve satır numarasını gösterir.

**.**
: Önceki komutu yineler.

## ORTAM DEĞİŞKENLERİ


**more** aşağıdaki ortam değişkenlerini önemser:
**MORE**
: Bu değişkene, tercih edilen seçenekler atanabilir.

**SHELL**
: Kullanımdaki geçerli kabuk (normalde oturum açma sırasında kabuk tarafından belirlenir)

**TERM**
: Ekranı değiştirmek için gerekli uçbirim özelliklerini elde etmek için **more** tarafından kullanılan uçbirim türü.

**VISUAL**
: Kullanıcının tercih ettiği metin düzenleyici. v komut tuşu ile çalıştırılır.

**EDITOR**
: **VISUAL** etkin değilse, kullanıcının tercih ettiği metin düzenleyici.

## GEÇMİŞ


**more** komutu 3.0BSD'de göründü. Bu kılavuz sayfası, şu anda Linux topluluğunda kullanımda olan **more** sürüm 5.19'u (Berkeley 6/29/88) belgelemekte olup, **more** kılavuz sayfasının başka birkaç sürümünün ve kaynak kodunun kapsamlı bir şekilde incelenmesiyle üretildi.
## YAZANLAR


Eric Shienbrood, UC Berkeley.

Altçizmek, tek boşluk eklemek için UCB'den Geoff Peck tarafından değiştirildi.

**-c** seçeneğini ve **MORE** ortam değişkenini eklemek için UCB'den John Foderaro tarafından değiştirildi.
## İLGİLİ BELGELER


**less**(1), **vi**(1)
## GERİBİLDİRİM


Yazılım hatalarını bildirmek için <https://github.com/util-linux/util-linux/issues> altında bir konu açın.
## TEMİNİ


**more** uygulaması util-linux paketiyle gelmekte olup Linux Çekirdeği Arşivinden indirilebilir: <https://www.kernel.org/pub/linux/utils/util-linux/>
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
