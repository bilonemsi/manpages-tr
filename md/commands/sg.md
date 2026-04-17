---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


sg - komutu farklı bir grup kimliği ile çalıştırır
## KULLANIM

* **sg**

[**-**] [*grup* [**-c**] *komut*]
## AÇIKLAMA


**sg** komutu, **newgrp**(1) komutuna benzer şekilde çalışır ancak bir *komut* kabul eder. *komut* **/bin/sh** kabuğunda çalıştırılır. **sg**'nin komut çalıştırabileceği çoğu kabukta, çok girdili komutları tırnak içine almanız gerekir. **newgrp** ve **sg** arasındaki diğer bir fark, bazı kabukların **newgrp**'u özel olarak ele alması ve kendilerini **newgrp**'un oluşturduğu yeni kabuk örneğine çatallamasıdır. **sg** için bu böyle olmaz, bu nedenle bir **sg** komutundan çıktığınızda önceki grup kimliğinize dönersiniz.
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


**id**(1), **login**(1), **newgrp**(1), **su**(1), **gpasswd**(1), **group**(5), **gshadow**(5).
## YAZAN


Julianne Frances Haugh, Thomas Kłoczko ve Nicolas François tarafından yazılmıştır.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
