---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


nl - dosya satırlarını numaralar
## KULLANIM

* **nl**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


Satır başlarına satır numarası koyarak her *DOSYA*yı standart çıktıya yazdırır.

*DOSYA* adı verilmemişse veya - olarak verilmişse, standart girdiden okur.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**-b**, **--body-numbering=***TARZ*
: Satırlar numaralanırken *TARZ* kullanılır.

**-d**, **--section-delimiter=***kk*
: Mantıksal sayfaları ayırırken *kk* kullanılır.

**-f**, **--footer-numbering=***TARZ*
: Dipnot satırları numaralanırken *TARZ* kullanılır.

**-h**, **--header-numbering=***TARZ*
: Başlık satırları numaralanırken *TARZ* kullanılır.

**-i**, **--line-increment=***SAYI*
: Satır numarası artış miktarı.

**-l**, **--join-blank-lines=***SAYI*
: *SAYI* boş satırlık gruplar bir satır sayılır.

**-n**, **--number-format=***BİÇEM*
: Satır numaralarını *BİÇEM*'e göre yazar.

**-p**, **--no-renumber**
: Bölümlerde satır numaralarını baştan başlatmaz.

**-s**, **--number-separator=***DİZGE*
: Satır numarasının ardına *DİZGE* ekler (mümkünse).

**-v**, **--starting-line-number=***SAYI*
: Her bölümün ilk satır numarası.

**-w**, **--number-width=***SAYI*
: Satır numarası genişliğini *SAYI* yapar.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.
  Aksi belirtilmedikçe öntanımlı olarak kullanılan seçenekler: **-bt -d**'\:' **-fn -hn -i1 -l1 -n**'rn' **-s**<TAB> **-v1 -w6**
  *KK*, mantıksal sayfaları ayırmak için kullanılan iki ayraç karakteridir. İkinci karakter verilmemişse : kabul edilir. GNU eklentisi olarak iki karakterden fazla karakter belirtmek mümkün kılınmıştır, ayrıca bölüm eşleşmesini iptal etmek için boş dizge de belirtilebilir (**-d**' ').

### TARZ şunlardan biri olmalıdır:

**a**
: bütün satırları numaralandırır

**t**
: sadece boş olmayan satırları numaralandırır

**p*İFADE***
: sadece *İFADE* düzenli ifadesi ile eşleşen satırları numaralandırır

### BİÇEM şunlardan biri olmalıdır:

**ln**
: sola dayalı yazdırır, numaraların başlarına sıfır koymaz

**rn**
: sağa dayalı yazdırır, numaraların başlarına sıfır koymaz

**rz**
: sağa dayalı yazdırır, numaraların başlarına sıfır koyar

## YAZAN


Scott Bartram ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/nl>
Veya sisteminizde: **info '(coreutils) nl invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
