---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


faillog - faillog kayıtlarını gösterir veya başarısız oturum açma sayısını sınırlar
## KULLANIM

* **faillog**

[*seçenekler*]
## AÇIKLAMA


**faillog**, başarısızlık günlüğü veritabanının (*/var/log/faillog*) içeriğini görüntüler. Ayrıca başarısızlık sayaçlarını ve sınırlarını da ayarlayabilir. **faillog** girdisiz çalıştırıldığında, yalnızca oturum açmada başarısız olan kullanıcıların *faillog* kayıtlarını görüntüler.
## SEÇENEKLER


Bu komuta verilebilecek seçenekler şunlardır:
**-a**, **--all**
: Faillog veritabanında bir girdisi olan tüm kullanıcılar için *faillog* kayıtlarını görüntüler (veya üzerinde işlem yapar).
  Kullanıcı kimlikleri aralığı **-u** seçeneği ile belirlenebilir.
  Görüntüleme kipinde, bu hala mevcut kullanıcılarla sınırlıdır, ancak boş olsalar bile faillog girdileri görüntülenir.
  **-l**, **-m**, **-r**, **-t** seçenekleri ile kullanıcı oturum açmamış olsa bile kullanıcı kayıtları değiştirilir. Bu, silinen kullanıcıların kayıtlarını sıfırlamak veya bir dizi kullanıcı için politikayı önceden belirlemek için kullanışlıdır.

**-h**, **--help**
: Kullanım bilgilerini görüntüler ve çıkar.

**-l**, **--lock-secs** *SÜRE*
: Başarısız oturum açma girişiminden sonra hesabı *SÜRE* saniye kilitler.
  Bu seçenek için */var/log/faillog*'a yazma izni gerekir.

**-m**, **--maximum** *SAYI*
: Hesap devre dışı bırakıldıktan sonra azami başarısız oturum açma *SAYI*sını belirler.
  0 belirtilirse, başarısız oturum açma sayısı sınırlanmaz.
  Sisteme yönelik bir hizmet reddi saldırısını önlemek için root kullanıcısı için başarısız oturum açma *SAYI*sı daima 0 olmalıdır.
  Bu seçenek için */var/log/faillog*'a yazma izni gerekir.

**-r**, **--reset**
: Başarısız oturum açma sayacını sıfırlar.
  Bu seçenek için */var/log/faillog*'a yazma izni gerekir.

**-R**, **--root** *CHROOT_DİZİNİ*
: Değişiklikleri *CHROOT_DİZİNİ*nde uygular ve *CHROOT_DİZİNİ*ndeki yapılandırma dosyaları kullanılır.

**-t**, **--time** *SÜRE*
: *SÜRE* günden daha yeni faillog kayıtları gösterilir.

**-u**, **--user** *KULLANICI|ARALIK*
: Başarısızlık günlüğü sayaçları ve sınırlarından (**-l**, **-m** veya **-r** seçeneğiyle kullanılıyorsa) başka, kayıtları yalnızca belirtilen *KULLANICI*(lar) için görüntüler.
  Seçeneğe bir *KULLANICI* adı, sayısal bir *KULLANICI* kimliği veya kullanıcı kimlikleri için bir *ARALIK* belirtilebilir. *ARALIK* olarak kullanıcı kimliklerinin asgari ve azami değerleri (*UID_MIN-UID_MAX*), yalnızca asgari değeri (*UID_MIN-*) veya yalnızca azami değeri (*-UID_MAX*) belirtilebilir.

## YETERSİZLİKLER


**faillog**, yalnızca son başarısızlıktan bu yana oturum açmada başarılı olamayan kullanıcıları görüntüler. Son başarısızlığından bu yana başarılı oturum açmış bir kullanıcıyı görüntülemek için kullanıcıyı **-u** seçeneği ile, tüm kullanıcıları görüntülemek için **-a** seçeneğini belirtmek gerekir.
## İLGİLİ DOSYALAR

*/var/log/faillog*
: Oturum açma başarısızlıklarını günlükleme dosyası

## İLGİLİ BELGELER


**login**(1), **faillog**(5).
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
