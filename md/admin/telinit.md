---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


telinit - Sistem çalışma seviyelerini değiştirir
## KULLANIM

* **telinit**

[SEÇENEKLER]... {KOMUT}
## AÇIKLAMA


**telinit** SysV çalışma seviyesi değiştirmekte kullanılablir. SysV çalışma seviyeleri kavramının modası geçtiğinden, çalışma seviyesi istekleri şeffaf bir şekilde systemd birim etkinleştirme isteklerine çevrilir.
**Bilgi:**
: Bu, yalnızca uyumluluk için var olan eski bir komuttur. Çalışma seviyeleri kavramının modası geçtiği için artık kullanılmamalıdır.

## SEÇENEKLER


Aşağıdaki seçenekler kullanılabilir:
**--help**
: Kısa bir yardım metni basar ve çıkar.

**--no-wall**
: Kapatma, durdurma ve yeniden başlatma öncesi **wall**(1) iletisi gönderilmez.

## KOMUTLAR


Aşağıdaki komutlar kullanılabilir:
**0**
: Makineyi kapatır. **systemctl poweroff** eşdeğeri olan **poweroff.target** etkinleştirme isteğine dönüştürülür.

**6**
: Makineyi yeniden başlatır. **systemctl reboot** eşdeğeri olan **reboot.target** etkinleştirme isteğine dönüştürülür.

**2, 3, 4, 5**
: SysV çalışma seviyesini değiştirir. **systemctl isolate runlevel2.target, systemctl isolate runlevel3.target, ...** eşdeğeri olan **runlevel2.target, runlevel3.target, ...** etkinleştirme isteğine dönüştürülür.

**1, s, S**
: Sistem kurtarma kipine geçer. **systemctl rescue** eşdeğeri olan **rescue.target** etkinleştirme isteğine dönüştürülür.

**q, Q**
: Yeniden yükleme sürecini yapılandırır. **systemctl daemon-reload** eşdeğeridir

**u, U**
: Surumu dizgeleştirir, süreci yeniden çalıştırır ve durumu yeniden nesnelleştirir.Makineyi kapatır. **systemctl daemon-reexec** eşdeğeridir.

## ÇIKIŞ DURUMU


Başarı durumunda 0, başarısızlık durumunda sıfırdan farklı bir değer ile çıkar.
## İLGİLİ BELGELER


**systemd**(1), **systemctl**(1), **wall**(1).
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
