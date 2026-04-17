---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


suexec - harici uygulamaları çalıştırmadan önce kullanıcıyı değiştirir
## KULLANIM

* **suexec**

**-V**
## AÇIKLAMA


**suexec**, CGI uygulamalarını çalıştırmadan önce Apache HTTP Sunucusu tarafından kullanıcı değiştirmek için kullanılır. Bunu yapabilmek için sunucunun **root** tarafından çalıştırılmış olması gerekir. HTTP artalan süreci normalde **root** aidiyetinde çalışmadığından **suexec**'in çalıştırılabilir dosyasının sahibi **root** olmalı, setuid biti etkin (**u+s**) olmalı ve dosyaya **root** dışında hiç kimse yazamamalıdır.

**suexec** güvenlik modeli ve kavramlar hakkında bilgi edinmek için suexec belgesine (https://httpd.apache.org/docs/2.4/suexec.html) bakınız.
## SEÇENEKLER

**-V**
: **root** iseniz, bu seçenek **suexec** derleme seçeneklerini gösterir. Güvenlik sebebiyle tüm yapılandırma seçenekleri sadece derleme sırasında değiştirilebilir.

## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
