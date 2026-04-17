---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


comm - sıralanmış iki dosyayı satır satır karşılaştırır
## KULLANIM

* **comm**

[*SEÇENEK*]... *DOSYA1* *DOSYA2*
## AÇIKLAMA


Sıralanmış *DOSYA1* ve *DOSYA2* dosyalarını satır satır karşılaştırır.

*DOSYA1* veya *DOSYA2* (ikisi birden değil) yerine '-' belirtilmişse standart girdi okunur.

Seçenek verilmeksizin, üç sütunlu çıktı üretir. Birinci sütun *DOSYA1*'e özgü (*DOSYA2*'de olmayan) satırları, ikinci sütun *DOSYA2*'ye özgü (*DOSYA1*'de olmayan) satırları, son sütun ise her iki dosyada ortak olan satırları içerir.
**-1**
: *DOSYA1*'e özgü satırları (1. sütunu) yoksayar.

**-2**
: *DOSYA2*'ye özgü satırları (2. sütunu) yoksayar.

**-3**
: Her iki dosyada ortak olan satırları (3. sütunu) yoksayar.

**--check-order**
: tüm girdi satırları eşleştirilebilir olsa bile, girdi doğru sıralanmış mı diye bakar

**--nocheck-order**
: girdi doğru sıralanmış mı diye bakmaz

**--output-delimiter**=*DiZGE*
: *DiZGE* içeren sütunlar diğerlerinden ayrılır

**--total**
: özet çıktılar

**z**, **--zero-terminated**
: satırın sonuna satır sonu karakteri değil boş karakter (NUL) konur

**--help**
: Bu yardım iletisini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini gösterir ve çıkar.

**Ek bilgi:**
: Karşılaştırmalarda '**LC_COLLATE**' ile belirtilen kurallara uyulur.

## ÖRNEKLER

* "comm

Sadece her iki dosyada ortak olan satırlar basılır.
* "comm
Sadece her iki dosyada ortak olmayan satırlar basılır.
## YAZAN


Richard Stallman ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**join**(1), **uniq**(1)
GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/comm>
Veya sisteminizde: **info '(coreutils) comm invocation'**
## ÇEVİREN


© 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
