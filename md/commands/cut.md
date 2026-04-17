---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


cut - dosyaların her satırından belli bölümleri siler
## KULLANIM

* **cut**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


Her *DOSYA*daki belirtilen satır parçalarını standart çıktıya basar.

*DOSYA* belirtilmemişse veya '-' belirtilmişse standart girdi okunur.

Uzun seçenekler için zorunlu olan girdiler, kısa seçenekler için de zorunludur.
**-b**, **--bytes***=LİSTE*
: Sadece belirtilen *LİSTE*deki baytlar seçilir.

**-c**, **--character***=LİSTE*
: Sadece belirtilen *LİSTE*deki karakterler seçilir.

**-d**, **--delimiter***=AYRAÇ*
: Alanları sınırlamak için sekme karakteri yerine *AYRAÇ* kullanılır.

**-f**, **--fields***=LİSTE*
: Sadece belirtilen *LİSTE*deki alanlar seçilir; ayrıca **-s** seçeneği belirtilmedikçe, ayraç karakteri içermeyen her satır basılır.

**-n**
: Yok sayılır.

**--complement**
: Seçilen baytlar, karakterler ve alanlar birbirlerini tamamlar.

**-s**, **--only-delimited**
: Ayraç içermeyen satırları basmaz.

**--output-delimiter***=DİZGE*
: Çıktı ayracı olarak *DİZGE* kullanılır, öntanımlı olarak girdi ayracı kullanılır.

**-z**, **--zero-terminated**
: Satır sonu karakteri (\n) yerine NUL (\0) kullanılır.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.
  **-b**, **-c** veya **-f** seçeneklerinden yalnız ve yalnız biri kullanılır. Her *LİSTE* ya bir aralıktan ya da virgüllerle ayrılmış birçok aralıktan oluşur. Seçilen girdi okunduğu sırada yazılır ve sadece bir kere yazılır. Her aralık şunlardan biri olabilir:

**N**
: 1'den başlayarak, N'inci bayt, karakter veya alan.

**N-**
: N'inciden başlayarak satır sonuna kadar, bayt, karakter veya alan.

**N-M**
: N'inciden M'inciye kadar M'inci dahil bayt, karakter veya alan.

**-M**
: İlkinden M'inciye kadar M'inci dahil bayt, karakter veya alan.

## YAZAN


David M. Ihnat, David MacKenzie ve Jim Meyering tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/cut>
Veya sisteminizde: **info '(coreutils) cut invocation'**
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
