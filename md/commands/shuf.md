---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


shuf - satırları rasgele karar
## KULLANIM

* **shuf**

[*SEÇENEK*]... *SON*
* **shuf**
**-e** [*SEÇENEK*]... *DEĞİŞTİRGE*
* **shuf**
**-i** *İLK-SON* [*SEÇENEK*]...
## AÇIKLAMA


Girdi satırlarını rasgele (kart destesi gibi) kararak standart çıktıya yazar.

*DOSYA* belirtilmezse veya - verilirse standart girdi okunur.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**-e**, **--echo**
: Her *DEĞİŞTİRGE* bir girdi satırı olarak ele alınır.

**-i**, **--input-range=***İLK-SON*
: *İLK*ten *SON*a kadar her numara bir girdi satırı olarak ele alınır

**-n**, **--head-lines=***SAYI*
: En fazla *SAYI* satır çıktılanır.

**-o**, **--output=***DOSYA*
: Sonuç standart çıktı yerine *DOSYA*ya yazılır.

**--random-source=***DOSYA*
: Rasgele baytları *DOSYA*dan okur (öntanımlı: */dev/urandom*).

**-r**, **--repeat**
: Çıktı satırları yinelenebilir.

**-z**, **--zero-terminated**
: Satırların sonuna satırsonu değil boş karakter (`\0') ekler.

**--help**
: Yardım iletisini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini gösterir ve çıkar.

## YAZAN


Paul Eggert tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/shuf>
Veya sisteminizde: **info '(coreutils) shuf invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
