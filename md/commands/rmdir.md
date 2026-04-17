---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


rmdir - boş dizinleri siler
## KULLANIM

* **rmdir**

[*SEÇENEK*]... [*DİZİN*]...
## AÇIKLAMA


*DİZİN*(ler)i boşsa siler.
**--ignore-fail-on-non-empty**
: Dizinlerin boş olmadığı durumlarda meydana gelen hataları yok sayar.

**-p**, **--parents**
: Verilen dizini kaldırır ve daha sonra dizinin yolu üzerindeki diğer dizinleri de silmeye çalışır. Örneğin: **rmdir -p a/b/c** komutu `*a/b/c*' dizinini sildikten sonra `*a/b*' dizinini ve sonra da `*a*' dizinini silmeye çalışır. Yani bu komut **rmdir a/b/c a/b a** komutu ile aynıdır.

**-v**, **--verbose**
: İşlem yapılan her dizin için tanı bilgisi çıktılar.

**--help**
: Yardım metnini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**rmdir**(2)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/rmdir>
Veya sisteminizde: **info '(coreutils) rmdir invocation'**
## ÇEVİREN


© 2003, 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
