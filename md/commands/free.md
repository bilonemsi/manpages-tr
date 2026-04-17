---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


free - sistemdeki kullanılmış ve serbest belleklerle ilgili bilgi verir
## KULLANIM

* **free**

[*seçenekler*]
## AÇIKLAMA


**free**, sistemdeki takas dosyası ve fiziksel bellekte bulunan boş ve kullanılmış alanların toplam miktarları hakkında bilgi verir. Ayrıca çekirdek tarafından kullanılan ara ve tampon bellekler hakkında da bilgi görüntüler. Bu bilgi */proc/meminfo* dosyasından toplanır. Gösterilen sütunlar:
**total**
: Kurulu toplam bellek (*/proc/meminfo*: MemTotal ve SwapTotal)

**used**
: Kullanılan bellek (=**total - free - buffers - cache**)

**free**
: Kullanılmamış bellek (*/proc/meminfo*: MemFree ve SwapFree)

**shared**
: (Çoğunlukla) *tmpfs* tarafından kullanılan bellek (*/proc/meminfo*: Shmem)

**buffers**
: Çekirdek tamponları için kullanılan bellek (*/proc/meminfo*: Buffers)

**cache**
: Sayfa önbelleği ve levhalar tarafından kullanılan bellek (*/proc/meminfo*: Cached ve SReclaimable)

**buff/cache**
: **buffers** ile **cache** toplamı

**available**
: Takas alanı hariç, yeni uygulamaları başlatmak için kalan yaklaşık bellek miktarı. **cache** veya **free** sütunlarındaki verilerin aksine, bu alan sayfa önbelleğini (Cached) ve ayrıca kullanımda olan öğeler nedeniyle tüm geri alınabilir bellek levhalarının (SReclaimable) geri alınamayacağını hesaba katar (*/proc/meminfo*: MemAvailable, 2.6.27+ çekirdeklerde öykünülmüş olarak ve 3.14+ çekirdeklerde bulunur, diğerlerinde **free** ile aynıdır).

## SEÇENEKLER

**-b**
: Bellek miktarı bayt cinsinden görüntülenir.

**-k**, **--kibi**
: Bellek miktarı kibibayt (kiB) cinsinden görüntülenir. Öntanımlıdır.

**-m**, **--mebi**
: Bellek miktarı mebibayt (MiB) cinsinden görüntülenir.

**-g**, **--gibi**
: Bellek miktarı gibibayt (GiB) cinsinden görüntülenir.

**--tebi**
: Bellek miktarı tebibayt (TiB) cinsinden görüntülenir.

**--pebi**
: Bellek miktarı pebibayt (PiB) cinsinden görüntülenir.

**--kilo**
: Bellek miktarı kilobayt (kB) cinsinden görüntülenir.

**--mega**
: Bellek miktarı megabayt (MB) cinsinden görüntülenir.

**--giga**
: Bellek miktarı gigabayt (GB) cinsinden görüntülenir.

**--tera**
: Bellek miktarı terabayt (TB) cinsinden görüntülenir.

**--peta**
: Bellek miktarı petabayt (PB) cinsinden görüntülenir.

```
```
**-h**, **--human**
: Tüm çıktı alanları 3 basamakla ifade edilebilen en küçük birimde, birimleriyle birlikte gösterilir. Aşağıdaki birimler kullanılır:
  B = bayt
  Ki = kibibayt
  Mi = mebibayt
  Gi = gibibayt
  Ti = tebibayt
  Pi = pebibayt


Birim eksikse ve eksbibaytlık bellek veya takas alanı varsa tebibaytlık miktarlar ve sütunlar başlığa hizalanamayabilir.
**-w**, **--wide**
: Geniş kipe geçer. Satırlar 80 karakterden uzun üretilir. Bu kipte **buffers** ve **cache** iki ayrı sütunda gösterilir.

**-c**, **--count** *sayı*
: Sonucu *sayı* kere gösterir ve çıkar. **-s** seçeneğiyle birlikte kullanılmalıdır.

**-l**, **--lohi**
: Düşük ve yüksek bellek kullanımı hakkında ayrıntılı bilgi verir.

**-s**, **--seconds** *gecikme*
: İstatistikler *gecikme* saniyelik gecikmelerle sürekli tekrarlanır. Ondalık basamakları ayırmak için . veya , kullanarak gerçek sayılar da belirtebilirsiniz. Mikromaniyelik gecikme süreleri için **usleep**(3) kullanılmıştır.

**-t**, **--total**
: Sütun toplamlarını içeren bir satır görüntülenir.

**--help**
: Kullanım bilgilerini görüntüler.

**-V**, **--version**
: Sürüm bilgilerini görüntüler.

## İLGİLİ DOSYALAR

* "*/proc/meminfo*"

bellek bilgileri
## ÇEŞİTLİ


**shared** sütununun değeri 2.6.32 çekirdeklerden önce sıfır idi.
Yazılım hatalarını lütfen <procps (at) freelists.org> adresine bildiriniz.
## İLGİLİ BELGELER


**ps**(1), **slabtop**(1), **top**(1), **vmstat**(8).
## TELİF HAKKI


Matt Welsh © 1993. Lisans GPLv2+: GNU GPL sürüm 2 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## ÇEVİREN


© 2004, 2006 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
