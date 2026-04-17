---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


shred - içeriğini gizlemek bazan da silmek için dosyanın üzerine yazar
## KULLANIM

* **shred**

[*SEÇENEK*]... [*DOSYA*]...
## AÇIKLAMA


Belirtilen *DOSYA*(ların) üzerine bir kaç defa yazarak pahalı donanım çözümleri ile bile dosya içeriğinin kurtarılabilmesini zorlaştırır.

Eğer *DOSYA* - ise standart çıktı işlem görür.

Uzun seçeneklerdeki zorunlu girdiler kısa seçenekler için de zorunludur.
**-f**, **--force**
: Eğer gerekli olursa yazma izni için izinleri değiştirir.

**-n**, **--iterations=***SAYI*
: Öntanımlı 25 defa üzerine yazma yerine *SAYI* defa üzerine yazar.

**--random-source=***DOSYA*
: Rasgele baytları *DOSYA*dan okur (öntanımlı: */dev/urandom*).

**-s**, **--size=***SAYI*
: *SAYI* baytı işlemden geçirir (K, M, G gibi sonekler kabul edilir).

**-u**
: Üzerine yazdıktan sonra dosyayı sıfırlar ve siler.

**--remove**[=*YÖNTEM*]
: **-u** gibidir ancak silmek için denetimi *YÖNTEM*e devreder. Aşağıya bakınız.

**-v**, **--verbose**
: İlerlemeyi gösterir.

**-x**, **--exact**
: Dosya boyutunu sonraki tam bloğa yuvarlamaz. Bu işlem, sıradışı dosyalar için öntanımlıdır.

**-z**, **--zero**
: İşlemi gizlemek için en son olarak üzerine sıfırlarla yazar

**--help**
: Yardım iletisini gösterir ve çıkar.

```
```
**--version**
: Sürüm bilgilerini gösterir ve çıkar.
  Eğer **--remove** (**-u**) belirtilmişse *DOSYA*(ları) siler. Öntanımlı değer dosyaları silmez çünkü bu komut genelde */dev/hda* gibi aygıt dosyaları üzerinde çalıştırılır ve o dosyalar genelde silinmemelidir. Seçimlik *YÖNTEM* ile bir dizin içeriğinin nasıl kaldırılacağı belirtilebilir:
  '**unlink**' => standart unlink çağrısı kullanılır.
  '**wipe**' => ayrıca addaki ilk baytları gizler.
  '**wipesync**' => ayrıca aygıta gizlenmiş her baytı eşler.
  '**wipesync**' öntanımlıdır, ancak daha masraflı olabileceği unutulmamalıdır.

**Dikkat:**
: **shred** komutu dosya sisteminin veriyi yerinde üzerine yazdığı varsayımına dayanır. Bu genelde yapılan işlemdir, fakat günümüzdeki pek çok dosya sistemi bu varsayıma uymaz. Buna ek olarak, dosya sistemi yedekleri ve uzak yansılar dosyanın silinemeyen kopyalarını taşıyabilir ve bu **shred** işleminden geçirilmiş bir dosyanın tekrar oluşturulabilmesini sağlayabilir. GNU coreutils belgelerinde ayrıntılı bilgi bulunabilir.

## YAZAN


Colin Plumb tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/shred>
Veya sisteminizde: **info '(coreutils) shred invocation'**
## ÇEVİREN


© 2006, 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
