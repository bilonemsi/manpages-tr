---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


tee - standart girdiyi dosyaya ve standart çıktıya kopyalar
## KULLANIM

* **tee**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


Standart girdiyi verilen *DOSYA*lara ve ayrıca standart çıktıya kopyalar.
**-a**, **--append**
: *DOSYA*ların üzerine yazmaz sonuna ekler.

**-i**, **--ignore-interrupts**
: Kesme sinyallerini yok sayar.

**-p**
: Borulara yazmadığı durumda hataları yakalar.

**--output-error**[=*KİP*]
: *KİP* yazma hatalarında çıktının davranışını belirler:

**warn**
: Her türlü çıktıyı yazarken hataları teşhis eder.

**warn-nopipe**
: Borular hariç çıktıyı yazarken hataları teşhis eder.

**exit**
: Her türlü çıktıyı yazarken hata olursa çıkar.

**exit-nopipe**
: Borular hariç çıktıyı yazarken hata olursa çıkar.


**-p** seçeneği için **warn-nopipe** öntanımlı *KİP*tir. **--output-error** için bir *KİP* belirtilmediği durumda bir boruya yazarken hata oluşursa hemen çıkar, diğer durumlarda ise oluşan hatayı teşhis eder.
**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


Mike Parker, Richard M. Stallman ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/tee>
Veya sisteminizde: **info '(coreutils) tee invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
