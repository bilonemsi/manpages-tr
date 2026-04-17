---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


ctrlaltdel - Ctrl-Alt-Del tuşlarına işlev tanımlar
## KULLANIM

* **ctrlaltdel**

[**hard**|**soft**]
## AÇIKLAMA


*linux/kernel/reboot.c* kodundaki açıklamaya göre <Ctrl-Alt-Del> tuşlarının yerine getirebileceği iki işlev olduğu anlaşılmaktadır.
**hard**
: Bilgisayarı **sync**(2) çağrısı ve başka bir hazırlık yapmadan hemen yeniden başlatır.

**soft**
: Çekirdeğin **SIGINT** (kesme) sinyalini **init**(8) sürecine (süreç kimliği 1 olan sürece) göndermesini sağlar. Bu seçenek yalnızca **init**(8) bu özelliği destekliyorsa kullanılabilir. Artık Linux topluluğunda birkaç farklı **init**(8) olduğundan, lütfen kullanmakta olduğunuz sürümün belgelerine bakınız.
  Komut girdisiz çalıştırıldığında geçerli işlevi gösterir.
  **ctrlaltdel** komutunun geçerli işlevi genelde */etc/rc.local* dosyasında tanımlanır.

## SEÇENEKLER

**-h**, **--help**
: Kullanım bilgilerini görüntüler ve çıkar.

**-V**, **--version**
: Sürüm bilgilerini gösteriri ve çıkar.

## İLGİLİ DOSYALAR


*/etc/rc.local*
## YAZAN


Peter Orbaek tarafından yazıldı.
## İLGİLİ BELGELER


**init**(8), **systemd**(1)
## GERİBİLDİRİM


Hata bildirimleri için https://github.com/util-linux/util-linux/issues adresindeki hata izleyici kullanılabilir.
## YARARLANIM


**ctrlaltdel** komutu util-linux paketinin bir parçası olup Linux Çekirdek Arşivinden indirilebilir: <https://www.kernel.org/pub/linux/utils/util-linux/>.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
