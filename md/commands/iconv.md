---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


iconv - belirtilen dosyanın karakter kodlamasını değiştirir
## KULLANIM

* **iconv**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


**iconv** komutu; belirtilen *DOSYA*'daki karakterlerin kodlamasını, başka bir karakter kodlamasına dönüştürür. Sonuç, **--output** seçeneği ile belirtilmediği sürece standart çıktıya gönderilir.

Uzun seçeneklerdeki girdiler zorunlu olsun olmasın kısa seçeneklerde de geçerlidir.
**-f**, **--from-code**=*KODLAMADAN*
: Özgün metin kodlaması belirtilir (örn: ISO-8859-9).

**-t**, **--to-code**=*KODLAMAYA*
: Çıktı için kodlama belirtilir (örn: UTF-8).

**-l**, **--list**
: Bilinen tüm karakter kodlamalarını listeler.

**-c**
: Geçersiz karakterleri çıktıya yazmaz.

**-o**, **--output**=*DOSYA*
: Çıktı için dosya belirtilir.

**-s**, **--silent**
: Uyarılar engellenir.

**--verbose**
: Gelişim bilgisini gösterir.

**?**, **--help**
: Yardım iletisini gösterir ve çıkar.

**--usage**
: Kısa kullanım iletisi gösterilir ve çıkar.

**-V**, **--version**
: Sürüm bilgilerini gösterir ve çıkar.

## ÖRNEK


Metnin karakter kodlamasını ISO-8859-9'dan UTF8'e dönüştürmek için:
```
$ iconv -f ISO-8859-9 -t UTF-8 < eski.metin > yeni.metin
```
## TELİF HAKKI


Telif hakkı © 2022 Free Software Foundation, Inc. Lisans LGPLv2.1+: GNU LGPL sürüm 2.1 veya üstü <http://gnu.org/licenses/lgpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## YAZAN


**iconv**, GNU C Kütüphanesinin bir parçası olarak, Ulrich Drepper tarafından yazılmıştır.

Bu kılavuz sayfası (Türkçe olarak) Nilgün Belma Bugüner tarafından yazılmıştır.
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
