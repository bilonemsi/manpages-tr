---
tags: ['linux', 'manpage', 'turkish', 'device', 'special_file']
---

## İSİM


full - bu aygıt daima doludur
## YAPILANDIRMA


Sisteminizde */dev/full* aygıtı yoksa, aşağıdaki komutlarla oluşturulabilir:
```
mknod -m 666 /dev/full c 1 7
chown root:root /dev/full
```
## AÇIKLAMA


*/dev/full* aygıtının büyük numarası 1, küçük numarası 7'dir.

*/dev/full* aygıtına yazma (write) işlemi daima **ENOSPC** hatası ile sonuçlanır. Bu davranış, dolu disk hatalarını yakalayan bir yordam geliştirirken oldukça yararlıdır.

*/dev/full* aygıtından okuma (read) işleminde **\0** karakteri döner.

*/dev/full* aygıtında konumlama (seek) daima başarılı olur.
## İLGİLİ DOSYALAR


*/dev/full*
## İLGİLİ BELGELER


**mknod**(1), **null**(4), **zero**(4)
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
