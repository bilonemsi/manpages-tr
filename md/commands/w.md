---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


w - kim oturum açmış ve ne yapıyorsa gösterir
## KULLANIM

* **w**

[*seçenekler*] *kullanıcı* [...]
## AÇIKLAMA


**w** o anda makinede bulunan kullanıcılar ve süreçleri hakkında bilgileri görüntüler. Başlıkta sırayla, o anki saati, sistemin ne kadar süredir çalıştığını, oturumu açık kullanıcı sayısını ve son 1, 5 ve 15 dakika için sistem yük ortalamalarını gösterir

Her kullanıcı için şu girdiler gösterilir: kullanıcı adı, uçbirim adı, uzak konak, oturum süresi, boşta geçen süre, JCPU, PCPU ve kullanıcıların çalıştırdığı süreçlerin komut satırları.

JCPU zamanı, uçbirimde çalıştırılan tüm süreçler tarafından kullanılan zamandır. Artalanda çalışan eski süreçlerin değil artalanda halen çalışmakta olan süreçlerin kullandığı zamanı gösterir.

PCPU zamanı, "what" alanında gösterilen süreçler tarafından kullanılan zamandır
## SEÇENEKLER

**-h**, **--no-header**
: Başlık satırını göstermez.

**-u**, **--no-current**
: Geçerli süreci ve işlemci zamanını gösterirken kullanıcı adını yok sayar. Bunu taklit etmek için, **su** komutundan sonra sırayla **w** ve **w -u** komutları girilebilir.

**-s**, **--short**
: Kısa biçim kullanılır. Oturum, JCPU ve PCPU zamanları gösterilmez.

**-f**, **--from**
: FROM (uzak konak) alanını açıp kapar. Paketin dağıtıldığı halinde FROM alanı gösterilmez. Dağıtım ile gelen paketi oluşturan kişi veya sistem yöneticisi, paketi derlerken FROM alanının öntanımlı olarak gösterilmesini seçmiş olabilir.

**--help**
: Kullanım bilgilerini görüntüler ve çıkar.

**-i**, **--ip-addr**
: FROM (nereden) sütünunda konak adı yerine IP adresi basar.

**-V**, **--version**
: Sürüm bilgilerini görüntüler ve çıkar.

**-o**, **--old-style**
: Eski tarzda çıktı verir. Bir dakikadan kısa boşta geçen zamanlar için boş alan basar.

*kullanıcı*
: Yalnızca belirtilen *kullanıcı* için bilgi verir.

## ORTAM DEĞİŞKENLERİ

**PROCPS_USERLEN**
: Kullanıcı adı sütununun öntanımlı genişliğini geçersiz kılar. 8 öntanımlıdır.

**PROCPS_FROMLEN**
: FROM (nereden) sütununun öntanımlı genişliğini geçersiz kılar. 16 öntanımlıdır.

## İLGİLİ DOSYALAR

```
/var/run/utmp
  oturum açmış olanların bilgileri
/proc
  süreç bilgileri
 
```
## İLGİLİ BELGELER


**free**(1), **ps**(1), **top**(1), **uptime**(1), **utmp**(5), **who**(1).
## YAZAN


**w**, neredeyse tamamen Charles Blake tarafından, Larry Greenfield ve Michael K. Johnson'ın sürümünden faydalanılarak yeniden yazılmıştır.
## GERİBİLDİRİM


Hata bildirimi için lütfen <procps (at) freelists.org> adresini kullanın.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
