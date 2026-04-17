---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


autoconf - configure betiğini üretir
## KULLANIM

* **autoconf**

[*SEÇENEK*]... [*ŞABLON-DOSYA*]
## AÇIKLAMA


Verilmişse *ŞABLON-DOSYA*'dan, verilmemişse, varsa *configure.ac*'den, yoksa *configure.in*'den **configure** betiğini oluşturur. Çıktı, *ŞABLON-DOSYA* verilmişse standart çıktıya, verilmemişse **configure** dosyasına yollanır.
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

**-o**, **--output=***DOSYA*
: Çıktıyı *DOSYA*'ya kaydeder (Öntanımlı olarak standart çıktıya yazılır).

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
: iç içe Make değişkenleri (**-Wportability** ile öntanımlı)

**'extra-portability'**
: belirsiz araçlarla ilgili ek taşınabilirlik sorunları

**'syntax'**
: sözdizimsel olarak belirsiz yapılar (öntanımlı)

**'unsupported'**
: desteklenmeyen ve tamamlanmamış özellikler (öntanımlı)

**'all'**
: Bütün uyarılar

**'no-*SINIF*'**
: *SINIF*a ilişkin tüm uyarılar kapatılır

**'none'**
: bütün uyarıları kapatılır
  Ortam değişkenleri '**M4**' ve '**WARNINGS**' önemsenir.

### Kütüphane dizinleri:

**-B**, **--prepend-include**=*DiZiN*
: *DiZiN* olarak verilen dizini arama yolunun önüne ekler.

**-I**, **--include**=*DiZiN*
: *DiZiN* olarak verilen dizini arama yolunun sonuna ekler.

### İzleme:

**-t**, **--trace**=*MAKRO*[:*BiÇEM*]
: *MAKRO* çağrılarının listesini gösterir.

**-i**, **--initialization**
: Autoconf'un ilklendirme süreci de izlenir.
  İzleme kipinde hiçbir yapılandırma betiği oluşturulmaz. *BiÇEM* için `$f:$l:$n:$%' öntanımlıdır; *BiÇEM* hakkında daha fazla bilgi için **autom4te --help**' yazınız.

## YAZAN


David J. MacKenzie ve Akim Demaille tarafından yazılmıştır.
## GERİBİLDİRİM


Lütfen, böcekleri ve hataları <bug-autoconf (at) gnu.org> adresine bildirin.
GNU Autoconf sayfası: <http://www.gnu.org/software/autoconf/>
GNU yazılımları genel kullanım yardımı: <http://www.gnu.org/gethelp/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+/Autoconf: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html>, <http://gnu.org/licenses/exceptions.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**automake**(1), **autoreconf**(1), **autoheader**(1), **autoscan**(1), **autoupdate**(1), **config.guess**(1), **config.sub**(1), **ifnames**(1), **libtool**(1).

**autoconf** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** ve **autoconf** yazılımları düzgün bir şekilde sisteminizde mevcutsa,

**info autoconf**

komutu ile bu kılavuzu görüntüleyebilirsiniz.
## ÇEVİREN


© 2004 Can Kavaklıoğlu
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
