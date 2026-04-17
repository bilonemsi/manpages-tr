---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


sum - bir dosyadaki blok sayısını ve sağlama toplamını basar
## KULLANIM

* **sum**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


Her *DOSYA*'nın BSD sağlama toplamını (16 bit) ve blok sayısını yazar.

*DOSYA* belirtilmezse veya **-** olarak belirtilirse standart girdi okunur.
**-r**
: BSD toplama algoritmasını (öntanımlıdır) kullanır, blok genişliğini 1K alır.

**-s**, **--sysv**
: System V toplama algoritmasını kullanır, blok genişliğini 512 bayt alır

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


Kayvan Aghaiepour ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/sum>
Veya sisteminizde: **info '(coreutils) sum invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
