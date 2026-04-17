---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


autoreconf - Üretilmiş yapılandırma dosyalarını günceller
## KULLANIM

* **autoreconf**

[*SEÇENEK*]... [*DiZiN*]...
## AÇIKLAMA


**autoconf**u (ve **autoheader**, **aclocal**, **automake**, **autopoint** (öncesinde **gettextize**) ve ilgiliyse **libtoolize**) tekrar tekrar çalıştırılarak *DiZiN*lerdeki (`.' öntanımlıdır) ve alt dizinlerdeki GNU Derleme Sistemi dosyaları tek seferde yeniden oluşturulur.

Öntanımlı olarak, mevcut dosyalardan eski olanlar yeniden oluşturulur. Eğer GNU Derleme Sisteminin yeni sürümleri kuruluyorsa, **autoreconf** **--force** seçeneği ile çalıştırılarak bütün dosyalar yeniden oluşturulabilir.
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

**-i**, **--install**
: Kayıp yardımcı dosyaları kopyalar.

**--no-recursive**
: Alt dizinlerdeki dosyalar yeniden oluşturulmaz.

**-s**, **--symlink**
: **-i** ile birlikte, dosyalar yerine sembolik bağları kopyalar.

**-m**, **--make**
: Uygulanabiliyorsa, **./configure && make** yapar.

**-W**, **--warnings**=*SINIF*
: *SINIF* [sözdizimi] girdisi ile belirtilen sınıfa ait uyarıları gösterir.

### Uyarı SINIFları şunlardır:

**'cross'**
: çapraz derleme sorunları

**'gnu'**
: GNU kodlama standartları (gnu ve gnits kodlarında öntanımlı)

**'obsolete'**
: atıl duruma gelmiş özellikler ve oluşumlar (öntanımlı)

**'override'**
: kullanıcı tarafından yeniden tanımlanmış Automake kuralları ve değişkenleri

**'portability'**
: taşınabilirlik sorunları (gnu ve gnits kiplerinde öntanımlı)

**'portability-recursive'**
: iç içe make değişkenleri (**-Wportability** ile öntanımlı)

**'extra-portability'**
: belirsiz araçlarla ilgili ek taşınabilirlik sorunları

**'syntax'**
: sözdizimsel olarak belirsiz yapılar

**'unsupported'**
: desteklenmeyen ve tamamlanmamış özellikler (öntanımlı)

**'all'**
: Bütün uyarılar

**'no-*SINIF*'**
: *SINIF*a ilişkin tüm uyarılar kapatılır

**'none'**
: bütün uyarıları kapatılır

**'error'**
: uyarılar hata sayılır
  Ortam değişkeni **WARNINGS** önemsenir. Diğer yan araçlar başka uyarı türlerini destekliyor olabilir, bu bakımdan all kullanılması önerilir.

### Kütüphane dizinleri:

**-B**, **--prepend-include**=*DiZiN*
: *DiZiN* olarak verilen dizini arama yolunun önüne ekler.

**-I**, **--include**=*DiZiN*
: *DiZiN* olarak verilen dizini arama yolunun sonuna ekler.
  Ortam değişkenleri **AUTOM4TE**, **AUTOCONF**, **AUTOHEADER**, **AUTOMAKE**, **AUTOPOINT**, **GTKDOCIZE**, **INTLTOOLIZE**, **LIBTOOLIZE**, **M4** ve **MAKE** önemsenir.

## YAZAN


David J. MacKenzie ve Akim Demaille tarafından yazılmıştır.
## GERİBİLDİRİM


Lütfen, böcekleri ve hataları <bug-autoconf (at) gnu.org> adresine bildirin.
GNU Autoconf sayfası: <http://www.gnu.org/software/autoconf/>
GNU yazılımları genel kullanım yardımı: <http://www.gnu.org/gethelp/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+/Autoconf: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html>, <http://gnu.org/licenses/exceptions.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**autoconf**(1), **autoheader**(1), **automake**(1), **autoscan**(1), **autoupdate**(1), **config.guess**(1), **config.sub**(1), **ifnames**(1), **libtool**(1).

**autoreconf** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** ve **autoreconf** yazılımları düzgün bir şekilde sisteminizde mevcutsa,

**info autoreconf**

komutu ile bu kılavuzu görüntüleyebilirsiniz.
## ÇEVİREN


© 2004 Mehmet Büyüközer
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
