---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


id - gerçek ve etkin kullanıcı ve grup kimliğini basar
## KULLANIM

* **id**

[*SEÇENEK*]... [*KULLANICI*]...
## AÇIKLAMA


Belirtilen her *KULLANICI* için kullanıcı ve grup bilgilerini gösterir. Hiçbir *KULLANICI* belirtilmezse uygulamayı çalıştıran kullanıcının kullanıcı ve grup bilgilerini basar.
**-a**
: Eski sürümlere uyumluluk için var. Yoksayılır.

**-Z**, **--context**
: Sadece sürecin güvenlik bağlamını gösterir. Yalnızca SELinux'un etkin olduğu çekirdeklerde çalışır.

**-g**, **--group**
: Sadece etkin grup kimliğini gösterir.

**-G**, **--groups**
: Tüm grup kimliklerini gösterir.

**-n**, **--name**
: **-ugG** ile bir sayı yerine bir isim gösterir.

**-r**, **--real**
: **-ugG** ile etkin kimlik yerine gerçek kimliği gösterir.

**-u** **--user**
: Sadece etkin kullanıcı kimliğini gösterir.

**-z** **--zero**
: Girdiler arasına boşluk karakteri yerine boş (\0) karakter konulur.

**--help**
: Yardım iletisini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.
  *SEÇENEK* belirtilmese bazı yararlı kullanıcı bilgileri gösterilir.

## YAZAN


Arnold Robbins ve David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/id>
Veya sisteminizde: **info '(coreutils) id invocation'**
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
