---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


e2label - ext2/ex3/ext4 dosya sisteminin etiketini değiştirir
## KULLANIM

* **e2label**

*aygıt* [ *yeni-etiket* ]
## AÇIKLAMA


**e2label**, *aygıt* üzerinde bulunan ext2, ext3 veya ext4 dosya sisteminin etiketini görüntüler veya değiştirir.

Şayet isteğe bağlı *yeni-etiket* belirtilmemişse, **e2label**, sadece dosya sisteminin etiketini görüntüler.

Şayet isteğe bağlı *yeni-etiket* belirtilmişse, **e2label**, dosya sistemi etiketini *yeni_etiket* olarak değiştirecektir. Ext2 dosya sistemi etiket isimleri en fazla 16 karakter (bayt) uzunluğunda olabilir. Şayet 16 karakterden daha uzun bir etiket atanmışsa, **e2label** bu etiketi kırpar ve bir uyarı verir.

Dosya sistemi etiketini, **tune2fs**(8)’nin **–L** seçeneği ile de ayarlamak mümkündür.
## YAZAN


**e2label**, Theodore Ts’o tarafından yazılmıştır.
## YARARLANIM


**e2label**, e2fsprogs paketinin bir parçasıdır ve http://e2fsprogs.sourceforge.net adresinden edinilebilir.
## İLGİLİ BELGELER


**mke2fs**(8), **tune2fs**(8).
## ÇEVİREN


© 2004 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
