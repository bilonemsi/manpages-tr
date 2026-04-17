---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


basename - dosya isimlerinden dizin ve soneki ayırır
## KULLANIM

* **basename**

*İSİM* [*SONEK*]
* **basename**
*SEÇENEK*... *İSİM*...
## AÇIKLAMA


Dizin bileşenlerini silerek *İSİM*'i basar. Belirtilmişse, dosya *SONEK*'ini de kaldırır.
**-a**, **--multiple**
: Çok sayıda girdi kabul eder ve her biri *İSİM* olarak ele alınır.

**-s**, **--suffix**=*SONEK*
: Dosya soneklerinden belirtilen *SONEK* kaldırılır; **-a** seçeneği uygulanır.

**-z**, **--zero**
: Çıktı satırları satırsonu karakteri ile değil sıfırıncı karakterle sonlandırılır.

**--help**
: Bu yardım metnini basar ve çıkar.

**--version**
: Sürüm bilgilerini basar ve çıkar.

## ÖRNEKLER

**basename /usr/bin/sort**
: "sort" çıktılanır.

**basename include/stdio.h .h**
: "stdio" çıktılanır.

**basename -a any/str1 any/str2**
: "str1" ve ardından "str2" çıktılanır.

## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**dirname**(1), **readlink**(1)
GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/basename>
Veya sisteminizde: **info '(coreutils) basename invocation'**
## ÇEVİREN


© 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
