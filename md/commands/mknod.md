---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


mknod - blok veya karakter aygıt dosyalarını oluşturur
## KULLANIM

* **mknod**

[*SEÇENEK*]... *İSİM* *TÜR* [*ANA* *ALT*]
## AÇIKLAMA


*İSİM* aygıt dosyasını belirtilen *TÜR*de oluşturur.

Uzun seçenekler için zorunlu olan girdiler, kısa seçenekler için de zorunludur.
**Önemli:**
: Kullandığınız kabuk burada açıklanandan farklı bir **mknod** komutu içeriyor olabilir. Desteklenen seçenekler için kullanmakta olduğunuz kabuğun belgelerine göz atmanız faydalı olabilir.

**-m**, **--mode=***KİP*
: İzin kiplerini ayarlar (tıpkı **chmod** gibi) ama a=rw gibi ya da izin maskesi olarak değil.

**-Z**
: SELinux güvenlik bağlamına öntanımlı türü atar.

**--context**[=*BAĞLAM*]
: *BAĞLAM* belirtilmişse, SMACK veya SELinux güvenlik bağlamına bunu atar, belirtilmemişse **-Z** seçeneği gibidir.

**--help**
: Yardım metnini görüntüler ve çıkar.

**--version**
: Sürüm bilgilerini görüntüler ve çıkar.
  *ANA* ve *ALT* aygıt numaraları *TÜR* b,c,u iken belirtilmelidir, p türü ile kullanılmaz. *ANA* ve *ALT* aygıt numaraları 0x veya 0X ile başlıyorsa onaltılık tabanda, 0 ile başlıyorsa sekizlik tabanda, aksi takdirde onluk tabanda belirtildiği varsayılır. *TÜR* şunlardan biri olabilir:

**b**
: blok (tamponlu) aygıt dosyası oluşturur.

**c**, **u**
: karakter (tamponsuz) aygıt dosyası oluşturur.

**p**
: İsimli boru oluşturur.

## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**mknod**(2)

GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/mknod>
Veya sisteminizde: **info '(coreutils) mknod invocation'**
## ÇEVİREN


© 2004, 2006 Yalçın KOLUKISA
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
