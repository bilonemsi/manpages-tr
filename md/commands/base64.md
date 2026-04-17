---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


base64 - veriyi base64 kodlar veya kodunu çözer ve standart çıktıya basar
## KULLANIM

* **base64**

[*SEÇENEK*]... [*DOSYA*]
* **base64**
**--decode** [*SEÇENEK*]... [*DOSYA*]
## AÇIKLAMA


**base64**, *DOSYA* veya standart girdiyi base64 kodlar veya kodunu çözer ve standart çıktıya basar.

*DOSYA* belirtilmezse veya - verilirse standart girdi okunur.

Uzun seçeneklerdeki zorunlu girdiler kısa seçenekler için de zorunludur.
**-d**, **--decode**
: Verinin kodunu çözer.

**-i**, **--ignore-garbage**
: Kodu çözerken abecesel olmayan karakterleri yoksayar.

**-w**, **--wrap**=*SÜTUN*
: Kodlanan satırları *SÜTUN* karakterle sınırlar (öntanımlı 76). Satır genişliğini sınırlamayı iptal etmek için 0 kullanınız.

**--help**
: Bu yardım metnini basar ve çıkar.

**--version**
: Sürüm bilgilerini basar ve çıkar.
  Veri RFC 4648'de açıklandığı gibi base64 abecesine göre kodlanır. Kod çözme sırasında girdi, resmi base64 abecesinin baytlarına ek olarak satırsonu karakterleri de içerebilir. Kodlanmış akımı içindeki abecesel olmayan karakterlerden arındırmak için **--ignore-garbage** seçeneğini kullanınız.

## YAZAN


Simon Josefsson tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/base64>
Veya sisteminizde: **info '(coreutils) base64 invocation'**
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
