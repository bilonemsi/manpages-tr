---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


cksum - dosya içindeki baytları sayar ve sağlamasını yapar
## KULLANIM

* **cksum**

*SEÇENEK* ... *DOSYA* ...
## AÇIKLAMA


Sağlama toplamlarını doğrular ve çıktılar. Öntanımlı olarak 32 bitlik CRC algoritması kullanılır.

*DOSYA* belirtilmezse veya - verilirse standart girdi okunur.

Uzun seçeneklerdeki zorunlu girdiler kısa seçenekler için de zorunludur.
**-a**, **--algorithm**=*ÖZET-TÜRÜ*
: Kullanılacak algoritma türü belirtilir. Aşağıda *ÖZET-TÜRÜ*ne bakınız.

**-c**, **--check**
: *DOSYA*lardaki sağlama toplamlarını okur ve onları sınar.

**-l**, **--length**=*BiT_SAYISI*
: İleti özetinin *BiT_SAYISI*; 8'in katları olmalı ve blake2 algoritmasının desteklediği azami uzunluğu aşmamalıdır. **--check** seçeneği belirtilmişse, uzunluk okuma sırasında saptandığından bu seçenek yoksayılır.

**--tag**
: BSD tarzı sağlama toplamları oluşturur (öntanımlı).

**--untagged**
: Özet türü olmadan tersine çevrilmiş tarzda sağlama toplamı oluşturur.

**-z**, **--zero**
: Her çıktı satırı, satırsonu karakteri ile değil, sıfırıncı karakter ile sonlandırılır ve dosya adı önceleme iptal edilir.

**--help**
: Yardım metnini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini basar ve çıkar.

### Aşağıdaki beş seçenek sadece sağlama toplamları doğrulanırken kullanışlıdır:

**--ignore-missing**
: Eksik dosyalar için durumu bildirmez ve başarısız olmaz.

**--quiet**
: Başarıyla doğrulanmış dosyaların doğrulandığını bildirmez.

**--status**
: Hiçbir şey çıktılanmaz, çıkış kodu başarılı olur.

**--strict**
: Düzgünce biçemlenmemiş sağlama toplamı satırları için çıkış kodu sıfırdan farklı olur.

**-w**, **--warn**
: Düzgünce biçemlenmemiş sağlama toplamı satırları hakkında uyarır.

**--debug**
: Hangi gerçeklenimin kullanıldığı belirtilir.

### ÖZET-TÜRÜ özet algoritmasını ve öntanımlı çıktı biçemini belirler:

**sysv**
: (**sum -s** komutuna eşdeğer)

**bsd**
: (**sum -r** komutuna eşdeğer)

**crc**
: (**cksum** komutuna eşdeğer)

**md5**
: (**md5sum** komutuna eşdeğer)

**sha1**
: (**sha1sum** komutuna eşdeğer)

**sha224**
: (**sha224sum** komutuna eşdeğer)

**sha256**
: (**sha256sum** komutuna eşdeğer)

**sha384**
: (**sha384sum** komutuna eşdeğer)

**sha512**
: (**sha512sum** komutuna eşdeğer)

**blake2b**
: (**b2sum** komutuna eşdeğer)

**sm3**
: (sadece **cksum** üzerinden kullanılabilir)
  Sınama sırasında girdi, bu uygulamanın veya eşdeğer bir uygulamanın önceki bir çıktısı olmalıdır.

## YAZAN


Padraig Brady ve Q. Frank Xia tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/cksum>
Veya sisteminizde: **info '(coreutils) cksum invocation'**
## ÇEVİREN


© 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
