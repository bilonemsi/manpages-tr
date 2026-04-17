---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


mv - dosyaları taşır (ismini değiştirir)
## KULLANIM

* **mv**

[*SEÇENEK*]... [**-T**] *KAYNAK* *HEDEF*
* **mv**
[*SEÇENEK*]... *KAYNAK*... *DİZİN*
* **mv**
[*SEÇENEK*]... **-t** *DİZİN* *KAYNAK*...
## AÇIKLAMA


Belirtilen *KAYNAK* dosyasının ismini *HEDEF* olarak değiştirir veya birden fazla *KAYNAK* dosyasını *DİZİN*'e taşır.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**--backup**[=*YÖNTEM*]
: Varolan hedef dosyaları yedekler.

**-b**
: **--backup** gibidir fakat herhangi bir girdi kabul etmez.

**-f**, **--force**
: Varolan bir hedefin üzerine yazmak için sormaz.

**-i**, **--interactive**
: Varolan bir hedefin üzerine yazmadan önce sorar.

**-n**, **--no-clobber**
: Mevcut dosyanın üzerine yazmaz.
  **i, -f, -n** seçeneklerinden birini birden fazla belirtirseniz yalnızca sonununcusu etkili olur.

**--strip-trailing-slashes**
: *KAYNAK*ların sonundaki bölü işaretini kaldırır.

**-S**, **--suffix***=SONEK*
: Belirtilen yedekleme *SONEK*i kullanılır.

**-t**, **--target-directory***=DİZİN*
: Bütün *KAYNAK* dosyaları *DİZİN* içine taşır.

**-T**, **--no-target-directory**
: *HEDEF* normal dosya olarak ele alınır.

**-u**, **--update**
: Sadece hedef dosya *KAYNAK* dosyadan daha eski ise veya *HEDEF* dosya yoksa taşıma işlemi yapılır. Böylece dosya güncellemesi yapılmış olur.

**-v**, **--verbose**
: Yapılan işlem hakkında daha ayrıntılı bilgi verir.

**-Z**
: SELinux güvenlik bağlamına öntanımlı türü atar.

**--help**
: Bu yardım iletisini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini gösterir ve çıkar.
  **--suffix** seçeneği ile veya SIMPLE_BACKUP_SUFFIX ile belirtilmediği sürece, yedekleme soneki '**~**' dir. Sürüm denetim yöntemi VERSION_CONTROL ortam değişkeni ile veya **--backup** seçeneği ile seçilebilir. Değerler şunlardır:

**none, off**
: Asla yedekleme yapmaz (**--backup** belirtilmiş olsa bile)

**numbered, t**
: Numaralı yedekleme yapılır.

**existing, nil**
: Numaralandırılmış yedekler varsa, numaralı, aksi durumda basit yedekleme yapar.

**simple, never**
: Daima basit yedekleme yapar.

## YAZAN


Mike Parker, David MacKenzie ve Jim Meyering tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**rename**(2)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/mv>
Veya sisteminizde: **info '(coreutils) mv invocation'**
## ÇEVİREN


© 2003, 2006 Yalçın KOLUKISA
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
