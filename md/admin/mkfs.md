---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


mkfs - bir Linux dosya sistemi oluşturur
## KULLANIM

* **mkfs**

[*seçenekler*] [**-t** *ds-türü*] [*ds-seçenekleri*] *aygıt* [*ds-boyu*]
## AÇIKLAMA

**Uyarı:**
: Bu **mkfs**, dosya sistemine özel **mkfs**.*ds-türü* araçları lehine **kullanımdan kaldırılmıştır**.
  **mkfs**, genellikle sabit disklerde, Linux dosya sistemi oluşturmak için kullanılır. *aygıt*, dosya sistemi için, ya aygıtın adıdır (örneğin: */dev/hda1*, */dev/sdb2*) ya da dosya sistemine bağlandığı noktasının adıdır (örneğin: */*, */usr*, */home*). *ds-boyu* ise dosya sisteminde kullanılacak blok sayısını belirtmek için kullanılır.
  Dosya sisteminin başarıyla oluşturulması durumunda dönen değer 0; hata oluşması durumunda ise 1’dir.
  Aslında, **mkfs**, Linux içinde bulunan çeşitli dosya sistemi yapıcıları için bir önyüzdür (**mkfs**.*ds-türü*). Dosya sistemine özgü oluşturma araçları çeşitli dizinler altında aranır. Ayrıntılı bilgi için dosya sistemlerine özgü oluşturma araçlarının kılavuz sayfalarına bakınız.

## SEÇENEKLER

**-t**, **--type** *ds-türü*
: Oluşturulacak dosya sisteminin türü belirtilir. Şayet bu seçenek belirtilmemişse, öntanımlı dosya sistemi oluşturulur (şimdilik: ext2).

*ds-seçenekleri*
: Gerçek dosya sistemi oluşturucusuna gönderilen dosya sistemine özgü seçenekler belirtilir.

**-V**, **--version**
: Sürüm bilgisini gösterir ve çıkar.

**-v**, **--verbose**
: Kısa kullanım iletisi basmadığında ayrıntılı bir çıktı verir. Bu çıktıda, çalıştırılmış olan bütün dosya sistemine özgü komutları belirtir. Bu seçeneğin bir kereden fazla belirtilmesi, dosya sistemine özgü komutların yürütülmesini engeller. Bu durum sadece sınama amaçlı olarak kullanıma uygundur. Bunun dışında bir faydası yoktur.

## HATA AYIKLAMA


Bütün genel seçenekler önceden belirtilmeli ve dosya sistemine özgü seçenekler ile harmanlanmaMAlıdır. Bazı dosya sistemlerine özgü yazılımlar aygıt boyutunu kendiliklerinden tanıyamazlar ve boyut girdilerinin belirtilmesi gerektiriler.
## YAZANLAR


David Engel, Fred N. van Kempen, Ron Sommeling tarafından yazılmıştır. Bu kılavuz sayfası, Remy Card’ın ext2 dosya sistemi için olan sürümünden uyarlanmıştır.
## İLGİLİ BELGELER


**fs**(5), **badblocks**(8), **fsck**(8), **mkdosfs**(8), **mke2fs**(8), **mkfs.bfs**(8), **mkfs.ext2**(8), **mkfs.ext3**(8), **mkfs.ext4**(8), **mkfs.minix**(8), **mkfs.msdos**(8), **mkfs.vfat**(8), **mkfs.xfs**(8)
## GERİBİLDİRİM


Hata bildirimleri için https://github.com/util-linux/util-linux/issues adresindeki hata izleyici kullanılabilir.
## YARARLANIM


**mkfs** komutu util-linux paketinin bir parçası olup Linux Çekirdek Arşivinden indirilebilir: <https://www.kernel.org/pub/linux/utils/util-linux/>.
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
