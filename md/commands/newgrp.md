---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


newgrp - yeni gruba oturum açar
## KULLANIM

* **newgrp**

[-] [*grup*]
## AÇIKLAMA


**newgrp** komutu, oturum açma sırasında mevcut grup kimliğini değiştirmek için kullanılır. İsteğe bağlı - seçeneği verilirse, kullanıcının ortamı, kullanıcı oturum açmış gibi yeniden başlatılır, aksi takdirde mevcut çalışma dizini de dahil olmak üzere mevcut ortam değişmeden kalır.

**newgrp** geçerli gerçek grup kimliğini belirtilen *grup*a veya grup adı verilmezse */etc/passwd* içinde listelenen öntanımlı gruba değiştirir. **newgrp** ayrıca *grup*u kullanıcının gruplarına da eklemeye çalışır. Kullanıcı root değilse, grup üyesi değilse, parolası yok (kullanıcının */etc/shadow* gölgeli parola dosyasında bir girdisi var ama */etc/passwd* dosyasında yoksa) ama grup üyesiyse ve grubun parolası varsa, kullanıcıdan parola istenir. Grup parolası boşsa ve kullanıcı gruba üye değilse kullanıcının erişimi reddedilir.

*/etc/gshadow* dosyasında bu grup için bir girdi varsa, üye listesi ve grup parolası bu dosyadan alınır, aksi takdirde */etc/group* dosyasındaki girdiden alınır.
## YAPILANDIRMA


Bu aracın davranışını değiştiren */etc/login.defs* yapılandırma değişkenleri:
**SYSLOG_SG_ENAB** (mantıksal)
: **sg** etkinliğinin "syslog" günlüğünü etkinleştirir.

## İLGİLİ DOSYALAR

*/etc/passwd*
: Kullanıcı hesabı bilgileri

*/etc/shadow*
: Güvenli kullanıcı hesabı bilgileri

*/etc/group*
: Grup hesabı bilgileri.

*/etc/gshadow*
: Güvenli grup hesabı bilgileri.

## İLGİLİ BELGELER


**id**(1), **login**(1), **su**(1), **sg**(1), **gpasswd**(1), **group**(5), **gshadow**(5).
## YAZAN


Julianne Frances Haugh, Thomas Kłoczko ve Nicolas François tarafından yazılmıştır.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
