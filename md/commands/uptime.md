---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


uptime - sistemin ne kadar zamandır çalıştığını söyler
## KULLANIM

* **uptime**

[*seçenekler*]
## AÇIKLAMA


**uptime** tek bir satır halinde şu bilgiyi verir: o anki saat, sistemin ne kadar süredir çalışmakta olduğu, sistemde oturum açmış kaç kullanıcı bulunduğu ve 1, 5 ve 15 dakika önceki sistem yük ortalamaları.

Bu bilgi, **w**(1) tarafından gösterilen başlık satırındaki bilgi ile aynıdır.

Sistem yük ortalamaları çalıştırılabilir veya kesinti kabul etmeyen durumdaki süreçlerle ilgilidir. Çalıştırılabilir durumdaki bir süreç ya işlemciyi kullanıyordur ya da işlemciyi kullanmayı bekliyordur. Kesinti kabul etmeyen bir süreç ise örneğin disk gibi aygıta G/Ç erişimi için beklemekte olan bir süreçtir. Ortalamalar üç zaman aralığında alınır. Yük ortalamaları bir sistemdeki işlemci sayısına göre normalleştirilmez, yani, birim yük ortalaması tek işlemcili bir sistemin birim zamandaki yükü olup, 4 işlemcili bir sistemde bu zamanın %75'i boşta geçer.
## SEÇENEKLER

**-p**, **--pretty**
: Çalışma süresini güzel biçimde gösterir

**-s**, **--since**
: *yyyy-aa-gg ss:dd:SS* biçeminde sistemin ne zamandan beri etkin olduğunu gösterir.

**-h**, **--help**
: Bu yardım iletisini gösterir ve çıkar

**-V**, **--version**
: Sürüm bilgilerini gösterir ve çıkar

## İLGİLİ DOSYALAR

*/var/run/utmp*
: O an oturum açmış olanlarla ilgili bilgiler

*/proc*
: Süreçlerin bilgileri

## YAZAN


Larry Greenfield ve Michael K. Johnson tarafından yazılmıştır.
## GERİBİLDİRİM


Hata bildirimi için lütfen <procps (at) freelists.org> adresini kullanın.
## İLGİLİ BELGELER


**ps**(1), **top**(1), **utmp**(5), **w**(1)
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
