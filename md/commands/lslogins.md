---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


lslogins - sistemde bilinen kullanıcılar hakkında bilgi görüntüler
## KULLANIM

* **lslogins**

[*seçenekler*] [**-s**|**-u** [=*kullanıcı-kimliği*]] [**-g** *gruplar*] [**-l** *kullanıcılar*] [*kullanıcı*]
## AÇIKLAMA


*/var/log/wtmp* ve */var/log/btmp* günlüklerini, */etc/shadow* (gerekirse) ve */etc/passwd* dosyasını inceleyip istenen verileri çıktılar.

İsteğe bağlı *kullanıcı* adı girdisi, **lslogins**'in yalnızca belirtilen kullanıcıyla ilgili kullanılabilir tüm ayrıntıları görüntülemesini sağlar. Bu durumda çıktı biçemi **-l** veya **-g** ile elde edilenden farklıdır ve bilinmeyen kullanıcı adı bir hata olarak bildirilir.

Öntanımlı olarak, sistemdeki tüm kullanıcılar hakkındaki bilgiler listelenir.
## SEÇENEKLER


Uzun seçeneklerdeki zorunlu girdiler kısa seçenekler için de zorunludur.
**-a**, **--acc-expiration**
: Son parola değişiklik tarihi ve hesap sona erme tarihi ile ilgili verileri görüntüler (daha fazla bilgi için **shadow**(5) sayfasına bakın). (root yetkilerini gerektirir.)

**--btmp-file** *yol*
: *btmp* yerine belirtilen *yol* kullanılır.

**-c**, **--colon-separate**
: Her kullanıcının bilgileri birer satıra değil iki nokta üst üste imleri arasına konur.

**-e**, **--export**
: Veriyi *İSİM=DEĞER* çiftleri olarak gösterir. **--shell** seçeneğine bakınız.

**-f**, **--failed**
: Kullanıcıların son başarısız oturum açma girişimleriyle ilgili verileri görüntüler.

**-G**, **--supp-groups**
: Ek gruplar hakkında bilgi görüntüler.

**-g**, **--groups** *gruplar*
: Yalnızca gruplara ait kullanıcıların verilerini gösterir. Birden fazla grup virgüllerle ayrılarak belirtilebilir. Bilinmeyen grup adları yoksayılır.
  Kullanıcı (örneğin, */etc/group* içinde) açıkça grup üyesi olarak belirtilmemişse kullanıcı ve grup arasındaki ilişkinin birincil grup için görünmez olabileceğini unutmayın. **lslogins** komutu grupları tararsa, yalnızca gruplar veritabanını kullanır ve birincil grup kimlikli kullanıcı veritabanı hiç kullanılmaz.

**-L**, **--last**
: Kullanıcıların son açtıkları oturumların bilgilerini görüntüler.

**-l**, **--logins** *kullanıcılar*
: Yalnızca *kullanıcılar* (kullanıcı adları veya kullanıcı kimlikleri) ile belirtilen kullanıcıların verilerini gösterir. Birden fazla girdi virgüllerle ayrılarak belirtilebilir. Bilinmeyen kullanıcı adları veya kullanıcı kimlikleri yoksayılır.

**-n**, **--newline**
: Her bilgi ayrı bir satırda gösterilir.

**--noheadings**
: Başlık satırı çıktılanmaz.

**--notruncate**
: Çıktı kırpılmaz.

**--output-all**
: Tüm sütunlar çıktılanır. Desteklenen sütunların listesi için **--help** seçeneği kullanılabilir.

**-p**, **--pwd**
: Oturum hakkında bilgi parolaya göre görüntülenir (bkz: **-afL** seçenekleri).

**-r**, **--raw**
: Ham çıktı görüntülenir (sütunsuz).

**-s**, **--system-accs**
: Sistem hesaplarını gösterir. Bunlar, nobody veya nfsnobody (UID 65534) hariç olmak üzere öntanımlı olarak 101 ila 999 (dahil) arasındaki tüm hesaplardır. Bu sabit kodlanmış aralık, */etc/login.defs* dosyasındaki **SYS_UID_MIN** ve **SYS_UID_MAX** yapılandırma değişkenleri ile geçersiz kılınabilir.

**--time-format** *biçem*
: Çıktı zaman damgası biçemini **short**, **full** veya **iso** olarak tanımlar. **short** öntanımlı olup bu zaman biçemi alan açısından verimli ve insan tarafından okunabilir olacak şekilde tasarlanmıştır.

**-u**, **--user-accs**
: Kullanıcı hesaplarını gösterir. Bunlar, nobody veya nfsnobody (UID 65534) hariç olmak üzere, öntanımlı olarak 1000'in üzerinde (dahil) kullanıcı kimliğine sahip hesapların tamamıdır. Sabit kodlanmış 1000 öntanımlı değeri, */etc/login.defs* dosyasındaki **UID_MIN** ve **UID_MAX** yapılandırma değişkenleri ile geçersiz kılınabilir.

**-h**, **--help**
: Kullanım bilgisini görüntüler ve çıkar.

**-v**, **--version**
: Sürüm bilgisini görüntüler ve çıkar.

**--wtmp-file** *yol*
: *wtmp* yerine belirtilen *yol* kullanılır.

**--lastlog** *yol*
: **lastlog**(8) için belirtilen *yol* kullanılır.

**-y**, **--shell**
: Sütun adı, yalnızca kabuk değişken tanımlayıcıları için izin verilen karakterleri içerecek şekilde değiştirilir. Bu, örneğin **--export** ile kullanılabilir. Bu özelliğin 2.37 sürümünde **--export** için otomatik olarak etkinleştirildiğini, ancak uyumluluk sorunları nedeniyle artık aynı davranışın **--shell** seçeneğinden istenmesi gerektiğini unutmayın.

**-Z**, **--context**
: Kullanıcının güvenlik bağlamını gösterir.

**-z**, **--print0**
: Kullanıcı girdileri satır sonu yerine boş (\0) karakterle sınırlanır.

## ÇIKIŞ DURUMU

**0**
: Başarılı.

**1**
: Yanlış girdi belirtilmiş.

**2**
: Ciddi bir hata oluşmuş (örn, bozuk günlük kaydı).

## EK BİLGİ


Öntanımlı kullanıcı kimliği eşikleri */etc/login.defs* dosyasından okunur.
## TARİHÇE


**lslogins** uygulaması için, ilk olarak FreeBSD 4.10'da ortaya çıkan **logins** uygulamasından esinlenmiştir.
## GERİBİLDİRİM


Hata bildirimleri için: <https://github.com/util-linux/util-linux/issues>
## YAZAN


Ondrej Oprala ve Karel Zak tarafından yazılmıştır.
## TELİF HAKKI


Telif hakkı © 2014 Ondrej Oprala. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


**group**(5), **passwd**(5), **shadow**(5), **utmp**(5).
## KULLANILABİLİRLİK


**lslogins** komutu util-linux paketinin bir parçası olup Linux Çekirdeği Arşivinden indirilebilir:
<https://www.kernel.org/pub/linux/utils/util-linux/>
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
