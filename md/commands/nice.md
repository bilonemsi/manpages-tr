---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


nice - süreç önceliğini değiştirerek bir dosyayı çalıştırır
## KULLANIM

* **nice**

[*SEÇENEK*]... [*KOMUT* [*DĞŞ*]...]
## AÇIKLAMA


*KOMUT*u ayarlanan süreç önceliğinde çalıştırır. *KOMUT* verilmezse, mevcut süreç önceliğini gösterir. Öncelik sıralaması -20..19 arasında ve en yüksekten en düşük önceliğe doğrudur.
**-n**, **--adjustment=***AYAR*
: Süreç önceliğine *AYAR* eklenir (öntanımlı: 10).

**--help**
: Bu yardım metnini basar ve çıkar.

**--version**
: Sürüm bilgilerini basar ve çıkar.

### Önemli:


Kullandığınız kabuk burada açıklanandan farklı bir **nice** komutu içeriyor olabilir. Desteklenen seçenekler için kullanmakta olduğunuz kabuğun belgelerine göz atmanız faydalı olabilir.
## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**nice**(2), **renice**(1)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/nice>
Veya sisteminizde: **info '(coreutils) nice invocation'**
## ÇEVİREN


© 2004, 2006 Yalçın KOLUKISA
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
