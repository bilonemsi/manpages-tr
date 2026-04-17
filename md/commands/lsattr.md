---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


lsattr - Linux genişletilmiş dosya sisteminin üzerinde dosya özniteliklerini listeler
## KULLANIM

* **lsattr**

[ **-RVadlpv** ] [ *dosya ...* ]
## AÇIKLAMA


**lsattr** Linux genişletilmiş dosya sisteminin üzerinde dosya özniteliklerini listeler. Özniteliklerin tanımı ve ne anlama geldiğini görmek için **chattr**(1)'e bakınız.
## SEÇENEKLER

**-R**
: Dizinlerin özniteliklerini ve içeriklerini ardışık olarak listeler.

**-V**
: Uygulamanın sürüm bilgilerini gösterir.

**-a**
: '**.**' ile başlayanlar da dahil olmak üzere dizin içindeki bütün dosyaları öznitelikleri ile listeler.

**-d**
: Sadece içinde bulunulan dizinin özniteliklerini gösterir.

**-l**
: Seçenekleri tek karakterlik kısaltmaları yerine uzun isimleriyle gösterir.

**-p**
: Dosyaların proje numaralarını listeler.

**-v**
: Dosyaların sürüm/nesil numaralarını listeler.

## YAZAN


**lsattr** Remy Card yazılmış olup Theodore Ts'o tarafından sürdürülmektedir.
## YAZILIM HATALARI


Hiç yok ki :-).
## TEMİNİ


**lsattr**, e2fsprogs paketinin bir parçasıdır ve http://e2fsprogs.sourceforge.net adresinden temin edilebilir.
## İLGİLİ BELGELER


**chattr**(1)
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
