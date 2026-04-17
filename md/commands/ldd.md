---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


ldd - paylaşımlı kütüphane bağımlılıklarını görüntüler
## KULLANIM

* **ldd**

[*SEÇENEK*]... *DOSYA*...
## AÇIKLAMA


Belirtilen dinamik olarak ilintili çalıştırılabilirler tarafından kullanılan paylaşımlı kütüphaneleri listeler. Çalışma anı dinamik ilintileyicisini bir komut olarak çağırarak ve **LD_TRACE_LOADED_OBJECTS** ortam değişkenine boş olmayan bir değer atayarak çalışır.
**--help**
: Yardım metnini basar ve çıkar.

**--version**
: Sürüm bilgilerini basar ve çıkar.

**-d**, **--data-relocs**
: Veriler için yeniden yer ayırır ve eksik nesneleri bildirir (sadece ELF için).

**-r**, **--function-relocs**
: Hem veri nesneleri hem de işlevler için yeniden yer ayırıp eksik nesne ve işlevleri bildirir (sadece ELF için).

**-u**, **--unused**
: Kullanılmamış doğrudan bağımlılıkları basar.

**-v**, **--verbose**
: Sembol sürüm bilgileri dahil bütün bilgiyi basar.

## YETERSİZLİKLER


**ldd**, a.out paylaşımlı kütüphaneleri üzerinde çalışmaz.

**ldd**, derleyici sürümlerine **ldd** desteği eklenmeden önceki dönemde yapılan bazı eski a.out programları ile çalışamaz. Şayet **ldd**'yi bu tür bir yazılım üzerinde kullanıyorsanız, yazılım argc = 0 ile çalıştırılmaya kalkılacak ve sonuç önceden kestirilemez olacaktır.
## YAZAN


Roland McGrath ve Ulrich Drepper tarafından yazılmıştır.
## GERİBİLDİRİM


GNU Libc sayfasına: <https://www.gnu.org/software/libc/bugs.html>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans LGPLv2.1+: GNU LGPL sürüm 2.1 veya üstü <https://www.gnu.org/licenses/> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**ldconfig**(8), **ld.so**(8).
## ÇEVİREN


© 2004 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
