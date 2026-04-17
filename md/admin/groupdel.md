---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


groupdel - bir grubu siler
## KULLANIM

* **groupdel**

[*seçenekler*] *GRUP*
## AÇIKLAMA


**groupdel** komutu, sistem hesap dosyalarını düzenler ve *GRUP* olarak belirtilen gruba ait bütün girdileri siler. Silinmek istenen grup, sistemde varolmalıdır.
## SEÇENEKLER

**-f**, **--force**
: Bu seçenek, **groupadd** komutunun eklemeye çalıştığı grup sistemde zaten var ise, başarılı durum koduyla çıkmasını sağlar. **-g** seçeneği ile kullanıldığında ve belirtilen *grup-kimliği* mevcutsa diğer (eşsiz) grup kimliği seçilir (yani **-g** kapatılır).

**-h**, **--help**
: Yardım metnini gösterir ve çıkar.

**-R**, **--root** *CHROOT_DİZİNİ*
: Değişiklikleri *CHROOT_DİZİNİ*nde uygular ve *CHROOT_DİZİNİ*ndeki yapılandırma dosyaları kullanılır.

**-P**, **--prefix** *PREFIX_DİZİNİ*
: Değişiklikleri *PREFIX_DİZİNİ*nde uygular ve *PREFIX_DİZİNİ*ndeki yapılandırma dosyaları kullanılır. Bu seçenek chroot yapmaz ve çapraz derlemeye hazırlık için tasarlanmamıştır. Bazı sınırlamalar: NIS ve LDAP kullanıcı ve grupları doğrulanmaz. PAM kimlik kanıtlaması konak dosyalarını kulllanılır. SELinux desteklenmez.

## YETERSİZLİKLER


Varolan herhangi bir kullanıcının birincil grubunu silemeyebilirsiniz. Grubu silmeden önce bu kullanıcıyı sistemden kaldırmak zorundasınız.

Silme işleminden sonra, silinen grup numarasına ait herhangi bir dosya kalmadığından emin olmak için bütün dosya sistemlerini kontrol etmelisiniz.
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
```
## ÇIKIŞ DURUMU


**groupdel** komutu şu değerlerle çıkar:
*0*
: başarılı

*2*
: geçersiz sözdizimi

*6*
: böyle bir grup yok

*8*
: kullanıcının birincil grubu silinemiyor

*10*
: */etc/group* dosyası güncellenemiyor

## İLGİLİ BELGELER


**chfn**(1), **chsh**(1), **passwd**(1), **gpasswd**(1), **groupadd**(8), **groupmod**(8), **login.defs**(5), **useradd**(8), **userdel**(8), **usermod**(8).
## ÇEVİREN


© 2004 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
