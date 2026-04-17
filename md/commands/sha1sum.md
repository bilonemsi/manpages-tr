---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


sha1sum - SHA1 ileti özetini hesaplar ve sınar
## KULLANIM

* **sha1sum**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


SHA1 (160 bitlik) sağlama toplamını çıktı olarak verir veya sınar.

*DOSYA* verilmezse ya da '-' belirtilirse, standart girdi okunur.
**-b**, **--binary**
: Dosyaları ikilik kipte okur.

**-c**, **--check**
: SHA1 toplamlarını *DOSYA*dan okur ve bunları sınar.

**--tag**
: BSD tarzı sağlama toplamı oluşturulur.

**-t**, **--text**
: Dosyaları metin kipinde okur (öntanımlıdır).

**-z**, **--zero**
: Her çıktı satırı, satırsonu karakteri ile değil, sıfırıncı karakter ile sonlandırılır ve dosya adı önceleme iptal edilir.

**--help**
: Bu yardımı gösterir ve çıkar.

**--version**
: Sürüm bilgisini gösterir ve çıkar.

### Aşağıdaki beş seçenek sadece sağlama toplamlarını sınarken yararlıdır:

**--ignore-missing**
: Eksik dosyalar için durumu bildirmez ve başarısız olmaz.

**--quiet**
: Başarıyla doğrulanmış dosyaların doğrulandığını bildirmez.

**--status**
: Hiçbir şey çıktılanmaz, çıkış kodu başarılı olur.

**--strict**
: Düzgünce biçemlenmemiş sağlama toplamı satırları için çıkış kodu sıfırdan farklı olur.

**-w**, **--warn**
: Olması gerektiği gibi biçimlenmemiş sağlama toplamı satırlarıyla ilgili uyarı verir.
  Toplamlar FIPS-180-1'de açıklandığı gibi hesaplanır. Sınama sırasında girdi, bu uygulamanın önceki bir çıktısı olmalıdır. Öntanımlı kip şöyle bir satır basar: Sağlama toplamı, boşluk, girdi kipini gösteren bir karakter (ikil kip için '*', metin kipi veya ikil kipin gerekmediği yerler için ' ') ve her *DOSYA* için ad.

**Bilgi:**
: GNU sistemlerinde ikil kip ile metin kipi arasında bir fark yoktur.

## YAZAN


Ulrich Drepper, Scott Miller ve David Madore tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**cksum**(1)
GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/sha1sum>
Veya sisteminizde: **info '(coreutils) sha1sum invocation'**
## ÇEVİREN


© 2004, 2006 Emin İslam Tatlı
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
