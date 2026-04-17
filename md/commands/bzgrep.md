---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


bzgrep - belirtilen düzenli ifade için bzip2 sıkıştırmalı dosyalarda grep ile arama yapar
bzegrep - belirtilen düzenli ifade için bzip2 sıkıştırmalı dosyalarda egrep ile arama yapar
bzfgrep - belirtilen düzenli ifade için bzip2 sıkıştırmalı dosyalarda fgrep ile arama yapar
## KULLANIM

* **bzgrep**

[ *grep_seçenekleri* ] [ **-e** ] *şablon* *dosya* ...
* **bzegrep**
[ *egrep_seçenekleri* ] [ **-e** ] *şablon* *dosya*...
* **bzfgrep**
[ *fgrep_seçenekleri* ] [ **-e** ] *şablon* *dosya* ...
## AÇIKLAMA


**bzgrep**, **bzip2** ile sıkıştırılmış dosyalar üzerinde **grep** çalıştırmak için kullanılır. **grep** için geçerli olan bütün seçenekler burada da geçerlidir. *dosya* belirtilmemişse, standart girdi gerekli ise açıldıktan sonra **grep**'e gönderilir. Eğer *dosya* verilmişse, bu dosyalar gerekli ise açılır ve **grep**'e gönderilir.

Şayet **bzgrep**, **bzegrep** veya **bzfgrep** şeklinde çağrılır ise, **grep** yerine **egrep** veya **fgrep** kullanılır. Eğer **GREP** ortam değişkeni ayarlanmışsa, **bzgrep** bu değişkeni **grep** komutu olarak kullanır. Örneğin:
```
**sh** için: GREP=fgrep bzgrep *şablon dosyalar*
**csh** için: (setenv GREP fgrep; bzgrep *şablon dosyalar*)
```
## YAZAN


Charles Levert tarafından yazılmıştır. Debian GNU/Linux için Philippe Troin tarafından **bzip2** paketine uyarlanmıştır.
## İLGİLİ BELGELER


**bzdiff**(1), **bzmore**(1), **bzmore**(1), **bzip2**(1), **grep**(1), **grep**(1), **grep**(1).
## ÇEVİREN


© 2004 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
