---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


info - info belgeleri okur
## KULLANIM

* **info**

[*SEÇENEK*]... [*MENU-ÖĞESİ*]...
## AÇIKLAMA


İnfo biçemli belgeleri okur.
### Sıkça kullanılan seçenekler

**-a**, **--all**
: Eşleşen tüm info belgeleri kullanılır.

**-k**, **---apropos=***DİZGE*
: Tüm info belgelerinin tüm indislerinde *DİZGE* aranır.

**-d**, **--directory=***DİZİN*
: *DİZİN* **INFOPATH**'a eklenir.

**-f**, **--file=***BELGE*
: Ziyaret edilecek info belgesini belirler.

**-h**, **--help**
: Yardım metnini gösterir ve çıkar.

**--index-search=***DİZGE*
: *DİZGE* indisli düğüme gider.

**-n**, **--node=***DÜĞÜM*
: İlk ziyaret edilen info dosyasındaki *DÜĞÜM* adını belirler.

**-o**, **--output=***DOSYA*
: Seçilen düğümler *DOSYA*ya çıktılanır.

**-O**, **--show-options**, **--usage**
: Komut satırı seçenekleri düğümüne gider.

**--subnodes**
: Menü öğelerini sırayla iç içe çıktılar.

**-v**, **--variable** *İSİM=DEĞER*
: *DEĞER*, info değişkeni *İSİM*e atanır.

**--version**
: Sürüm bilgilerini gösterir ve çıkar.

**-w**, **--where**, **--location**
: Info dosyasının fiziksel konumunu gösterir.
  Varsa, seçenek olmayan ilk girdi, başlatılacak menü girdisi olup **INFOPATH** boyunca tüm 'dir' dosyalarında aranır. Yoksa, **info** tüm 'dir' dosyalarını birleştirir ve sonucu gösterir. Kalan girdiler, ziyaret edilen ilk düğüme göreli menü öğelerinin adları olarak değerlendirilir.
  Kısayol tuşlarının özeti için, **info** içinde H tuşlayın.

## ÖRNEKLER

* "info"

En tepedeki dir menüsünü gösterir.
* "info
**info** uygulamasının info belgesini gösterir.
* "info
En tepedeki emacs düğümünden başlar.
* "info
emacs belgesindeki buffers menü öğesini seçer.
* "info
emacs belgesindeki Files düğümünden başlar.
* "info
Files düğümünü başlatmanın başka bir yolu.
* "info
emacs komut satırı seçenekleri düğümünden başlar.
* "info
emacs belgesinin tamamını out.txt dosyasına döker.
* "info
dir menüsünü araştırmadan ./foo.info dosyasını gösterir.
## GERİBİLDİRİM


Hata bildirimleri için: <bug-texinfo (at) gnu.org>
Genel sorular ve fikir alışverişi için: <help-texinfo (at) gnu.org>
Texinfo sayfası: <http://www.gnu.org/software/texinfo/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**info** komutu ile ilgili kapsamlı bir kılavuz Texinfo olarak mevcuttur. **info** uygulaması düzgün bir şekilde sisteminizde mevcutsa,

**info info**

komutu ile bu kılavuzu görüntüleyebilirsiniz. (Veya Emacs kullanıyorsanız, M-x sizi belgeye yönlendirecektir.)
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
