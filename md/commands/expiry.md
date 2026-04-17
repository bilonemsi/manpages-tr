---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


expiry - parola süre sonu politikasını denetler ve uygular
## KULLANIM

* **expiry**

*seçenekler*
## AÇIKLAMA


**expiry** komutu, geçerli parola kullanım süresinin dolmasını denetler (**-c**) ve gerektiğinde parola değişikliğine zorlar (**-f**). Normal bir kullanıcı komutu olarak çağrılabilir.
## SEÇENEKLER


**expiry** komutunda kullanılabilecek seçenekler:
**-c**, **--check**
: Geçerli kullanıcının parola kullanım süresinin dolup dolmadığına bakmak için kullanılır.

**-f**, **--foce**
: Geçerli kullanıcının parola kullanım süresi dolmuşsa parola değişikliğine zorlar.

**-h**, **--help**
: Yardım metnini görüntüler ve çıkar.

## İLGİLİ DOSYALAR

*/etc/passwd*
: Kullanıcı hesabı bilgileri

*/etc/shadow*
: Güvenli kullanıcı hesabı bilgileri

## İLGİLİ BELGELER


**passwd**(5), **shadow**(5).
## YAZAN


Julianne Frances Haugh, Ben Collins ve Nicolas François tarafından yazılmıştır.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
