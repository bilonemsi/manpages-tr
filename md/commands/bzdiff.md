---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


bzcmp - bzip2 ile sıkıştırılmış dosyaları karşılaştırır
bzdiff - bzip2 ile sıkıştırılmış dosyaları karşılaştırır
## KULLANIM

* **bzcmp**

[ *cmp_seçenekleri* ] *dosya1* [ *dosya2* ]
* **bzdiff**
[ *diff_seçenekleri* ] *dosya1* [ *dosya2* ]
## AÇIKLAMA


**bzcmp** ve **bzdiff**, **bzip2** ile sıkıştırılmış dosyalar üzerinde **cmp** ve **diff** komutlarını çalıştırmak için kullanılır. **cmp** ve **diff** için geçerli olan bütün seçenekler burada da geçerlidir. Tek bir dosya adı belirtilmişse, *dosya1* ve sıkıştırılmış *dosya1**.bz2* dosyalarını karşılaştırılır. Şayet iki dosya belirtilmişse, gerekli ise sıkıştımaları açılıp **cmp** ya da **diff** komutlarına gönderilir. **cmp** veya **diff**'ten dönen çıkış durumu korunur.
## İLGİLİ BELGELER


**cmp**(1), **diff**(1), **bzmore**(1), **bzless**(1), **bzgrep**(1), **bzip2**(1).
## YETERSİZLİKLER


**cmp** veya **diff** komutlarından gelen iletiler belirtilen dosyalarla değil geçici dosyalarla ilgilidir.
## ÇEVİREN


© 2004 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
