---
tags: ['linux', 'manpage', 'turkish', 'admin', 'administration', 'system_admin']
---

## İSİM


runlevel - geçerli ve bir önceki sistem çalışma seviyelerini gösterir
## KULLANIM

* **runlevel**

[*SEÇENEKLER*...]
## ÖN BİLGİ


"Çalışma seviyeleri", SysV init'te kullanılan hizmet gruplarını başlatmanın ve durdurmanın eski bir yoludur. Systemd, çalışma düzeylerini hedeflere ve **runlevel** gibi ilişkili çalıştırılabilirlere eşleyen bir uyumluluk katmanı sağlar. Bununla birlikte, belirli bir zamanda yalnızca bir çalışma seviyesi "etkin" olabilirken, systemd aynı anda birden fazla hedefi etkinleştirebilir, bu nedenle çalışma seviyelerine eşleme kafa karıştırıcı ve yalnızca yaklaşıktır. Çalışma seviyeleri yeni kodda kullanılmamalıdır. Çoğunlukla, çekirdek önyüklemesinde girdilerle eşleşen sistemd hedeflerine başvurmanın kestirme bir yolu olarak kullanışlıdır.

tab(:);
l1 1l.
**Seviye** :**Hedef**
T{
0
T}:T{
poweroff.target (kapatma)
T}
T{
1
T}:T{
rescue.target (kurtarma)
T}
T{
2, 3, 4
T}:T{
multi-user.target (çok kullanıcılı)
T}
T{
5
T}:T{
graphical.target (masaüstü)
T}
T{
6
T}:T{
reboot.target (yeniden başlatma)
T}
## AÇIKLAMA


**runlevel** önceki ve geçerli SysV çalışma seviyesi biliniyorsa bunu gösterir.

İki çalışma seviyesi karakteri, tek bir boşluk karakteriyle ayrılır. Bir çalışma seviyesi belirlenemezse, bunun yerine **N** yazılır. İkisi de belirlenemezse, "unknown" (bilinmiyor) kelimesi yazılır.

Ortam değişkenleri ile geçersiz kılınmadıkça, son çalışma seviyesi değişiklikleri için utmp veritabanına bakılır.
## SEÇENEKLER


Aşağıdaki seçenekler kullanılabilir:
**--help**
: Kısa bir yardım metni basar ve çıkar.

## ÇIKIŞ DURUMU


Başarı durumunda 0, başarısızlık durumunda sıfırdan farklı bir değer ile çıkar.
## ORTAM DEĞİŞKENLERİ

**RUNLEVEL**
: Tanımlıysa, **runlevel** geçerli çalışma seviyesi olarak değişkenin değerini gösterir ve utmp'yi yok sayar.

**PREVLEVEL**
: Tanımlıysa, **runlevel** önceki çalışma seviyesi olarak değişkenin değerini gösterir ve utmp'yi yok sayar.

## İLGİLİ DOSYALAR

*/run/utmp*
: **runlevel** komutunun önceki ve geçerli çalışma seviyelerini okuduğu utmp veritabanı.

## İLGİLİ BELGELER


**systemd**(1), **systemd.target**(5), **systemctl**(1).
## ÇEVİREN


© 2003 Yalçın Kolukısa
© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
