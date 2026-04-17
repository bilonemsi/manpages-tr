---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


cryptdir - bir dizindeki bütün dosyaları şifreler
decryptdir - bir dizindeki bütün dosyaların şifrelemesini kaldırır
## KULLANIM

* **cryptdir**

[ *dizin* ]
* **decryptdir**
[ *dizin* ]
## GİRİŞ


**cryptdir** geçerli dizindeki bütün dosyaları (ya da girdi olarak verilen bir dizindeki bütün dosyaları) şifreler. Eğer komut **decryptdir** olarak kullanılırsa bu sefer bütün dosyaların şifrelemeleri kaldırılır (aynı yazılım, farklı isim).
## AÇIKLAMA


Şifreleme esnasında, güvenlik sebebi ile parola iki kere girilir. İstemediğiniz bir parola ile dosyaları şifrelemek talihsizlik olurdu.

Şifrelemeler kaldırılırken, bunun aksine, parola sadece bir kez girilir. Şayet yanlış parola girilirse, bir zarar gelmez.

Şifreli dosyalar *.crypt* uzantısına sahip olurlar. Bu, dosyaların ikinci kez şifrelenmelerini engeller. Şifre kaldırma esnasında bu uzantı silinir. Böylece şifreli bir dizine başka dosyaları çekinmeden ekleyebilir ve bu dizinde **cryptdir** komutunu önceden şifreli dosyaları dert etmeden çalıştırabilirsiniz.
## HATALAR


Bu kılavuz sayfası komutun programından daha uzun.
## İLGİLİ BELGELER


"Exploring Expect: A Tcl-Based Toolkit for Automating Interactive Programs", Don Libes, O'Reilly and Associates, January 1995.
## YAZAN


Don Libes (National Institute of Standards and Technology) tarafından yazılmıştır.
## ÇEVİREN


© 2004 Emin İslam Tatlı
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
