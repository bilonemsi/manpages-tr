---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


getsubids - kullanıcının alt grup/kullanıcı kimlik aralıklarını listeler
## KULLANIM

* **getsubids**

[*seçenekler*] *KULLANICI*
## AÇIKLAMA


**getsubids** komutu, belirtilen kullanıcının alt kullanıcı kimliği aralıklarını listeler. Alt grup kimliği aralıkları **-g** seçeneği ile listelenebilir.
## SEÇENEKLER


**getsubids** komutunda kullanılabilecek seçenekler:
**-g**
: Alt grup kimliği aralıklarını listeler

**-h**
: Yardım metnini görüntüler ve çıkar.

## ÖRNEK


testuser kullanıcısının alt kullanıcı kimliklerini almak için:
```
$ getsubids testuser
0: testuser 100000 65536
```

Bu komut, (soldan sağa sırayla) liste indisi, kullanıcı adı, UID aralığı başlangıcı ve aralıktaki UID'lerin sayısını çıktılar.
## İLGİLİ BELGELER


**login.defs**(5), **newgidmap**(1), **newuidmap**(1), **subgid**(5), **subuid**(5), **useradd**(8), **userdel**(8), **usermod**(8).
## YAZAN


Iker Pedrosa tarafından yazılmıştır.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
