---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


autoheader - configure betiği için bir şablon başlığı oluşturur
## KULLANIM

* **autoheader**

[*SEÇENEK*]... [*ŞABLON-DOSYA*]
## AÇIKLAMA


Kullanılacak '*configure*' betiği için C '#define' ifadelerinden oluşan bir şablon dosyası oluşturur. Bunu gerçekleştirmek için, *şablon-dosya*, varsa '*configure.ac*', yoksa '*configure.in*' taranır.
### İşlem kipleri:

**-h**, **--help**
: Bu yardım metnini basar ve çıkar.

**-V**, **--version**
: Sürüm bilgilerini basar ve çıkar.

**-v**, **--verbose**
: İşlemi ayrıntılı raporlar.

**-d**, **--debug**
: Geçici dosyalar kaldırılmaz.

**-f**, **--force**
: Tüm dosyalar eski sürüm kabul edilir.

**-W**, **--warnings**=*SINIF*
: *SINIF* [sözdizimi] girdisi ile belirtilen sınıfa ait uyarıları gösterir.

### Uyarı SINIFları şunlardır:

**'cross'**
: çapraz derleme sorunları

**'gnu'**
: GNU kodlama standartları (gnu ve gnits kipleri öntanımlıdır)

**'obsolete'**
: atıl duruma gelmiş oluşumlar veya yapılar

**'override'**
: kullanıcı tarafından yeniden tanımlanmış Automake kuralları ve değişkenleri

**'portability'**
: taşınabilirlik sorunları

**'portability-recursive'**
: iç içe Make değişkenleri (**-Wportability** ile öntanımlı)

**'extra-portability'**
: belirsiz araçlarla ilgili ek taşınabilirlik sorunları

**'syntax'**
: sözdizimsel olarak belirsiz yapılar (öntanımlı)

**'unsupported'**
: desteklenmeyen veya tamamlanmamış özellikler (öntanımlı)

**'all'**
: bütün uyarılar

**'no-*SINIF*'**
: *SINIF*a ilişkin tüm uyarıları kapatır.

**'none'**
: bütün uyarıları kapatır

**'error'**
: uyarılar hata sayılır

### Kütüphane dizinleri:

**-B**, **--prepend-include**=*DiZiN*
: Belirtilen *DiZiN* arama yolunun önüne eklenir.

**-I**, **--include**=*DiZiN*
: Belirtilen *DiZiN* arama yolunun sonuna eklenir.

## YAZAN


Roland McGrath ve Akim Demaille tarafından yazılmıştır.
## GERİBİLDİRİM


Lütfen, böcekleri ve hataları <bug-autoconf (at) gnu.org> adresine bildirin.
GNU Autoconf sayfası: <http://www.gnu.org/software/autoconf/>
GNU yazılımları genel kullanım yardımı: <http://www.gnu.org/gethelp/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+/Autoconf: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html>, <http://gnu.org/licenses/exceptions.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**autoconf**(1), **automake**(1), **autoreconf**(1), **autoupdate**(1), **autoscan**(1), **config.guess**(1), **config.sub**(1), **ifnames**(1), **libtool**(1).

**autoheader** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** ve **autoheader** yazılımları düzgün bir şekilde sisteminizde mevcutsa,

**info autoheader**

komutu ile bu kılavuzu görüntüleyebilirsiniz.
## ÇEVİREN


© 2004 Can Kavaklıoğlu
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
