---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


groupmod - bir grubun niteliklerini düzenler
## KULLANIM

* **groupmod**

[*seçenekler*] *GRUP*
## AÇIKLAMA


**groupmod** komutu, belirtilen *GRUP*a ait bilgilerdeki değişiklikleri, sistem hesap dosyaları üzerinde değiştirmek için kullanılır.
## SEÇENEKLER


Bu komuta verilebilecek seçenekler şunlardır:
**-a**, **--append** *grup-kimliği*
: Grup üyeleri **-U** ile belirtilmişse onları değiştirmek yerine mevcut üye listesine ekler.

**-g**, **--gid** *grup-kimliği*
: *grup-kimliği* sıfırdan büyük bir tamsayı olmalıdır. **–o** seçeneği belirtilmediği sürece bu değer benzersiz olmalıdır.
  Grubu birincil grup olarak kullanan kullanıcılar grubu birincil grup olarak tutmak için güncellenir.
  Dosya grup numarası, eski grup numarası olan bütün dosyaların dosya grup numaraları el ile değiştirilmelidir.
  /etc/login.defs dosyasındaki **GID_MIN, GID_MAX, SYS_GID_MIN** ve **SYS_GID_MAX** değerleri üzerinden denetim yapılmaz.

**-h**, **--help**
: Yardım metnini gösterir ve çıkar.

**-n**, **--new-name** *YENİ-GRUP*
: *GRUP* ile belirtilen grubun adını *YENİ-GRUP* olarak değiştirir.

**-o**, **--non-unique**
: **–g** seçeneği ile birlikte kullanıldığında grup kimliğinin eşsiz olmayan bir değerle değiştirilmesini sağlar.

**-p**, **--password** *PAROLA*
: **crypt**(3) tarafından döndürülen gibi şifreli parola. Parolanın devre dışı bırakılması öntanımlıdır.

**Bilgi:**
: Süreçleri listeleyen kullanıcılara parola (veya şifreli parola) görünür olacağından bu seçeneğin kullanımı önerilmemektedir.


*PAROLA* sistemin parola politikasına uygun olmalıdır.
**-R**, **--root** *CHROOT_DİZİNİ*
: Değişiklikleri *CHROOT_DİZİNİ*nde uygular ve *CHROOT_DİZİNİ*ndeki yapılandırma dosyaları kullanılır.

**-P**, **--prefix** *PREFIX_DİZİNİ*
: Değişiklikleri *PREFIX_DİZİNİ*nde uygular ve *PREFIX_DİZİNİ*ndeki yapılandırma dosyaları kullanılır. Bu seçenek chroot yapmaz ve çapraz derlemeye hazırlık için tasarlanmamıştır. Bazı sınırlamalar: NIS ve LDAP kullanıcı ve grupları doğrulanmaz. PAM kimlik kanıtlaması konak dosyalarını kulllanılır. SELinux desteklenmez.

**-U**, **--users**
: Grup üyeleri olarak eklenecek kullanıcıların listesi.
  Öntanımlı davranış **login.defs**(5) dosyasında **USERGROUPS_ENAB** değişkeni ile tanımlanır (**-g**, **-N** ve **-U** seçenekleri belirtilmezse.)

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
**/etc/group**   - grupların hesap bilgileri
**/etc/gshadow**  - güvenli grup bilgileri
**/etc/login.defs** - Shadow parola yapılandırma dosyası
**/etc/passwd**   - Kullanıcı hesap bilgileri
```
## ÇIKIŞ DURUMU


**groupmod** komutu şu değerlerle çıkar:
*0*
: E_SUCCESS: başarılı

*2*
: E_USAGE: geçersiz komut sözdizimi

*3*
: E_BAD_ARG: seçenek girdisi geçersiz

*4*
: E_GID_IN_USE: grup kimliği zaten kullanılıyor

*6*
: E_NOTFOUND: böyle bir grup yok

*9*
: E_NAME_IN_USE: grup ismi zaten kullanılıyor

*10*
: E_GRP_UPDATE: */etc/group* dosyası güncellenemiyor

*11*
: E_CLEANUP_SERVICE: temizlik hizmeti kurulamıyor

*12*
: E_PAM_USERNAME: pam ile kullanılacak kullanıcı ismi saptanamadı

*13*
: E_PAM_ERROR: pam bir hata döndürdü, hata iletisi için syslog günlüğünde groupmod ile ilgili iletiye bakın

## İLGİLİ BELGELER


**chfn**(1), **chsh**(1), **passwd**(1), **gpasswd**(1), **groupadd**(8), **groupdel**(8), **login.defs**(5), **useradd**(8), **userdel**(8), **usermod**(8).
## ÇEVİREN


© 2004 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
