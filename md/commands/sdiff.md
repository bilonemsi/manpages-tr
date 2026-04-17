---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


sdiff - dosya farklarını yanyana birleştirir
## KULLANIM

* **sdiff**

[*SEÇENEK*]... *DOSYA1 DOSYA2*
## AÇIKLAMA


*DOSYA1* ve *DOSYA2* arasındaki farkları yanyana birleştirir.

Uzun seçeneklerdeki zorunlu girdiler kısa seçenekler için de zorunludur.
**-o**, **--output=***DOSYA*
: Çıktıyı *DOSYA*ya gönderirken etkileşimli işlem yapar.

**-i**, **--ignore-case**
: Dosyaların içinde harf büyüklükleri önemsenmez.

**-E**, **--ignore-tab-expansion**
: Sekme genişletmesinden kaynaklanan değişiklikler önemsenmez.

**-Z**, **--ignore-trailing-space**
: Satır sonundaki boşluklar önemsenmez.

**-b**, **--ignore-space-change**
: Boşluk miktarındaki değişiklikler önemsenmez.

**-W**, **--ignore-all-space**
: Boşluklar önemsenmez.

**-B**, **--ignore-blank-lines**
: Boş satırlar dikkate alınmaz.

**-I**, **--ignore-matching-lines=***KALIP*
: *KALIP* ile eşleşen satırlardaki değişiklikler yok sayılır.

**--strip-trailing-cr**
: Girdideki satırbaşı karakterlerini ayıklar.

**-a**, **--text**
: Bütün dosyalar metin dosyası olarak kabul edilir.

**-w**, **--width**[=*SAYI*]
: Çıktı genişliği en fazla *SAYI* (belirtilmezse 130) karakter olur.

**-l**, **--left-column**
: Yanyana çıktılama biçiminde ortak satırlardan sadece soldakini basar.

**-s**, **--suppress-common-lines**
: Yanyana çıktılama biçiminde ortak satırlar çıktılanmaz.

**-t**, **--expand-tabs**
: Çıktılarken sekmeleri boşluklara çevirir.

**--tabsize**[=*SAYI*]
: *SAYI* (belirtilmezse 8) karakterlik sekmeler kullanılır.

**-d**, **--minimal**
: En küçük değişikliği bile bulmak için zor yolu dener.

**--H**, **--speed-large-files**
: Pek çok küçük değişikliğe sahip büyük dosyaların karşılaştırılmasında işlemini hızlandırmak için buluşsal yöntemler (heuristics) kullanılır.

**--diff-program**=*UYGULAMA*
: Dosyaları karşılaştırmak için *UYGULAMA* kullanılır.

**--help**
: Yardım metnini görüntüler ve çıkar.

**-v**, **--version**
: Sürüm bilgilerini görüntüler ve çıkar.
  *DOSYA* olarak '-' verilmişse standart girdi okunur. Girdiler aynı ise çıkış durumu 0, farklıysa 1, sorun varsa 2'dir.

## YAZAN


Thomas Lord tarafından yazılmıştır.
## GERİBİLDİRİM


Yazılım hataları için: <bug-diffutils (at) gnu.org>
GNU diffutils sayfası: <https://www.gnu.org/software/diffutils/>
GNU yazılımları yardımı için: <https://www.gnu.org/software/gethelp.html>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**cmp**(1), **diff**(1), **diff3**(1).

**sdiff** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** ve **sdiff** yazılımları düzgün bir şekilde sisteminizde mevcutsa,

**info sdiff**

komutu ile bu kılavuzu görüntüleyebilirsiniz.
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
