---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


csplit - bir dosyayı bağlamsal satırlara göre bölümlere ayırır
## KULLANIM

* **csplit**

[*SEÇENEK*]... *DOSYA İFADE*...
## AÇIKLAMA


Bir *DOSYA*yı verilen *İFADE*ye göre 'xx01', 'xx02', 'xxnn' şeklinde parçalara ayırır ve her bir parçanın bayt sayısını standart çıktıya yazar.

*DOSYA* olarak - belirtilmişse standart girdi okunur.

Uzun seçenekler için zorunlu olan girdiler, kısa seçenekler için de zorunludur.
**-b**, **--suffix-format**=*BİÇEM*
: %02d yerine **sprintf** *BİÇEM*i kullanılır.

**-f**, **--prefix***=ÖNEK*
: 'xx' yerine *ÖNEK* kullanılır.

**-k**, **--keep-files**
: Hata olması durumunda çıktı dosyaları silinmez.

**-n**, **--digits***=BASAMAK*
: 2 basamak yerine belirilen sayıda basamak kullanılır.

**-s**, **--quiet**, **--silent**
: Çıktı dosyalarının boyutları standart çıktıya basılmaz.

**-z**, **--elide-empty-files**
: Boş çıktı dosyaları silinir.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

### İFADE aşağıdakilerden biri olabilir:

**TAMSAYI**
: Belirtilen satır numarası hariç yukarısını kopyalar.

**/*DÜZİFD*/[*KONUM*]**
: Eşleşen satır hariç yukarısını kopyalar.

**%*DÜZİFD*%[ *KONUM*]**
: Eşleşen satırın sonrasına atlar.

**{*TAMSAYI*}**
: Önceki *İFADE*yi belirtilen sayıda tekrarlar.

**{*}**
: Önceki *İFADE*yi mümkün olduğunca tekrarlar.
  KONUM ile satır numarası belirtilirken önüne `+' ya da `-' gelmelidir.

## YAZAN


Stuart Kemp ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/csplit>
Veya sisteminizde: **info '(coreutils) csplit invocation'**
## ÇEVİREN


© 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
