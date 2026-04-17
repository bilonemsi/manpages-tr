---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


ptx - dosya içeriğini karılmış olarak basar
## KULLANIM

* **ptx**

[*SEÇENEK*]... [*GİRDİ*]... (**-G** olmaksızın)
* **ptx**
**-G** [*SEÇENEK*]... [*GİRDİ* [*ÇIKTI*]]
## AÇIKLAMA


*GİRDİ* dosyalarındaki sözcüklerin bağlamlarını da içererek karılmış halde basar.

*GİRDİ* belirtilmezse veya - belirtilirse standart girdi okunur.

Uzun seçeneklerde zorunlu olan girdiler kısa seçeneklerde de zorunludur.
**-A**, **--auto-reference**
: Üretilen gönderimleri satır başında otomatik olarak çıktılar.

**-G**, **--traditional**
: System V'deki **ptx** gibi davranır.

**-F**, **--flag-truncation=***DİZGE*
: Satırların kesilmesi gerektiğinde kesim yeri *DİZGE* ile belirtilir. '/' öntanımlıdır

**-M**, **--macro-name=***DİZGE*
: `xx' yerine *DİZGE* makrosunu kullanılır.

**-O****--format=roff**
: Çıktıyı roff yönergeleri olarak oluşturur.

**-R**, **--right-side-refs**
: **-A** seçeneği ile birlikte kullanılır ve oluşturulan gönderiler satır sonuna konur, **-w** seçeneği ile birlikte yok sayılır.

**-S**, **--sentence-regexp=***KALIP*
: Satır sonları veya cümle sonları için düzenli ifade.

**-T**, **--format=tex**
: Çıktıyı TeX yönergeleri olarak oluşturur.

**-W**, **--word-regexp=***KALIP*
: Anahtar sözcükleri belirlemek için *KALIP* kullanılır.

**-b**, **--break-file=***DOSYA*
: Sözcük sonlarını *DOSYA*daki karakterlere bakarak belirler.

**-f**, **--ignore-case**
: Büyük/küçük harf ayrımı yapmaz.

**-g**, **--gap-size=***SAYI*
: Çıktı alanları arasındaki boş sütunların genişliği *SAYI* olur.

**-i**, **--ignore-file=***DOSYA*
: Girdi üzerinde çalışırken yoksayılacak sözcükleri *DOSYA*dan okur.

**-o**, **--only-file=***DOSYA*
: Girdi üzerinde çalışırken dikkate alınacak sözcükleri *DOSYA*dan okur.

**-r**, **--references**
: Her satırın ilk alanı gönderim olarak kullanılır.

**-t**, **--typeset-mode**
: - gerçeklenmedi -

**-w**, **--width=***SAYI*
: Çıktıdaki sütun *SAYI*sı (gönderim hariç).

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.

## YAZAN


François Pinard tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/ptx>
Veya sisteminizde: **info '(coreutils) ptx invocation'**
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
