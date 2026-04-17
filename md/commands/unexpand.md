---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


unexpand - boşlukları sekmelerle değiştirir
## KULLANIM

* **unexpand**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


Her *DOSYA*nın içindeki boşlukları sekmelerle değiştirip standart çıktıya basar.

*DOSYA* verilmezse ya da - olarak verilirse standart girdi okunur.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**-a**, **--all**
: Tüm boşlukları dikkate alır, yalnızca baştaki boşlukları değil

**--first-only**
: Yalnızca baştaki boşlukları değiştirir (**-a** seçeneğini geçersiz kılar).

**-t**, **--tabs=***SAYI*
: Sekmeler 8 değil *SAYI* karakter olarak ele alınır (**-a** seçeneğini de uygular).

**-t**, **--tabs=***LİSTE*
: Sekme durakları için virgül ayraçlı *LİSTE* kullanılır. Açıkça belirtilen son sekme durağından sonra kullanılacak sekme boyunu belirtmek için son belirtilen sekme konumunun başına '/' konabilir. Ayrıca, kalan sekme duraklarını ilk sütun yerine belirtilen son sekme durağına göre hizalamak için bir '+' öneki de kullanılabilir.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**expand**(1)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/unexpand>
Veya sisteminizde: **info '(coreutils) unexpand invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
