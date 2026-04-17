---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


grpck - grup dosyalarının tutarlılığını doğrular
## KULLANIM

* **grpck**

[*seçenekler*] [*group* [ *shadow* ]]
## AÇIKLAMA


**grpck** grup bilgilerinin tutarlılığını doğrular. */etc/group* ve */etc/gshadow* dosyalarındaki girdilerin geçerli bilgi içerip içermediğini ve uygun biçemde olup olmadığını denetler. Kullanıcıdan, hatalı biçimlendirilmiş veya hataları düzeltilemeyen girdileri silmesi istenir.

Her girdinin aşağıdakilere sahip olduğunu doğrulamak için denetim yapılır:
* bu

doğru sayıda alan
* bu
eşsiz ve geçerli grup ismi
* bu
geçerli grup belirteci (yalnızca */etc/group* için)
* bu
geçerli yönetici ve üye listesi
* bu
*/etc/group* içindeki sırayla */etc/gshadow* dosyasında girdinin karşılığı

Doğru sayıda alan ve benzersiz grup adı için yapılan denetimler ölümcüldür. Bir girdide yanlış sayıda alan varsa, kullanıcıdan tüm satırı silmesi istenir. Kullanıcı olumlu yanıt vermezse, diğer tüm denetimler atlanır. Yinelenen grup adına sahip bir girdinin silinmesi istenir, ancak kalan denetimler yine de yapılır. Diğer tüm hatalar uyarıdır ve kullanıcının hatayı düzeltmek için **groupmod**(8) komutunu çalıştırması önerilir.

*/etc/group* ve */etc/gshadow* dosyaları üzerinde işlem yapan komutlar, bozuk veya yinelenen girdileri değiştiremez. Böyle durumlarda **grpck** rahatsız edici girdileri kaldırmak için kullanılmalıdır.
## SEÇENEKLER


**grpck** öntanımlı olarak, */etc/group* ve */etc/gshadow* dosyaları üzerinde işlem yapar. *group* ve *shadow* ile bunların yerine başka dosyalar belirtilebilir.

**-r** ve **-s** seçenekleri birlikte kullanılamaz.

Bu komuta verilebilecek seçenekler şunlardır:
**-h**, **--help**
: Yardım metnini gösterir ve çıkar.

**-r**, **--read-only**
: **grpck** komutunu salt okunur kipte çalıştırır. Bu, değişikliklerle ilgili tüm soruların kullanıcı müdahalesi olmadan "no/hayır" olarak yanıtlanmasına neden olur.

**-R**, **--root** *CHROOT_DİZİNİ*
: Değişiklikleri *CHROOT_DİZİNİ*nde uygular ve *CHROOT_DİZİNİ*ndeki yapılandırma dosyaları kullanılır.

**-s**, **--sort**
: */etc/group* ve */etc/gshadow* dosyalarındaki girdileri grup kimliklerine göre sıralar.

**-S**, **--silence-warnings**
: Tartışmalı uyarıları, özellikle */etc/group* ve */etc/gshadow*'da listelenen grup üyeleri arasındaki tutarsızlıklar hakkındaki uyarıları kaldırır.

## YAPILANDIRMA


Bu aracın davranışını değiştirmek için */etc/login.defs* dosyasında bulunan aşağıdaki değişkenler kullanılabilir:
**MAX_MEMBERS_PER_GROUP** (tamsayı)
: Grup girdisi başına azami üye sayısı. Bu değere ulaşıldığında, */etc/group* içinde (aynı ad, aynı parola ve aynı grup kimliği ile) yeni bir grup girdisi (satır) başlatılır
  Öntanımlı değer 0 olup, grup üyelerinin sayısı için bir azami sınır olmadığı anlamına gelir.
  Bu özellik (grup bölme) grup dosyasındaki satır uzunluğunu sınırlamayı sağlar. NIS grupları için satırların 1024 karakterden uzun olmamasından emin olunmasını sağlamak için yararlıdır.
  Bir sınır belirtmek gerekliyse, 25 iyidir.
  Grup bölme (bu seçenek) tüm araçlarda desteklenmeyebilir (Shadow araçlarında bile). Gerçekten ihtiyaç duyulmadıkça bu seçenek kullanılmamalıdır.

## İLGİLİ DOSYALAR

```
**/etc/group**  - grupların hesap bilgileri
**/etc/gshadow** - güvenli grup bilgileri
**/etc/passwd** - Kullanıcı hesap bilgileri
```
## ÇIKIŞ DURUMU


**grpck** komutu şu değerlerle çıkar:
*0*
: başarılı

*1*
: geçersiz komut sözdizimi

*2*
: bir veya daha fazla grup girdisi geçersiz

*3*
: grup dosyaları açılamıyor

*4*
: grup dosyaları kilitlenemiyor

*5*
: grup dosyaları güncellenemiyor

## İLGİLİ BELGELER


**group**(5), **groupmod**(8), **gshadow**(5), **passwd**(5), **login.defs**(5), **pwck**(8), **shadow**(5).
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
