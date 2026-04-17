---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


rmmod - Linux çekirdeğinden bir modülü kaldırır
## KULLANIM

* **rmmod**

[**-f**] [**-s**] [**-v**] [*modüladı*]
## AÇIKLAMA


**rmmod**, yüklü modülü (yüklü modülü kaldırma desteği sağlandığında) çekirdekten kaldırmak için kullanılan önemsiz bir uygulamadır. Bunun yerine **-r** seçeneğiyle **modprobe**(8) kullanılması önerilir.
## SEÇENEKLER

**-v**, **--verbose**
: Uygulama her yaptığı işlemi gösterir. Normalde **rmmod** yanlış giden bir şeylerin iletilerini gösterir.

**-f**, **--force**
: Bu seçenek son derece tehlikeli olabilir: Çekirdek derlenirken **CONFIG_MODULE_FORCE_UNLOAD** yapılandırma seçeneği etkin kılınmamışsa hiçbir etkisi yoktur. Kullanılmakta olan, kaldırılması tasarlanmamış veya güvensiz olarak işaretlenmiş modüller bu seçenekle kaldırılabilir (bkz: **lsmod**(8)).

**-s**, **--syslog**
: Hataları standat hata yerine syslog'a gönderir.

**-V**, **--version**
: Sürüm bilgilerini gösterir ve çıkar.

## TELİF HAKKI


Belgenin telif hakkı © 2002 Rusty Russell, IBM Corporation.
## YAZAN


Belgenin yazımı Jon Masters ve Lucas De Marchi tarafından sürdürülmektedir.
## İLGİLİ BELGELER


**depmod**(8), **insmod**(8), **lsmod**(8), **modinfo**(8), **modprobe**(8).
## ÇEVİREN


© 2004 Mehmet Büyüközer
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
