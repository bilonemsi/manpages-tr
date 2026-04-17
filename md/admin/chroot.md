---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


chroot - özel kök dizini ile komut ya da etkileşimli kabuk çalıştırır
## KULLANIM

* **chroot**

[ *SEÇENEK* ] *YENİ-KÖK-DİZİN* [ *KOMUT* [*DĞŞ*]...]
* **chroot**
*SEÇENEK*
## AÇIKLAMA


Kök dizinini *YENİ-KÖK-DİZİN* yaparak *KOMUT*'u çalıştırır.
**--groups**=*GRUPLAR*
: Temel gruplar g1,g2,..,gN biçeminde belirtilir.

**--userspec**=*KULLANICI*:*GRUP*
: Kullanılacak kullanıcı ve grup (isim veya sayısal) belirtilir.

**--skip-chdir**
: Çalışılan dizini kök dizin ('/') haline getirmez.

**--help**
: Yardım metnini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini basar ve çıkar.
  Bir *KOMUT* verilmez ise, **"$SHELL" -i** çalıştırılır. (öntanımlı değer: **/bin/sh -i**)

## YAZAN


Roland McGrath tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**chroot**(2)
GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/chroot>
Veya sisteminizde: **info '(coreutils) chroot invocation'**
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
