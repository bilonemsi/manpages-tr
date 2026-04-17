---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


mkfifo - FIFO'lar (isimli borular) oluşturur
## KULLANIM

* **mkfifo**

[*SEÇENEK*]... *İSİM*...
## AÇIKLAMA


*İSİM* ile belirtilen isimli boruları (FIFO'lar) oluşturur.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**-m**, **--mode=***KİP*
: Erişim izinlerini **chmod**(1)'un yaptığı gibi ayarlar. *KİP* a=rw gibi ya da izin maskesi olarak değil sayısal olarak verilmelidir.

**-Z**
: SELinux güvenlik bağlamına öntanımlı türü atar.

**--context**[=*BAĞLAM*]
: *BAĞLAM* belirtilmişse, SMACK veya SELinux güvenlik bağlamına bunu atar, belirtilmemişse **-Z** seçeneği gibidir.

**--help**
: Yardım metnini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**mkfifo**(3)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/mkfifo>
Veya sisteminizde: **info '(coreutils) mkfifo invocation'**
## ÇEVİREN


© 2004, 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
