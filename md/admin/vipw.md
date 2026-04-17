---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


vipw - parola, veya gölge-parola dosyasını düzenler
vigr - grup veya gölge-grup dosyasını düzenler
## KULLANIM

* **vipw**

[*seçenekler*]
* **vigr**
[*seçenekler*]
## AÇIKLAMA


**vipw** ve **vigr** komutu, sırasıyla */etc/passwd* ve */etc/group* dosyalarını düzenler. -s seçeneğiyle bu dosyaların, sırasıyla */etc/shadow* ve */etc/gshadow* gölge sürümlerini düzenler. Komutlar, dosya bozulmasını önlemek için uygun kilitleri ayarlar. Bir düzenleyici aranırken, önce **VISUAL** ortam değişkeni, ardından **EDITOR** ortam değişkeni ve son olarak da öntanımlı düzenleyici olarak **vi**(1) denenecektir.
## SEÇENEKLER

**-g**, **--group**
: */etc/group* veritabanını düzenler.

**-h**, **--help**
: Yardım metnini gösterir ve çıkar.

**-p**, **--passwd**
: */etc/passwd* veritabanını düzenler.

**-R**, **--root** *CHROOT_DİZİNİ*
: Değişiklikleri *CHROOT_DİZİNİ*nde uygular ve *CHROOT_DİZİNİ*ndeki yapılandırma dosyaları kullanılır.

**-s**, **--shadow**
: Parola ve grup dosyalarının */etc/shadow* ve */etc/gshadow* gölge sürümlerini düzenler.

## İLGİLİ DOSYALAR

*/etc/group*
: grup bilgileri

*/etc/passwd*
: kullanıcı hesabı bilgileri

*/etc/shadow*
: güvenli kullanıcı hesabı bilgileri

*/etc/gshadow*
: güvenli grup bilgileri

## İLGİLİ BELGELER


**vi**(1), **group**(5), **gshadow**(5), **passwd**(5), **shadow**(5).
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
