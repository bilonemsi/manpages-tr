---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


split - bir dosyayı parçalara ayırır
## KULLANIM

* **split**

[*SEÇENEK*]... [*DOSYA* [*ÖNEK*]]
## AÇIKLAMA


*DOSYA*yı eşit büyüklükte (öntanımlı: 1000 satır) parçalara bölüp *ÖNEK*aa, *ÖNEK*ab, ... isimli dosyalara koyar. *ÖNEK* belirtilmediğinde parça isimleri `**x**' ile başlar.

*DOSYA* belirtilmediğinde veya - olduğunda standart girdi okunur.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**-a**, **--suffix-length=***SAYI*
: *SAYI* uzunlukta sonek kullanır (öntanımlı: 2)

**--additional-suffix=***SONEK*
: Dosya isimlerine belirtilen *SONEK*i ekler.

**-b**, **--bytes=***SAYI*
: Her çıktı dosyasına *SAYI* bayt koyar.

**-C**, **--line-bytes=***SAYI*
: Her çıktı dosyasına en fazla *SAYI* baytlık satırlar koyar.

**-d**
: Alfabetik sonekler yerine 0 ile başlayan sayısal sonekler kullanır.

**--numeric-suffixes**[=*SAYI*]
: Alfabetik sonekler yerine *SAYI* (öntanımlı: 0) ile başlayan sayısal sonekler kullanır.

**-x**
: Alfabetik sonekler 0 ile başlayan onaltılık sonekler kullanır.

**--hex-suffixes**[=*SAYI*]
: Alfabetik sonekler yerine *SAYI* (öntanımlı: 0) ile başlayan onaltılık sonekler kullanır.

**--filter**[=*KOMUT*]
: Kabuk *KOMUT*una yazar; dosya ismi: *$FILE*

**-l**, **--lines=***SAYI*
: Her çıktı dosyasına en fazla *SAYI* satır koyar.

**-n**, **--number=***LOKMA*
: Çıktı dosyası *LOKMA*ları üretir. Açıklama için aşağıya bakınız.

**-t**, **--separator=***AYRAÇ*
: Kayıt ayracı olarak satır sonu karakteri yerine *AYRAÇ* kullanılır; '\0' (sıfır) boş karakteri ifade eder.

**-u**, **--unbuffered**
: Girdiyi çıktıya '-n r/...' ile anında kopyalar.

**--verbose**
: Her çıktı dosyasından önce standart hataya bir tanı iletisi basar.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.
  *SAYI*, bir katsayı soneki içerebilir: K,M,G,T,P,E,Z,Y (1024'ün katları için: K, M, ... veya KiB, MiB, ...; 1000'in katları için: KB, MB, ...).

### LOKMA şunlardan biri olabilir:

**N**
: Girdinin boyutuna bağlı olarak dosyalar **N** lokmaya ayrılır.

**K/N**
: Standart çıktıya **N** lokmadan **K**'ıncısı çıktılanır.

**l/N**
: Kayıtlara/satırlara bölünmeden dosyalar **N** lokmaya ayrılır.

**l/K/N**
: Kayıtlara/satırlara bölünmeden standart çıktıya **N** lokmadan **K**'ıncısı çıktılanır.

**r/N**
: Döngüsel dağılım kullanılan **l/N** gibidir.

**r/K/N**
: Döngüsel dağılım kullanılan **l/K/N** gibidir.

## YAZAN


Torbjorn Granlund ve Richard M. Stallman tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/split>
Veya sisteminizde: **info '(coreutils) split invocation'**
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
