---
tags: ['linux', 'manpage', 'turkish', 'syscall', 'system_call']
---

## İSİM

## BİLDİRİM


Gerçeklenmemiş sistem çağrıları.
## AÇIKLAMA


Bu sistem çağrıları Linux çekirdeğinde gerçeklenmemiştir.
## DÖNÜŞ DEĞERİ


Bu sistem çağrıları daima -1 döndürür ve *errno* değişkenine **ENOSYS** atanır.
## BİLGİ


**ftime**(3), **profil**(3) ve **ulimit**(3) kütüphane işlevleri olarak gerçeklenmiştir.

**alloc_hugepages**(2), **free_hugepages**(2), **ioperm**(2), **iopl**(2) ve **vm86**(2) gibi bazı sistem çağrıları yalnızca belli mimarilerde mevcuttur.

**ipc**(2), **create_module**(2), **init_module**(2) ve **delete_module**(2) yalnızca Linux çekirdeği bunlara destek verecek şekilde derlendiğinde (çekirdek geliştiricileri için) mevcuttur.
## İLGİLİ BELGELER


**syscalls**(2)
## ÇEVİREN


© 2023 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
