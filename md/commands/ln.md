---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


ln - dosyalar arasında bağ oluşturur
## KULLANIM

* **ln**

[*SEÇENEK*]... [**-T**] *HEDEF* [*BAĞ*]
* **ln**
[*SEÇENEK*]... *HEDEF*...
* **ln**
[*SEÇENEK*]... *HEDEF*... *DİZİN*
* **ln**
[*SEÇENEK*]... **-t** *DİZİN HEDEF*...
## AÇIKLAMA


1. biçimde *HEDEF*'e *BAĞ* isminde bağ oluşturur. 2. biçimde, içinde bulunduğunuz dizin içinde *HEDEF*'in ismi ile aynı isimde bağ oluşturulur. Üçüncü ve dördüncü biçimlerde, her *HEDEF*'in bağı *DİZİN* içinde oluşturulur. Öntanımlı olarak sabit bağlar oluşturulur, sembolik bağ yapmak için **--symbolic** seçeneğini kullanmak gerekir. Sabit bağlar oluşturulurken, *HEDEF*'ler sistemde bulunmak zorundadır.

Uzun seçenekler için zorunlu olan girdiler kısa seçenekler için de zorunludur.
**--backup**=[*KOŞUL*]
: Mevcut dosyaların her birinin yedeği oluşturulur.

**-b**
: **--backup** seçeneği ile aynıdır fakat herhangi bir girdi almaz.

**-d**, **-F**, **--directory**
: root kullanıcısının dizinlere sabit bağ oluşturmasını sağlar. (Bilgi: sistem sınırlamalarından dolayı root için bile muhtemelen işlem başarısız olacaktır.)

**-f**, **--force**
: Hedefte dosya varsa siler.

**-i**, **--interactive**
: Hedefin silinip silinmeyeceğini sorar.

**-L**, **--logical**
: *HEDEF* sembolik bağ ise bağ kaldırılır.

**-n**, **--no-dereference**
: Bir dizine sembolik bağ olan *BAĞ* sanki normal bir dosyaymış gibi ele alır.

**-P**, **--physical**
: Sembolik bağı, sabit bağ haline getirir.

**-r**, **--relative**
: **-s** ile birlikte, bağ konumuna göreli bağ oluşturur.

**-s**, **--symbolic**
: Sabit bağ değil, sembolik bağ oluşturur.

**-S**, **--suffix***=SONEK*
: Belirtilen yedekleme *SONEK*'i kullanılır.

**-t**, **--target-directory***=DİZİN*
: Altında bağların oluşturulacağı *DİZİN*.

**-T**, **--no-target-directory**
: *BAĞ* normal bir dosya gibi ele alınır.

**-v**, **--verbose**
: Bağı oluşturmadan önce dosyanın ismini basar.

**--help**
: Yardım iletisini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini gösterir ve çıkar.
  **--suffix** seçeneği ile veya **SIMPLE_BACKUP_SUFFIX** ile belirtilmediği sürece, yedekleme soneki '**~**' dir. Sürüm denetim yöntemi **VERSION_CONTROL** ortam değişkeni ile veya **--backup** seçeneği ile seçilebilir. Değerler şunlardır:

**none, off**
: Asla yedekleme yapmaz (**--backup** belirtilmiş olsa bile)

**numbered, t**
: Numaralı yedekleme yapılır.

**existing, nil**
: Numaralandırılmış yedekler varsa, numaralı, aksi durumda basit yedekleme yapar.

**simple, never**
: Daima basit yedekleme yapar.
  **-s** ile birlikte kullanıldığında **-L** ve **-P** yok sayılır. Aksi takdirde, hedef bir sembolik bağ olduğunda belirtilen son seçenek (öntanımlı **-P**'yi geçersiz kılarak), sonucu belirler.

## YAZAN


Mike Parker ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**link**(1), **symlink**(1)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/ln>
Veya sisteminizde: **info '(coreutils) ln invocation'**
## ÇEVİREN


© 2003, 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
