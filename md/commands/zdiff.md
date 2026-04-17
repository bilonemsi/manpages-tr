---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


zcmp - sıkıştırılmış dosyaları karşılaştırır
zdiff - sıkıştırılmış dosyaları karşılaştırır
## KULLANIM

* **zcmp**

[ *cmp_seçenekleri* ] *dosya1* [ *dosya2* ]
* **zdiff**
[ *diff_seçenekleri* ] *dosya1* [ *dosya2* ]
## AÇIKLAMA


**bzcmp** ve **zdiff**, **gzip** ile sıkıştırılmış dosyalar üzerinde **cmp** ve **diff** komutlarını çalıştırmak için kullanılır. **cmp** ve **diff** için geçerli olan bütün seçenekler burada da geçerlidir. Tek bir dosya adı belirtilmişse, *dosya1* ve sıkıştırılmış *dosya1**.gz* dosyalarını karşılaştırılır. Şayet iki dosya belirtilmişse, gerekli ise sıkıştımaları açılıp **cmp** ya da **diff** komutlarına gönderilir. **cmp** veya **diff**'ten dönen çıkış durumu korunur.
## İLGİLİ BELGELER


**cmp**(1), **diff**(1), **zmore**(1), **zgrep**(1), **znew**(1), **zforce**(1), **gzip**(1), **gzexe**(1).
## YETERSİZLİKLER


**cmp** veya **diff** komutlarından gelen iletiler belirtilen dosyalarla değil "-" gibi dosyalarla ilgilidir.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
