---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


sync - yazma tamponlarını kalıcı depolara eşzamanlar
## KULLANIM

* **sync**

[*SEÇENEK*] [*DOSYA*]...
## AÇIKLAMA


Yazma tamponlarının kalıcı depolara tamamen yazılmasını sağlar.

Bir veya daha fazla *DOSYA* belirtilirse yalnızca onlarla igili tamponların tamamen yazılmasını sağlar.
**-d**, **--data**
: Yalnızca dosya verisi yazılır, metaveriler değil.

**-f**, **--file-system**
: Dosyaları içeren dosya sistemlerine yazar.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## BÖRTÜBÖCEK


Kalıcılık garantileri sisteme göre değişir. Bazı sistemler verinin diske yazılmasını beklemez. Linux'un güncel sürümlerinde bu sorun yoktur. Daha fazla bilgi için sistem çağrılarının kılavuz sayfalarına bakılabilir.
## YAZAN


Jim Meyering ve Giuseppe Scrivano tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**fdatasync**(2), **fsync**(2), **sync**(2), **syncfs**(2)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/sync>
Veya sisteminizde: **info '(coreutils) sync invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
