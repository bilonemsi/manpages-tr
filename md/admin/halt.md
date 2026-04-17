---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


halt - sistemi durdurur (makine kapatılmaz)
poweroff - makineyi kapatır
reboot - makineyi yeniden başlatır
## KULLANIM

* **halt**

[*SEÇENEKLER*...]
* **poweroff**
[*SEÇENEKLER*...]
* **reboot**
[*SEÇENEKLER*...]
## AÇIKLAMA


**halt**, **poweroff** ve **reboot** sistemi durdurmak, makineyi kapatmak veya yeniden başlatmak için kullanılabilir. Komutların üçü de aynı seçeneklerle kulllanılır.
## SEÇENEKLER


Aşağıdaki seçenekler kullanılabilir:
**--help**
: Kısa bir yardım metni basar ve çıkar.

**--halt**
: Sistemi durdurur. Üç komuttan hangisinin kullanıldığının önemi yoktur.

**-p**, **--poweroff**
: Makineyi kapatır. Üç komuttan hangisinin kullanıldığının önemi yoktur.

**--reboot**
: Makineyi yeniden başlatır. Üç komuttan hangisinin kullanıldığının önemi yoktur.

**-f**, **--force**
: Sistemi anında durdurmak, makineyi kapatmak veya yeniden başlatmak için zorlar. Belirtilirse, komut init sistemiyle iletişim kurmaz. Çoğu durumda, bağlı dosya sistemleri makine kapatılmadan önce düzgün şekilde ayrılmaz. Örneğin, **reboot -f** komutu, **systemctl reboot -f** yerine çoğunlukla **systemctl reboot -ff** komutuna eşdeğerdir.

**-w**, **--wtmp-only**
: Yalnızca wtmp "shutdown" girdisini yazar ama kapatma, durdurma ve yeniden başlatma işlemleri yapılmaz.

**-d**, **--no-wtmp**
: wtmp "shutdown" girdisi yazılmaz.

**-n**, **--no-sync**
: Kapatma, durdurma ve yeniden başlatma öncesi sabit diskleri ve saklama ortamlarını eşzamanlamaz.

**--no-wall**
: Kapatma, durdurma ve yeniden başlatma öncesi **wall**(1) iletisi gönderilmez.

## ÇIKIŞ DURUMU


Başarı durumunda 0, başarısızlık durumunda sıfırdan farklı bir değer ile çıkar.
## EK BİLGİLER


Bu komutlar, özgün SysV komutlarıyla temel uyumluluğu koruyacak şekilde uygulanır. **systemctl**(1) fiilleri **halt**, **poweroff** ve **reboot** bazı ek özelliklerle aynı işlevselliği sağlar.

Birçok SysV sisteminde **halt**'ın eskiden **poweroff** ile eşanlamlı olduğu, yani her iki komutun da aynı şekilde makinenin kapanmasıyla sonuçlandığı unutulmamalıdır. **systemd**(1) daha doğru işlem yapar ve **halt**, yalnızca sistemin durdurulması ile sonuçlanır (makine kapatılmaz), gerçekten kapatmak için **poweroff** gerekir.
## İLGİLİ BELGELER


**systemd**(1), **systemctl**(1), **shutdown**(8), **wall**(1).
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
