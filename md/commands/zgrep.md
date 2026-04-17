---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


zgrep - belirtilen düzenli ifade için sıkıştırmalı dosyalarda grep ile arama yapar
zegrep - belirtilen düzenli ifade için sıkıştırmalı dosyalarda egrep ile arama yapar
zfgrep - belirtilen düzenli ifade için sıkıştırmalı dosyalarda fgrep ile arama yapar
## KULLANIM

* **zgrep**

[ *grep_seçenekleri* ] [ **-e** ] *şablon* *dosya* ...
* **zegrep**
[ *egrep_seçenekleri* ] [ **-e** ] *şablon* *dosya*...
* **zfgrep**
[ *fgrep_seçenekleri* ] [ **-e** ] *şablon* *dosya* ...
## AÇIKLAMA


**zgrep**, **gzip** ile sıkıştırılmış dosyalar üzerinde **grep** çalıştırmak için kullanılır. **grep** için geçerli olan bütün seçenekler burada da geçerlidir. *dosya* belirtilmemişse, standart girdi gerekli ise açıldıktan sonra **grep**'e gönderilir. Eğer *dosya* verilmişse, bu dosyalar gerekli ise açılır ve **grep**'e gönderilir.

Şayet **zgrep**, **zegrep** veya **zfgrep** şeklinde çağrılır ise, **grep** yerine **egrep** veya **fgrep** kullanılır. Eğer **GREP** ortam değişkeni ayarlanmışsa, **zgrep** bu değişkeni **grep** komutu olarak kullanır. Örneğin:
```
**sh** için: GREP=fgrep zgrep *şablon dosyalar*
**csh** için: (setenv GREP fgrep; zgrep *şablon dosyalar*)
```
## ÇIKIŞ DURUMU


Eşleşme durumunda 0, eşleşmeme durumunda 1, bir sorun varsa 2 ile çıkar.
## YETERSİZLİKLER


Desteklenmeyen **grep**(1) seçenekleri: **--dereference-recursive** (**-R**), **--directories** (**-d**), **--exclude**, **--exclude-from**, **--exclude-dir**, **--include**, **--null** (**-Z**), **--null-data** (**-z**), **--recursive** (**-r**)
## YAZAN


Charles Levert tarafından yazılmıştır.
## İLGİLİ BELGELER


**grep**(1), **gzexe**(1), **gzip**(1), **zdiff**(1), **zforce**(1), **zmore**(1), **znew**(1).
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
