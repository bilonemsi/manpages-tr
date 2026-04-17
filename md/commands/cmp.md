---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


cmp - iki dosyayı bayt bayt karşılaştırır
## KULLANIM

* **cmp**

[*SEÇENEK*]... *DOSYA1* [*DOSYA2* [*ATLA1* [*ATLA2*]]]
## AÇIKLAMA


**cmp** iki dosyayı bayt bayt karşılaştırır.

Seçimlik *ATLA1* ve *ATLA2* her dosyanın başlangıcından itibaren atlanacak bayt sayısını belirtmekte kullanılır (öntanımlı olarak sıfırdır).

Uzun seçeneklerdeki zorunlu girdiler kısa seçenekler için de zorunludur.
**-b**, **--print-bytes**
: Farklı baytları) basar.

**-i**, **--ignore-initial**=*ATLA*
: Her iki dosyadan ilk *ATLA* bayt atlanır.

**-i**, **--ignore-initial**=*ATLA1**:ATLA2*
: *DOSYA1*'den ilk *ATLA1* bayt ve *DOSYA2*'den ilk *ATLA2* bayt atlanır.

**-l**, **--verbose**
: Bayt sayısı ve farklı bayt değerleri çıktılanır.

**-n**, **--bytes**=*SINIR*
: En fazla *SINIR* bayt karşılaştırılır.

**-s**, **--quiet**, **--silent**
: Tüm normal çıktı engellenir.

**--help**
: Kullanım bilgisini görüntüler ve çıkar.

**-v**, **--version**
: Sürüm bilgisini görüntüler ve çıkar.
  *ATLA* değerlerine eklenen birimlere uyulur: kB 1000, K 1024, MB 1,000,000, M 1,048,576, GB 1,000,000,000, G 1,073,741,824 ve T, P, E, Z, Y için aynı biçimde devam eder.
  Herhangi bir *DOSYA* yerine '-' verilirse ya da belirtilmezse standart girdi okunur. Çıkış durumu girdiler aynı ise 0, farklı ise 1, hata oluşursa 2 olur.

## YAZAN


Torbjorn Granlund ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


Yazılım hataları için: <bug-diffutils (at) gnu.org>
GNU diffutils sayfası: <https://www.gnu.org/software/diffutils/>
GNU yazılımları yardımı için: <https://www.gnu.org/software/gethelp.html>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**diff**(1), **diff3**(1), **sdiff**(1)

**cmp** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** ve **cmp** yazılımları düzgün bir şekilde sisteminizde mevcutsa,

**info cmp**

komutu ile bu kılavuzu görüntüleyebilirsiniz.
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
