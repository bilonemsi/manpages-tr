---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


autoscan - Öncü bir configure.in üretir
## KULLANIM

* **autoscan**

[*SEÇENEK*]... [*KAYNAKDiZiNi*]
## AÇIKLAMA


Belirtilmişse *KAYNAKDiZiNi* olarak verilen dizinin altındaki dizinleri kapsayacak şekilde, verilmediyse komutun çalıştırıldığı dizinin altındaki dosyaları inceler. Kaynak dosyalarında genel taşınabilirlik sorunları bakımından arama yapar, '*configure.ac*'nin eksiksizliğini denetler ve paketin '*configure.ac*' dosyasının öncüsü olan '*configure.scan*' dosyasını oluşturur.
### Seçenekler:

**-h**, **--help**
: Bu yardım metnini basar ve çıkar.

**-V**, **--version**
: Sürüm bilgilerini basar ve çıkar.

**-v**, **--verbose**
: İşlemi ayrıntılı raporlar.

**-d**, **--debug**
: Geçici dosyalar kaldırılmaz.

### Kütüphane dizinleri:

**-B**, **--prepend-include**=*DiZiN*
: *DiZiN* olarak verilen dizini arama yolunun önüne ekler.

**-I**, **--include**=*DiZiN*
: *DiZiN* olarak verilen dizini arama yolunun sonuna ekler.

## YAZAN


David J. MacKenzie ve Akim Demaille tarafından yazılmıştır.
## GERİBİLDİRİM


Lütfen, böcekleri ve hataları <bug-autoconf (at) gnu.org> adresine bildirin.
GNU Autoconf sayfası: <http://www.gnu.org/software/autoconf/>
GNU yazılımları genel kullanım yardımı: <http://www.gnu.org/gethelp/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+/Autoconf: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html>, <http://gnu.org/licenses/exceptions.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**autoconf**(1), **automake**(1), **autoheader**(1), **autoreconf**(1), **autoupdate**(1), **config.guess**(1), **config.sub**(1), **ifnames**(1), **libtool**(1).

**autoscan** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** ve **autoscan** yazılımları düzgün bir şekilde sisteminizde mevcutsa,

**info autoscan**

komutu ile bu kılavuzu görüntüleyebilirsiniz.
## ÇEVİREN


© 2004 Mehmet Büyüközer
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
