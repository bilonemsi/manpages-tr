---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


readlink - bir sembolik bağın değerini gösterir
## KULLANIM

* **readlink**

[*SEÇENEK*]... *DOSYA*...
## AÇIKLAMA


Bir sembolik bağın değerini standart çıktıda gösterir.
**-f**, **--canonicalize**
: Verilen yolun bileşenlerinde yer alan her sembolik bağı ardışık olarak takip eder; fakat son bileşen mevcut olmalıdır.

**-e**, **--canonicalize-existing**
: Verilen yolun bileşenlerinde yer alan her sembolik bağı ardışık olarak takip eder; tüm bileşenler mevcut olmalıdır.

**-m**, **--canonicalize-missing**
: Verilen yolun bileşenlerinde yer alan her sembolik bağı ardışık olarak takip eder; tüm bileşenlerin mevcut olması gerekmez.

**-n**, **--no-newline**
: Çıktının sonuna satır sonu eklemez.

**-q**, **--quiet**
: Pek çok hata iletisini göstermez.

**-s**, **--silent**
: Pek çok hata iletisini göstermez.

**-v**, **--verbose**
: Hata iletilerini gösterir.

**-z**, **--zero**
: Çıktı satırları satır sonu ile değil boş (\0) karakterle sonlandırılır.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


Dmitry V. Levin tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**readlink**(2), **realpath**(1), **realpath**(3)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/readlink>
Veya sisteminizde: **info '(coreutils) readlink invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
