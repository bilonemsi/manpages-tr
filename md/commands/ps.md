---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


ps - mevcut süreçlerin anlık görüntüsünü listeler
## KULLANIM

* **ps**

[*seçenekler*]
## AÇIKLAMA


**ps**, etkin süreçlerin bir seçimi hakkında bilgi görüntüler. Seçimin ve görüntülenen bilgilerin yinelenerek güncellemesi isteniyorsa, bunun yerine **top** kullanılabilir.

**ps**'nin bu sürümü birkaç çeşit seçenek kabul eder:
* 1.

Gruplanabilen ve önünde bir tire olması gereken UNIX seçenekleri.
* 2.
Gruplanabilen ve kısa çizgi ile kullanılmaması gereken BSD seçenekleri.
* 3.
Önlerinde iki tire bulunan GNU uzun seçenekleri.

Farklı türdeki seçenekler özgürce karıştırılabilir, ancak çakışmalar ortaya çıkabilir. **ps**'nin uyumlu olduğu birçok standart ve birçok **ps** gerçeklenimi olması nedeniyle işlevsel olarak aynı olan bazı özdeş seçenekler vardır.

**ps -aux**'un **ps aux**'dan farklı olduğu unutulmamalıdır. POSIX ve UNIX standartları, **ps -aux**'un *x* adlı bir kullanıcının sahip olduğu tüm süreçleri ve **-a** seçeneği tarafından seçilecek tüm süreçleri yazdırmasını gerektirir. Eğer *x* adlı kullanıcı yoksa **ps**, komutu **ps -aux** olarak yorumlayıp uyarı verebilir. Bu davranış, eski komut dosyalarından ve alışkanlıklardan yenisine geçişe yardımcı olmayı amaçlamaktadır. Kırılgandır, değişebilir ve bu nedenle güvenilmemelidir.

Öntanımlı olarak **ps**, geçerli kullanıcıyla aynı etkin kullanıcı kimliğine (**euid=***EKK*) sahip ve çağrıldığı uçbirimle ilişkili tüm süreçleri seçer. Süreç kimliğini (**pid=***SK*), süreçle ilişkili uçbirimi (**tname=***UÇBİRİM*), *[GG-]SS:DD:ss* biçiminde (**time=***ZAMAN*) birikimli işlemci süresini ve çalıştırılabilir adı (**comm=***KOMUT*) görüntüler. Çıktı öntanımlı olarak sıralanmamıştır.

BSD tarzı seçeneklerin kullanılması, öntanımlı ekrana süreç durumunu (**stat=***DURUM*) ekler ve komut adı yerine komut girdilerini (**args=***KOMUT*) gösterir. Bunu **PS_FORMAT** ortam değişkeni ile geçersiz kılabilirsiniz. BSD tarzı seçeneklerin kullanılması, kullanıcı aidiyetinde olan diğer uçbirimlerdeki süreçleri içerecek şekilde süreç seçimini de değiştirir; bu ayrıca, diğer kullanıcıların sahibi olduğu veya bir uçbirimde olmayan süreçleri hariç tutmak için ayrıştırılan tüm süreçlerin kümesi olacak şekilde seçimi ayarlamak olarak da tanımlanabilir.

Aşağıda açıklananlar dışında, süreç seçim seçenekleri artımlıdır. Öntanımlı seçim yok sayılır ve ardından seçilen süreçler görüntülenecek süreçler grubuna eklenir. Bu nedenle, belirtilen seçim koşullarından herhangi birini karşılayan süreç gösterilir.
## ÖRNEKLER

* "Örnek
```
**ps -e
ps -ef
ps -eF
ps -ely
```
* "Örnek
```
**ps ax
ps axu
```
* "Örnek
```
**ps -ejH
ps axjf
```
* "Örnek
```
**ps -eLf
ps axms
```
* "Örnek
```
**ps -eo euser,ruser,suser,fuser,f,comm,label
ps axZ
ps -eM
```
* "Örnek
```
**ps -U root -u root u**
```
* "Örnek
```
**ps -eo pid,tid,class,rtprio,ni,pri,psr,pcpu,stat,wchan:14,comm
ps axo stat,euid,ruid,tty,tpgid,sess,pgrp,ppid,pid,pcpu,comm
ps -Ao pid,tt,user,fname,tmout,f,wchan
```
* "Örnek
```
**ps -C syslogd -o pid=**
```
* "Örnek
```
**ps -q 42 -o comm=**
```
## BASİT SÜREÇ SEÇİMİ

**a**
: Bazı BSD tarzı ("-" olmadan) seçenekler kullanıldığında veya **ps** kişiliği BSD-gibi olduğunda, tüm süreçler kümesine uygulanan BSD tarzı "yalnızca kendiniz" kısıtlamasını kaldırır. Başka bir deyişle, bu şekilde seçilen süreçler kümesine ek olarak bu seçenek, **ps**'nin tüm uçbirimli süreçleri listelemesine veya **x** seçeneğiyle birlikte kullanıldığında tüm süreçleri listelemesine neden olur.

**-A**, **-e**
: Tüm süreçleri seçer.

**-a**
: Bir uçbirimle ilişkili olmayan süreçler ve oturum liderleri (bkz. **getsid**(2)) hariç tüm süreçler seçilir.

**-d**
: Oturum liderleri hariç tüm süreçler seçilir.

**g**
: Gerçekten hepsi, oturum liderleri bile. Bu seçenek eskidir ve gelecekteki bir sürümde kullanımdan kaldırılabilir. Normalde örtük olarak **a** seçeneği tarafından uygulanır ve yalnızca sunos4 kişiliğinde çalışırken kullanışlıdır.

**-N**, **--deselect**
: Belirtilen koşullara uyanlar hariç tüm süreçler seçilir (seçimi geçersiz kılar).

**T**
: Bu uçbirimle ilişkili tüm süreçleri seçer. Girdisiz olarak **t** ile özdeş.

**r**
: Seçimi çalışan süreçlerle sınırlar.

**x**
: Bazı BSD tarzı ("-" olmadan) seçenekler kullanıldığında veya **ps** kişiliği BSD-gibi olduğunda, tüm süreçler kümesine uygulanan BSD tarzı "uçbirimi olmalıdır" kısıtlamasını kaldırır. Başka bir deyişle, bu şekilde seçilen süreçler kümesine ek olarak bu seçenek, **ps**'nin size ait (**ps** ile aynı etkin kullanıcı kimlikli) tüm süreçleri listelemesine veya **a** seçeneğiyle birlikte kullanıldığında tüm süreçleri listelemesine neden olur.

## LİSTEYE GÖRE SÜREÇ SEÇİMİ


Bu seçenekler, boşluk veya virgül ayraçlı bir liste biçiminde tek bir girdi kabul eder ve her seçenek birden çok kez kullanılabilir. Örnek:
```
**ps -p "1 2" -p 3,4**
```
*123*p *-123*
: **--pid** *123* ile özdeş.

**-C** *KOMUTLAR*
: Komut adına göre seçer. *KOMUTLAR* listesinde çalıştırılabilir dosya adı verilen süreçleri seçer. DİKKAT: Komut adı ile komut satırı aynı değildir. Önceki procps ve çekirdek sürümlerinde komut adı 15 karaktere indirilmişti. Bu sınırlama artık her ikisinde de mevcut değil. Yalnızca 15 karakterlik eşleştirmeye güvendiyseniz, artık bir eşleşme alamayabilirsiniz.

**-G** *GRUPLAR*p **--Group** *GRUPLAR*
: Gerçek grup kimliği veya adına göre seçer. Bu, gerçek grup adı veya numarası *GRUPLAR* listesinde olan süreçleri seçer. Gerçek grup kimliği, süreci oluşturan kullanıcının grubunu tanımlar, bkz: **getgid**(2).

**-g** *GRUPLAR*
: Oturuma göre veya etkin grup adına göre seçer. Oturuma göre seçim, birçok standart tarafından belirtilir, ancak etkin gruba göre seçim, diğer birçok işletim sisteminin kullandığı mantıksal bir davranıştır. Bu **ps**, liste tamamen sayısal olduğunda (oturumlarda olduğu gibi) oturuma göre seçecektir. Grup kimliği numaraları, yalnızca bazı grup adları da belirtildiğinde çalışır. Bkz: **-s** ve **--group** seçenekleri.

**--group** *GRUPLAR*
: Etkin grup kimliği veya adına göre seçer. Etkin grup adı veya kimliği *GRUPLAR* listesinde olan süreçleri seçer. Etkin grup kimliği, dosya erişim izinleri süreç tarafından kullanılan grubu tanımlar (bkz. **getegid**(2)). **-g** seçeneği genellikle **--group** yerine kullanılır.

**p** *SKİMLİKLERİ*p **-p** *SKİMLİKLERİ*p **--pid** *SKİMLİKLERİ*
: Süreç kimliğine göre seçer. Süreç kimliği *SKİMLİKLERİ* listesinde olan süreçleri seçer.

**--ppid** *ESKİMLİKLERİ*
: Üst (ebeveyn) süreç kimliği *ESKİMLİKLERİ* listesinde olan süreçleri seçer. Yani, *ESKİMLİKLERİ* listesindeki süreçlerin çocukları olan süreçleri seçer.

**q** *SKİMLİKLERİ*p **-q** *SKİMLİKLERİ*p **--quick-pid** *SKİMLİKLERİ*
: Süreç kimliğine göre seçer (hızlı kip). Bu, düreç kimlik numaraları *SKİMLİKLERİ* listesinde görünen süreçleri seçer. Bu seçenek ile **ps**, sadece *SKİMLİKLERİ* listesindeki süreç kimlikleri için gerekli bilgileri okur ve ek ayrıştırma kurallarını uygulamaz. Süreç kimlikleri sıralanmaz ve sıra korunur. Bu kipte ek seçim seçeneklerine, sıralamaya ve ağaç türü listelere izin verilmez.

**-s** *OKİMLİKLERİ*p **--sid** *OKİMLİKLERİ*
: Oturum kimliğine göre seçer. Oturum kimliği *OKİMLİKLERİ* listesinde bulunan süreçleri seçer.

**t** *UÇBİRİMLER*p **-t** *UÇBİRİMLER*p **--tty** *UÇBİRİMLER*
: Uçbirime göre seçer. Bu, *UÇBİRİMLER* listesinde verilen uçbirimlerle ilişkili süreçleri seçer. Uçbirimler (tty'ler veya metin çıktı ekranları) birkaç biçimde belirtilebilir: */dev/ttyS1, ttyS1, S1*. Hiçbir uçbirime bağlı olmayan süreçleri seçmek için düz bir "-" kullanılabilir.
  **ps** ile ilişkili uçbirimi belirtmek için boş bir *UÇBİRİMLER* listesi ile birlikte de kullanılabilir. **T** seçeneğini kullanmak, boş bir *UÇBİRİMLER* listesi ile **t** kullanmaktan daha temiz kabul edilir.

**U** *KULLANICILAR*p **-u** *KULLANICILAR*p **--user** *KULLANICILAR*
: Etkin kullanıcı kimliği veya adına göre seçer. *KULLANICILAR* listesinde etkin kullanıcı adı veya kimliği olan süreçleri seçer.
  Etkin kullanıcı kimliği, dosya erişim izinleri süreç tarafından kullanılan kullanıcıyı tanımlar (bkz. **geteuid**(2)).

**-U** *KULLANICILAR*p **--User** *KULLANICILAR*
: Gerçek kullanıcı kimliği veya adına göre seçer. *KULLANICILAR* listesinde gerçek kullanıcı adı veya kimliği olan süreçleri seçer. Gerçek kullanıcı kimliği, süreci oluşturan kullanıcıyı tanımlar (bkz. **getuid**(2)).

## ÇIKTI BİÇEMİNİN DENETİMİ


Bu seçenekler, **ps** tarafından görüntülenen bilgileri seçmek için kullanılır. Çıktı kişiliğe göre farklılık gösterebilir.
**-c**
: **-l** seçeneği için farklı zamanlayıcı bilgileri gösterir.

**--context**
: Güvenlik bağlamı biçiminde görüntüler (SELinux için).

**-f**
: Tam biçemli listeleme yapılır. Bu seçenek, ek sütunlar eklemek için diğer birçok UNIX tarzı seçenekle birleştirilebilir. Ayrıca komut girdilerinin de yazdırılmasına neden olur. **-L** ile kullanıldığında, **NLWP** (evre sayısı) ve **LWP** (evre kimliği) sütunları eklenir. Ayrıca bkz: **c** seçeneği, **args** ve **comm** biçem belirteçleri.

**-F**
: Fazlasıyla tam biçem. Bu seçeneği örtük olarak uygulayan **-f** seçeneğine de bakınız.

**j**
: BSD iş denetim biçemi.

**-j**
: İş biçemi.

**l**
: BSD uzun biçemini gösterir.

**-l**
: Uzun biçem. Çoğunlukla **-y** seçeneği ile birlikte kullanışlı olur.

**-M**, **Z**
: Güvenlik verisi sütunu ekler. **Z** ile özdeş (SELinux için).

**O** *BİÇEM*
: Önyüklemeli o (aşırı yüklü). BSD **O** seçeneği, **-O** gibi davranabilir (bazı öntanımlı sütunları olan kullanıcı tanımlı çıktı biçemi) veya sıralama düzenini belirtmek için kullanılabilir. Buluşsal yöntemler, bu seçeneğin davranışını belirlemek için kullanılır. İstenen davranışın elde edildiğinden emin olmak için (sıralama veya biçemlendirme), başka seçeneklerle birlikte belirtilebilir (örn. **-O** veya **--sort** ile). Biçemlendirme seçeneği olarak kullanıldığında, BSD kişiliğiyle **-O** seçeneğine özdeştir.

**-O** *BİÇEM*
: Bazı öntanımlı sütunlarının olmaması dışında **-o** gibidir. **-o pid,***BİÇEM***,state,tname,time,command** veya **-o pid,***BİÇEM***,tname,time,cmd** ile özdeştir; aşağıya, **-o** seçeneğine bakınız.

**o** *BİÇEM*p **-o** *BİÇEM*p **--format** *BİÇEM*
: Kullanıcı tanımlı biçem. *BİÇEM*, tek tek çıktı sütunlarını belirtmenin bir yolunu sunan, boşluk veya virgül ayraçlı bir anahtar sözcük listesidir. Tanınan anahtar sözcükler, aşağıdaki **STANDART BİÇEM BELİRTEÇLERİ** bölümünde açıklanmıştır. Başlıklar istenildiği gibi yeniden adlandırılabilir (**ps -o pid,ruser=***GerçekKullanıcı* **-o comm=***Komut*). Tüm sütun başlıkları boşsa (**ps -o pid= -o comm=**), başlık satırı çıktılanmaz. Geniş başlıklar için sütun genişliği gerektiği gibi artar; bu, WCHAN gibi sütunları genişletmek için (**ps -o pid,wchan=***GENİŞ-WCHAN-SÜTUNU* **-o comm**) kullanılabilir. Doğrudan genişlik denetimi (**ps opid,wchan:42,cmd**) de sunulmaktadır. **ps -o pid=***X***,comm=***Y* davranışı kişiliğe göre değişir; çıktıda "*X***,comm=***Y*" adlı bir sütun veya "*X*" ve "*Y*" adlı iki sütun olabilir. Şüpheye düşülmesi durumunda birden fazla **-o** seçeneği kullanılabilir. Öntanımlıyı belirlemek için **PS_FORMAT** ortam değişkeni kullanılabilir; öntanımlı olarak UNIX veya BSD sütunlarını seçmek için **DefSysV** ve **DefBSD** makroları kullanılabilir.

**-P**
: **psr** gösteren bir sütun ekler.

**s**
: Sinyal biçemini gösterir.

**u**
: Kullanıcı tanımlı biçemi gösterir.

**v**
: Sanal bellek biçemini gösterir.

**X**
: Biçemi kaydeder.

**-y**
: Bayraklar gösterilmez; **addr** yerine **rss** gösterilir. Yalnızca **-l** ile birlikte kullanılır.

## ÇIKTI BELİRLEYİCİLER

**c**
: Gerçek komut adını gösterir. Bu yürütülebilir dosyanın adından türetilmiştir. Bu nedenle, komut girdileri ve bunlarda yapılan herhangi bir değişiklik gösterilmez. Bu seçenek, **args** biçem belirtecini açıkça **comm** biçem belirtecine dönüştürür; Tümü normalde komut girdilerini görüntüleyen çeşitli BSD tarzı biçem seçenekleri ve **-f** biçem seçeneği ile birlikte kullanıldığında yararlıdır. Ayrıca bkz: **-f** seçeneği, **args** ve **comm** biçem belirteçleri.

**--cols** *SAYI*p **--columns** *SAYI*p **--width** *SAYI*
: Ekran genişliğini belirler.

**O** *SAYI*p **--lines** *SAYI*p **--rows** *SAYI*
: Ekran yüksekliğini belirler.

**e**
: Komuttan sonra ortam değişkenleri gösterilir.

**f**, **--forest**
: Süreç ağaçları ASCII çizimle gösterilir.

**-H**
: **f** seçeneğine benzemekle birlikte özeti gibidir.

**h**
: Başlıklar gösterilmez. (BSD kişiliğinde ise başlık her ekranda gösterilir). **h** seçeneği biraz sorunludur. Standart BSD **ps** sürümünde, çıktının her sayfasında başlığı göstermek için bu seçenek kullanır, ancak daha eski Linux **ps** sürümlerinde bu seçenek, başlığı tamamen devre dışı bırakmak için kullanır. **ps**'nin bu sürümü, BSD kişiliği seçilirse çıktının her sayfasına bir başlık yazdıran, seçilmezse başlığı yazdırmayan Linux kullanımını takip eder. Mevcut kişilikten bağımsız olarak, her sayfaya başlık yazdırmayı etkinleştirmek için **--headers**, başlıkları tamamen devre dışı bırakmak için **--no-headers** seçenekleri kullanılabilir.

**--headers**
: Her sayfada başlık gösterilir.

**--no-headers**, **--no-heading**
: Başlık satırı hiç basılmaz.

```
```
**k** *DÜZEN*p **--sort** *DÜZEN*
: Sıralama *DÜZEN*ini belirler. Sıralama sözdizimi şu şekildedir: **[+|-]***BELİRTEÇ***[,[+|-]***BELİRTEÇ***[,...]]**. *BELİRTEÇ*, **STANDART BİÇEM BELİRTEÇLERİ** bölümündeki anahtar sözcüklerden biridir. "+" isteğe bağlıdır, çünkü sayısal olarak artan yön veya sözlük düzeni öntanımlı yöndür. Örnekler:
  ps jaxkuid,-ppid,+pid
  ps axk comm o comm,args
  ps kstart_time -ef
  ps jax --sort=uid,-ppid,+pid

**n**
: WCHAN ve USER için sayısal çıktı (tüm UID ve GID türleri dahil).

**O** *SIRALAMA*
: Önyüklemeli **o** (aşırı yüklü). BSD **O** seçeneği, **-O** gibi davranabilir (bazı öntanımlı sütunları olan kullanıcı tanımlı çıktı biçemi) veya sıralama düzenini belirtmek için kullanılabilir. Buluşsal yöntemler, bu seçeneğin davranışını belirlemek için kullanılır. İstenen davranışın elde edildiğinden emin olmak için (sıralama veya biçemlendirme), başka seçeneklerle birlikte belirtilebilir (örn. **-O** veya **--sort** ile). Biçemlendirme seçeneği olarak kullanıldığında, BSD kişiliğiyle **-O** seçeneğine özdeştir.
  Sıralama için eski BSD **O** seçeneğinin sözdizimi **O[+|-]***b1***[,[+|-]***b2***[,...]]** şeklindedir. Aşağıdaki **ESKİ SIRALAMA BELİRTEÇLERİ** bölümünde açıklanan *b1,b2,...* tek harfli sıralama belirteçleri ile belirtilen çok düzeyli sıralamaya göre süreçleri sıralar. "+" Şu anda isteğe bağlıdır, yalnızca bir tuş üzerindeki öntanımlı yönü yineler, ancak **O** sıralamasını **O** biçeminden ayırmaya yardımcı olabilir. "-", yalnızca önündeki tuş için yönü tersine çevirir.

**O** *SAYI*
: Ekran yüksekliğini belirler. **--rows** ve **--lines** ile özdeş

**S**, **--cumulative**
: Ölü alt süreçlerdeki işlemci kullanımı gibi bazı bilgilerin üst süreçlerde toplamını gösterir. Bu, bir ebeveyn sürecin tekrar tekrar kısa ömürlü çocukları iş yapmaları için çatalladığı bir sistemi incelemek için kullanılabilir.

**-w**, **w**
: Geniş çıktılama. Sınırsız genişlik için bu seçenek iki kere kullanılabilir.

## EVRE GÖSTERİMİ

**H**
: Evreler süreç olarak gösterilir.

**-L**
: Evreler çoğunlukla **NLWP** (evre sayısı) ve **LWP** (evre kimliği) sütunları ile gösterilir.

**-m**, **m**
: Evreleri süreçlerden sonra gösterir.

**-T**
: Evreler çoğunlukla SPID sütunu ile birlikte gösterir.

## DİĞER BİLGİLER

**--help** *BÖLÜM*
: Yardım bilgilerini gösterir. *BÖLÜM* **simple** (basit), **list** (liste), **output** (çıktı), **threads** (evreler), **misc** (çeşitli), **all** (tümü) veya bunların kısaltması olarak şu harflerden biri olabilir: **s|l|o|t|m|a**.

**--info**
: Hata bildirirken kullanılacak bilgileri basar.

**L**
: Tüm biçem belirteçlerini listeler.

**-V**, **V**, **--version**
: procps-ng sürüm bilgilerini gösterir.

## EK BİLGİ


Bu **ps**, */proc* içindeki sanal dosyaları okuyarak çalışır. Bu **ps**'nin çalışması için setuid kmem veya herhangi bir ayrıcalık gerekmez. Bu **ps**'ye herhangi bir özel izin vermek gerekmez.

İşlemci kullanımı şu anda, bir sürecin çalıştığı sürenin tüm yaşam süresine yüzdelik oranı olarak ifade edilmektedir. Bu ideal değildir ve **ps**'nin uyumlu olduğu standartlara uygun değildir. İşlemci kullanımı üst üste eklenerek %100'e ulaşamaz.

SIZE ve RSS alanları, bir sürecin sayfa tabloları, çekirdek yığıtı, struct thread_info ve struct task_struct gibi bazı bölümlerini hesaba katmaz. Bu genellikle kalıcı olan en az 20 KiB bellektir. SIZE, sürecin sanal boyutudur (kod+veri+yığıt).

**<defunct>** olarak işaretlenen süreçler, ebeveynleri tarafından düzgün bir şekilde yok edilmediği için kalan ölü süreçlerdir ("zombi süreçler" de denir). Ebeveyn süreç çıkarsa, bu süreçler **init**(8) tarafından yok edilir.

Kullanıcı adının uzunluğu, görüntülenen sütununun uzunluğundan fazlaysa, kullanıcı adı kısaltılır. **-o** ve **-O** biçimlendirme seçenekleri ile uzunluk özelleştirilebilir.

**ps -aux** gibi komut seçenekleri iki farklı standardın karıştırılmasından dolayı önerilmez. POSIX ve UNIX standartlarına göre, yukarıdaki komut "*uçbirimi olan tüm süreçleri*" (genelde kullanıcıların çalıştırdığı komutlar) artı "*x adlı bir kullanıcının aidiyetindeki tüm süreçleri*" göstermek ister. Bu kullanıcı yoksa, o zaman **ps** aslında **ps aux** demek istediğinizi varsayacaktır.
## SÜREÇ BAYRAKLARI


Bu değerlerin toplamı, **flags** çıktı belirteci tarafından sağlanan "F" sütununda görüntülenir:
```
1  çatallandı ama çalıştırılmadı
4  süper kullanıcı ayrıcalıkları kullanıldı
```
## SÜREÇ DURUM KODLARI


Bir sürecin durumunu açıklamak için **s**, **stat** ve **state** çıktı belirteçlerinin ("STAT" veya "S" başlığı) göstereceği farklı değerler ve açıklamaları şunlardır:
```
D  kesintisiz uyku (genelde G/Ç)
I  boşta kalmış çekirdek evresi
R  koşuyor veya koşacak (koşma kuyruğunda)
S  kesintili uyku (sonlanması için bir olay bekleniyor)
T  iş denetim sinyali ile durduruldu
t  izleme sırasında hata ayıklayıcı durdurdu
W  sayfalama (Linux 2.6.xx itibariyle geçersiz)
X  ölü (asla görülmemeli)
Z  zombi süreç, işi bitti ama ebeveyni yok etmedi
```

**stat** sözcüğü kullanıldığında ve BSD biçemleri için ek karakterler gösterilebilir::
```
<  yüksek öncelik (diğer kullanıcılar için iyi değil)
N  düşük öncelik (diğer kullanıcılar için iyi)
L  bellekte kilitli sayfaları var (gerçek zamanlı veya özel G/Ç için)
s  oturum lideri
l  çok evreli (CLONE_THREAD kullanarak, NPTL pthread'lerinin yaptığı gibi)
+  önalan süreçleri grubunda
```
## ESKİ SIRALAMA BELİRTEÇLERİ


Bu kısa belirteçler BSD **O** seçeneği tarafından kullanılır (sıralama için kullanıldığında). GNU **--sort** seçeneği bu belirteçleri kullanmaz, ancak aşağıda **STANDART BİÇEM BELİRTEÇLERİ** bölümünde açıklanan belirteçleri kullanır. Sıralamada kullanılan değerlerin, bazı çıktı biçemleme alanlarında kullanılan "harmanlanmış" değerler değil, **ps**'nin kullandığı dahili değerler olduğuna dikkat edin (örneğin, tty'de sıralama, gösterilen uçbirim adına göre değil, aygıt numarasına göre yapılır). Harmanlanmış değerleri sıralamak istenirse **ps** çıktısı **sort**(1) komutuna aktarılabilir.

tab(:);
c1B 1l1 1lw([ColSize]n).
**KISA** :**NORMAL** :**AÇIKLAMA**
T{
c
T}:T{
cmd
T}:T{
çalıştırılabilirin basit ismi
T}
T{
C
T}:T{
pcpu
T}:T{
işlemci kullanımı
T}
T{
f
T}:T{
flags
T}:T{
uzun biçem F alanındaki gibi bayraklar
T}
T{
g
T}:T{
pgrp
T}:T{
süreç grup kimliği
T}
T{
G
T}:T{
tpgid
T}:T{
denetim uçbirimi süreç grup kimliği
T}
T{
j
T}:T{
cutime
T}:T{
toplam olarak kullanıcı zamanı
T}
T{
J
T}:T{
cstime
T}:T{
toplam olarak sistem zamanı
T}
T{
k
T}:T{
utime
T}:T{
kullanıcı zamanı
T}
T{
m
T}:T{
min_flt
T}:T{
küçük sayfa hatalarının sayısı
T}
T{
M
T}:T{
maj_flt
T}:T{
büyük sayfa hatalarının sayısı
T}
T{
n
T}:T{
cmin_flt
T}:T{
toplam olarak küçük sayfa hatalarının sayısı
T}
T{
N
T}:T{
cmaj_flt
T}:T{
toplam olarak büyük sayfa hatalarının sayısı
T}
T{
o
T}:T{
session
T}:T{
oturum kimliği
T}
T{
p
T}:T{
pid
T}:T{
süreç kimliği
T}
T{
P
T}:T{
ppid
T}:T{
üst (ebeveyn) süreç kimliği
T}
T{
r
T}:T{
rss
T}:T{
atanan yerleşik boyut
T}
T{
R
T}:T{
resident
T}:T{
yerleşik sayfa sayısı
T}
T{
s
T}:T{
size
T}:T{
kilobayt olarak bellek boyutu
T}
T{
S
T}:T{
share
T}:T{
paylaşımlı sayfa miktarı
T}
T{
t
T}:T{
tty
T}:T{
denetim uçbirimi aygıt numarası
T}
T{
T
T}:T{
start_time
T}:T{
sürecin çalıştırıldığı tarih veya saat
T}
T{
U
T}:T{
uid
T}:T{
kullanıcı kimlik numarası
T}
T{
u
T}:T{
user
T}:T{
kullanıcı adı
T}
T{
v
T}:T{
vsize
T}:T{
KiB olarak toplam sanal bellek boyutu
T}
T{
y
T}:T{
priority
T}:T{
çekirdek zamanlama önceliği
T}
## AIX BİÇEM BELİRTEÇLERİ


Bu **ps**, **printf**(1) ve **printf**(3) biçemleme belirteçleri gibi çalışan AIX biçem belirteçlerini destekler. Örneğin, normal öntanımlı çıktı şöyle üretilebilir: **ps -eo "%p %y %x %c"**. **NORMAL** kodlar bir sonraki bölümde açıklanmıştır.
```
**KISA  NORMAL  BAŞLIK**
 %C   pcpu   %CPU
 %G   group  GROUP
 %P   ppid   PPID
 %U   user   USER
 %a   args   COMMAND
 %c   comm   COMMAND
 %g   rgroup  RGROUP
 %n   nice   NI
 %p   pid   PID
 %r   pgid   PGID
 %t   etime  ELAPSED
 %u   ruser  RUSER
 %x   time   TIME
 %y   tty   TTY
 %z   vsz   VSZ
```
## STANDART BİÇEM BELİRTEÇLERİ


Bunlar çıktı biçemini belirlemek (örneğin, **-o** seçeneğiyle) veya GNU tarzı **--sort** seçeneğiyle seçilen süreçleri sıralamak için kullanılabilecek farklı anahtar sözcüklerdir.

Örnek: **ps -eo pid,user,args --sort user**

Bu **ps** sürümü, diğer **ps** gerçeklenimlerinde kullanılan anahtar sözcüklerin çoğunu tanımaya çalışır.

Boşluk içerebilen kullanıcı tanımlı biçim belirteçleri: **args, cmd, comm, command, fname, ucmd, ucomm, lstart, bsdstart, start**.

Bazı belirteçler sıralama için kullanılamayabilir.

tab(:);
l1B 1l1 1lw([ColSize]n).
**KOD** :**BAŞLIK** :**AÇIKLAMA**
T{
%cpu
T}:T{
%CPU
T}:T{
"##.#" biçeminde sürecin işlemci kullanımı. Şimdilik, yüzde olarak, kullanılan işlemci süresinin sürecinin çalıştığı süreye oranıdır (cputime/realtime). Normalde toplamı %100 olmamalıdır. (**pcpu** ile özdeş).
T}
T{
%mem
T}:T{
%MEM
T}:T{
Yüzde olarak, sürecin yerleşik atama boyutunun makinedeki fiziksel belleğe oranıdır. (**pmem** ile özdeş).
T}
T{
ag_id
T}:T{
AGID
T}:T{
Etkileşimli masaüstü başarımını iyileştirmek için CFS zamanlayıcı ile birlikte çalışan süreçle ilişkili otomatik grup kimliği.
T}
T{
ag_nice
T}:T{
AGNI
T}:T{
Bu gruptaki tüm süreçlerin zamanlamasını etkileyen otomatik grup öncelik değeri.
T}
T{
args
T}:T{
COMMAND
T}:T{
Tüm komut satırı ile bir dizge olarak komut. Komut girdilerindeki değişiklikler gösterilebilir. Bu sütundaki çıktı boşluk içerebilir. <defunct> olarak gösterilen süreçler kısmen ölüdür ve ebeveyni tarafından yok edilmeyi bekliyordur. Bazen süreç komut girdileri kullanılamayabilir; bu olduğunda, **ps** komut adını yaylı ayraç içinde alır. (**cmd** ve **command** ile özdeş). Ayrıca bkz: **comm** biçem beliteci, **-f** ve **c** seçeneği. En son belirtildiğinde, bu sütun ekranın kenarına kadar uzanır. Çıktının bir dosyaya veya başka bir komuta yönlendirildiği (borulandığı) durumda olduğu gibi, **ps** görüntü genişliğini belirleyemezse, çıktı genişliği tanımsızdır (80 olabilir, sınırsız olabilir, **TERM** ortam değişkeni tarafından belirlenir vb.). Bu durumda genişliği tam olarak belirlemek için **COLUMNS** ortam değişkeni veya **--cols** seçeneği kullanılabilir. Genişliği ayarlamak için **w** veya **-w** seçeneği de kullanılabilir.
T}
T{
blocked
T}:T{
BLOCKED
T}:T{
Engellenen sinyallerin maskesi, bkz. **signal**(7). Alanın genişliğine göre onaltılık tabanda 32 veya 64 bitlik bir maske gösterilir. (**sig_block** ve **sigmask** ile özdeş).
T}
T{
bsdstart
T}:T{
START
T}:T{
Komutun çalıştırıldığı zaman. Süreç başlatılalı 24 saat olmamışsa çıktı biçemi " SS:DD", aksi takdirde "Aaa:ss" olur (burada "Aaa" 3 harfli ay kısaltmasıdır. Ayrıca bkz: **lstart**, **start**, **start_time** ve **stime**.
T}
T{
bsdtime
T}:T{
TIME
T}:T{
Toplam olarak işlemci süresi, kullanıcı + sistem. Genellikle "DDD:ss" biçeminde gösterilir, ancak işlem 999 dakikadan fazla işlemci süresi kullanıyorsa bitsel sağa kaydırma uygulanabilir.
T}
T{
c
T}:T{
C
T}:T{
İşlemci kullanımı.Şimdilik, sürecin ömrü boyunca kullanım yüzdesinin tamsayı değeridir. (Bkz: **%cpu**).
T}
T{
caught
T}:T{
CAUGHT
T}:T{
Yakalanan sinyallerin maskesi, bkz: **signal**(7). Alanın genişliğine göre onaltılık tabanda 32 veya 64 bitlik bir maske gösterilir. (**sig_catch** ve **sigcatch** ile özdeş).
T}
T{
cgname
T}:T{
CGNAME
T}:T{
Sürecin ait olduğu denetim gruplarının adı.
T}
T{
cgroup
T}:T{
CGROUP
T}:T{
Sürecin ait olduğu denetim grupları.
T}
T{
cgroupns
T}:T{
CGROUPNS
T}:T{
Sürecin ait olduğu isim alanını tanımlayan eşsi dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
class
T}:T{
CLS
T}:T{
Sürecin zamanlama sınıfı. (**policy** ve **cls** ile özdeş). Alanın olası değerleri:
```
-  raporlanmadı
TS SCHED_OTHER
FF SCHED_FIFO
RR SCHED_RR
B  SCHED_BATCH
ISO SCHED_ISO
IDL SCHED_IDLE
DLN SCHED_DEADLINE
?  bilinmeyen değer
```
T}
T{
cls
T}:T{
CLS
T}:T{
Sürecin zamanlama sınıfı. (**policy** ve **cls** ile özdeş). Alanın olası değerleri:
```
-  raporlanmadı
TS SCHED_OTHER
FF SCHED_FIFO
RR SCHED_RR
B  SCHED_BATCH
ISO SCHED_ISO
IDL SCHED_IDLE
DLN SCHED_DEADLINE
?  bilinmeyen değer
```
T}
T{
cmd
T}:T{
CMD
T}:T{
Bkz: **args**. (**args** ve **command** ile özdeş).
T}
T{
comm
T}:T{
COMMAND
T}:T{
Komut adı (yalnızca çalıştırılabilirin adı). Komut girdilerindeki değişiklikler gösterilebilir. Bu sütundaki çıktı boşluk içerebilir. <defunct> olarak gösterilen süreçler kısmen ölüdür ve ebeveyni tarafından yok edilmeyi bekliyordur. (**ucmd** ve **ucomm** ile özdeş). Ayrıca bkz: **comm** biçem beliteci, **-f** ve **c** seçeneği. En son belirtildiğinde, bu sütun ekranın kenarına kadar uzanır. Çıktının bir dosyaya veya başka bir komuta yönlendirildiği (borulandığı) durumda olduğu gibi, **ps** görüntü genişliğini belirleyemezse, çıktı genişliği tanımsızdır (80 olabilir, sınırsız olabilir, **TERM** ortam değişkeni tarafından belirlenir vb.). Bu durumda genişliği tam olarak belirlemek için **COLUMNS** ortam değişkeni veya **--cols** seçeneği kullanılabilir. Genişliği ayarlamak için **w** veya **-w** seçeneği de kullanılabilir.
T}
T{
command
T}:T{
COMMAND
T}:T{
Bkz: **args**. (**args** ve **command** ile özdeş).
T}
T{
cp
T}:T{
CP
T}:T{
İşlemci kullanım yüzdesi. (Bkz: **%cpu**).
T}
T{
cputime
T}:T{
TIME
T}:T{
Toplam olarak işlemci zamanı, "[GG-]SS:DD:ss" biçeminde. (**time** ile özdeş).
T}
T{
cputimes
T}:T{
TIME
T}:T{
Toplam saniye olarak işlemci zamanı (**times** ile özdeş).
T}
T{
cuc
T}:T{
%CUC
T}:T{
Genişletilmiş "##.###" biçeminde, ölü çocuklar dahil, sürecin işlemci kullanımı. (Ayrıca bkz: **%cpu**, **c**, **cp**, **cuu**, **pcpu**).
T}
T{
cuu
T}:T{
%CUU
T}:T{
Genişletilmiş "##.###" biçeminde, sürecin işlemci kullanımı. (Ayrıca bkz: **%cpu**, **c**, **cp**, **cuc**, **pcpu**).
T}
T{
drs
T}:T{
DRS
T}:T{
Yerleşik veri atama boyutu, çalıştırılabilir kod hariç, ayrılan fiziksel bellek miktarı.
T}
T{
egid
T}:T{
EGID
T}:T{
Ondalık tamsayı olarak sürecin etkin grup kimlik numarası. (**gid** ile özdeş).
T}
T{
egroup
T}:T{
EGROUP
T}:T{
Sürecin etkin grup kimliği. Sağlanabiliyorsa ve alan genişliği izin veriyorsa grup adı yoksa grup numarası. (**group** ile özdeş).
T}
T{
eip
T}:T{
EIP
T}:T{
Opkod göstericisi. Linux 4.9.xx ve sonrasında, görevden çıkılmadığı veya çekirdek dökümü yapılmadığı takdirde sıfırlanır.
T}
T{
esp
T}:T{
ESP
T}:T{
Yığıt göstericisi. Linux 4.9.xx ve sonrasında, görevden çıkılmadığı veya çekirdek dökümü yapılmadığı takdirde sıfırlanır.
T}
T{
etime
T}:T{
ELAPSED
T}:T{
Sürecin başlatılmasından beri geçen süre, [[GG-]SS:]DD:ss.
T}
T{
etimes
T}:T{
ELAPSED
T}:T{
Sürecin başlatılmasından beri geçen saniye miktarı.
T}
T{
euid
T}:T{
EUID
T}:T{
Etkin kullanıcı kimliği (**uid** ile özdeş).
T}
T{
euser
T}:T{
EUSER
T}:T{
Etkin kullanıcı kimliği. Sağlanabiliyorsa ve alan genişliği izin veriyorsa kullanıcı adı yoksa kullanıcı numarası. Kullanıcı numarasını zorlamak için **n** seçeneği kullanılabilir. (**uname** ve **user** ile özdeş).
T}
T{
exe
T}:T{
EXE
T}:T{
Çalıştırılabilir dosyanın yolu. Dosya yolu **cmd**, **comm** veya **args** biçem belirteçleri tarafından gösterilmezse yararlıdır.
T}
T{
f
T}:T{
F
T}:T{
Süreç ile ilişkili bayraklar, bkz: **SÜREÇ BAYRAKLARI**. (**flag** ve **flags** ile özdeş).
T}
T{
fgid
T}:T{
FGID
T}:T{
Dosya sistemi erişim grup kimliği. (**fsgid** ile özdeş).
T}
T{
fgroup
T}:T{
FGROUP
T}:T{
Dosya sistemi erişim grup kimliği. Sağlanabiliyorsa ve alan genişliği izin veriyorsa grup adı yoksa grup numarası. (**fsgroup** ile özdeş).
T}
T{
flag
T}:T{
F
T}:T{
Bkz: **f**. (**f** ve **flags** ile özdeş).
T}
T{
flags
T}:T{
F
T}:T{
Bkz: **f**. (**f** ve **flags** ile özdeş).
T}
T{
fname
T}:T{
COMMAND
T}:T{
Sürecin çalıştırılabilir salt dosya adının ilk 8 baytı. Bu sütunun çıktısı boşluk içerebilir.
T}
T{
fuid
T}:T{
FUID
T}:T{
Dosya sistemi erişim kullanıcı kimliği. (**fsuid** ile özdeş).
T}
T{
fuser
T}:T{
FUSER
T}:T{
Dosya sistemi erişim kullanıcı kimliği. Sağlanabiliyorsa ve alan genişliği izin veriyorsa kullanıcı adı yoksa kullanıcı numarası.
T}
T{
gid
T}:T{
GID
T}:T{
Bkz: **egid**. (**egid** ile özdeş).
T}
T{
group
T}:T{
GROUP
T}:T{
Bkz: **egroup**. (**egroup** ile özdeş).
T}
T{
ignored
T}:T{
IGNORED
T}:T{
Yok sayılan sinyallerin maskesi, bkz: **signal**(7). Alan genişliğine bağlı olarak onaltılık tabanda 32 veya 64 bitlik maske gösterilir. (**sig_ignore**, **sigignore** ile özdeş).
T}
T{
ipcns
T}:T{
IPCNS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
label
T}:T{
LABEL
T}:T{
Güvenlik etiketi, çoğunlukla SELinux bağlam verisi için kullanılır. Yüksek güvenlikli sistemlerde bulunan Zorunlı Erişim Denetimi ("MAC") içindir.
T}
T{
lstart
T}:T{
STARTED
T}:T{
Komutun ilk çalıştırıldığı zaman. Ayrıca bkz: **bsdstart**, **start**, **start_time** ve **stime**.
T}
T{
lsession
T}:T{
SESSION
T}:T{
Systemd desteği varsa, sürecin açılış oturumun tanıtıcısıdır.
T}
T{
luid
T}:T{
LUID
T}:T{
Süreçle ilişkili açılış oturumu kimliği.
T}
T{
lwp
T}:T{
LWP
T}:T{
Sevk edilebilir öğenin evre kimliği (**spid** ve **tid** ile özdeş). Ek bilgi için bkz: **tid**
T}
T{
lxc
T}:T{
LXC
T}:T{
İçinde bir görevin çalıştığı lxc kapsayıcısının adı. Süreç kapsayıcı içinde çalışmıyorsa, tire ('-') gösterilir.
T}
T{
machine
T}:T{
MACHINE
T}:T{
Systemd desteği varsa, sanal makineye veya kapsayıcıya atanan süreçler için makine adı.
T}
T{
maj_flt
T}:T{
MAJFLT
T}:T{
Bu süreçte oluşan büyük sayfa hatalarının sayısı.
T}
T{
min_flt
T}:T{
MINFLT
T}:T{
Bu süreçte oluşan küçük sayfa hatalarının sayısı.
T}
T{
mntns
T}:T{
MNTNS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
netns
T}:T{
NETNS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
ni
T}:T{
NI
T}:T{
Öncelik değeri. 19 (herkes için en iyisi) ila -20 (diğerleri için en kötüsü) arasındadır, Bkz: **nice**(1). (**nice** ile özdeş).
T}
T{
nice
T}:T{
NI
T}:T{
Bkz: **ni**. (**ni** ile özdeş).
T}
T{
nlwp
T}:T{
NLWP
T}:T{
Süreçteki evre (lwp) sayısı. (**thcount** ile özdeş).
T}
T{
numa
T}:T{
NUMA
T}:T{
Son kullanılan işlemci ile ilişkili düğüm. -1 değeri NUMA bilgisinin yokluğunu belirtir.
T}
T{
nwchan
T}:T{
WCHAN
T}:T{
Sürecin uyuduğu çekirdek işlevinin adresi (çekirdek işlevinin ismi de isteniyorsa **wchan** kullanılabilir).
T}
T{
oom
T}:T{
OOM
T}:T{
Yetersiz Bellek Puanı. 0 ile +1000 arasında değişen değer, bellek tükendiğinde sonlandırılacak görevleri seçmek için kullanılır.
T}
T{
oomadj
T}:T{
OOMADJ
T}:T{
Yetersiz Bellek Ayar Çarpanı. Değer, bellek tükendiğinde hangi görevin sonlandırılacağını belirlemek için kullanılan geçerli yetersiz bellek puanına eklenir.
T}
T{
ouid
T}:T{
OWNER
T}:T{
Systemd desteği varsa, sürecin oturum sahibinin Unix kullanıcı kimliği.
T}
T{
pcpu
T}:T{
%CPU
T}:T{
Bkz: **%cpu**. (**%cpu** ile özdeş).
T}
T{
pending
T}:T{
PENDING
T}:T{
Askıdaki sinyallerin maskesi, bkz: **signal**(7). Süreçte bekleyen sinyaller, tek tek evrelerde bekleyen sinyallerden farklıdır. Her ikisini de görmek için **m** veya **-m** seçeneği kullanılır. Alanın genişliğine göre onaltılık tabanda 32 veya 64 bitlik bir maske gösterilir. (**sig_catch** ve **sigcatch** ile özdeş).
T}
T{
pgid
T}:T{
PGID
T}:T{
Süreç grup kimliği veya eşdeğer olarak, süreç grup liderinin süreç kimliği. (**pgrp** ile özdeş).
T}
T{
pgrp
T}:T{
PGRP
T}:T{
Bkz: **pgid**. (**pgid** ile özdeş).
T}
T{
pid
T}:T{
PID
T}:T{
Süreç numarası (**tgid** özdeş).
T}
T{
pidns
T}:T{
PIDNS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
pmem
T}:T{
%MEM
T}:T{
Bkz: **%mem**. (**%mem** ile özdeş).
T}
T{
policy
T}:T{
POL
T}:T{
Sürecin zamanlama sınıfı.  (**class** ve **cls** ile özdeş). Alanın olası değerleri:
```
-  raporlanmadı
TS SCHED_OTHER
FF SCHED_FIFO
RR SCHED_RR
B  SCHED_BATCH
ISO SCHED_ISO
IDL SCHED_IDLE
DLN SCHED_DEADLINE
?  bilinmeyen değer
```
T}
T{
ppid
T}:T{
PPID
T}:T{
Üst (ebeveyn) süreç kimliği.
T}
T{
pri
T}:T{
PRI
T}:T{
Süreç önceliği. Yüksek değer, düşük öncelik gösterir.
T}
T{
psr
T}:T{
PSR
T}:T{
Sürecin o an atandığı işlemci
T}
T{
pss
T}:T{
PSS
T}:T{
Orantılı paylaşım boyutu, takaslanmamış fiziksel bellek ve eşlendiği tüm görevlerle orantılı olarak hesaplanan paylaşımlı bellek.
T}
T{
rbytes
T}:T{
RBYTES
T}:T{
Bu sürecin gerçekten depolama katmanından alınmasına neden olan bayt sayısı.
T}
T{
rchars
T}:T{
RCHARS
T}:T{
Bu görevin depodan okunmasına neden olan bayt sayısı.
T}
T{
rgid
T}:T{
RGID
T}:T{
Gerçek grup kimliği.
T}
T{
rgroup
T}:T{
RGROUP
T}:T{
Gerçek grup adı. Sağlanabiliyorsa ve alan genişliği izin veriyorsa grup adı yoksa grup numarası.
T}
T{
rops
T}:T{
ROPS
T}:T{
Okuma G/Ç işlemlerinin sayısı; yani, **read**(2) ve **pread**(2) gibi sistem çağrılarının sayısı.
T}
T{
rss
T}:T{
RSS
T}:T{
Yerleşik atama boyutu, bir görevin kullandığı takaslanmamış fiziksel bellek (kilobayt cinsinden). (**rssize** ve **rsz** ile özdeş).
T}
T{
rssize
T}:T{
RSS
T}:T{
Bkz: **rss**. (**rss** ve **rsz** ile özdeş).
T}
T{
rsz
T}:T{
RSZ
T}:T{
Bkz: **rss**. (**rss** ve **rssize** ile özdeş).
T}
T{
rtprio
T}:T{
RTPRIO
T}:T{
Gerçek zamanlı öncelik
T}
T{
ruid
T}:T{
RUID
T}:T{
Gerçek kullanıcı kimliği.
T}
T{
ruser
T}:T{
RUSER
T}:T{
Gerçek kullanıcı kimliği. Sağlanabiliyorsa ve alan genişliği izin veriyorsa kullanıcı adı yoksa kullanıcı numarası.
T}
T{
s
T}:T{
S
T}:T{
Olası en küçük durum göstergesi (tek karakter). Farklı değerler için **SÜREÇ DURUM KODLARI** bölümüne bakılabilir. Ayrıca, ek bilgi gösterilmek istenirse bkz: **stat**. (**state** ile özdeş).
T}
T{
sched
T}:T{
SCH
T}:T{
Sürecin zamanlama kuralı. **SCHED_OTHER (SCHED_NORMAL), SCHED_FIFO, SCHED_RR, SCHED_BATCH, SCHED_ISO, SCHED_IDLE** ve **SCHED_DEADLINE** kuralları sırasıyla 0, 1, 2, 3, 4, 5 ve 6 olarak gösterilir.
T}
T{
seat
T}:T{
SEAT
T}:T{
Systemd desteği varsa, belirli bir çalışma alanına atanan tüm donanım aygıtlarıyla ilişkili kimlik.
T}
T{
sess
T}:T{
SESS
T}:T{
Oturum kimliği veya eşdeğeri olarak, oturum liderinin süreç kimliği. (**session** ve **sid** ile özdeş).
T}
T{
sgi_p
T}:T{
P
T}:T{
Sürecin o an üzerinde çalıştığı işlemci. Süreç o an çalışmıyor veya çalıştırılabilir durumda değilse "*" görüntülenir.
T}
T{
sgid
T}:T{
SGID
T}:T{
saved group ID. (**svgid** ile özdeş).
T}
T{
sgroup
T}:T{
SGROUP
T}:T{
Kayıtlı grup adı. Sağlanabiliyorsa ve alan genişliği izin veriyorsa grup adı yoksa grup numarası.
T}
T{
sid
T}:T{
SID
T}:T{
Bkz: **sess**. (**sess** ve **session** ile özdeş).
T}
T{
sig
T}:T{
PENDING
T}:T{
Bkz: **pending**. (**pending** ve **sig_pend** ile özdeş).
T}
T{
sigcatch
T}:T{
CAUGHT
T}:T{
Bkz: **caught**. (**caught** ve **sig_catch** ile özdeş).
T}
T{
sigignore
T}:T{
IGNORED
T}:T{
Bkz: **ignored**. (**ignored** ve **sig_ignore** ile özdeş).
T}
T{
sigmask
T}:T{
BLOCKED
T}:T{
Bkz: **blocked**. (**blocked** ve **sig_block** ile özdeş).
T}
T{
size
T}:T{
SIZE
T}:T{
Sürecin tüm yazılabilir sayfaları kirletmesi ve ardından takaslanması durumunda gerekli olacak yaklaşık takas alanı miktarı. Bu sayı çok kabadır!
T}
T{
slice
T}:T{
SLICE
T}:T{
systemd desteği varsa, sürecin ait olduğu dilim birimi.
T}
T{
spid
T}:T{
SPID
T}:T{
Bkz: **lwp**. (**lwp** ve **tid** ile özdeş).
T}
T{
stackp
T}:T{
STACKP
T}:T{
Süreç için yığıtın alt (başlangıç) adresi.
T}
T{
start
T}:T{
STARTED
T}:T{
Komutun çalıştırıldığı zaman. Süreç başlatılalı 24 saat olmamışsa çıktı biçemi "SS:DD:ss", aksi takdirde "Aaa gg" olur (burada "Aaa" 3 harfli ay kısaltmasıdır. Ayrıca bkz: **lstart**, **bsdstart**, **start_time** ve **stime**.
T}
T{
start_time
T}:T{
START
T}:T{
Sürecin çalıştırıldığı tarih veya saat. Süreç, **ps**'nin çağrıldığı yıl başlatılmamışsa yalnızca yıl, aynı gün başlatılmamışsa "AaaGG" aksi takdirde "SS:DD" olarak görüntülenir. Ayrıca bkz: **bsdstart**, **start**, **lstart** ve **stime**.
T}
T{
stat
T}:T{
STAT
T}:T{
Çok karakterli durum kodu. Farklı değerler gösterilmek istenirse bkz: **SÜREÇ DURUM KODLARI**. Yalnızca ilk karakter gösterilmek istenirse bkz: **state** ve **s**.
T}
T{
state
T}:T{
S
T}:T{
Bkz: **s**. (**s** ile özdeş).
T}
T{
stime
T}:T{
STIME
T}:T{
Bkz: **start_time**. (**start_time** ile özdeş).
T}
T{
suid
T}:T{
SUID
T}:T{
Kayıtlı kullanıcı kimliği. (**svuid** ile özdeş).
T}
T{
supgid
T}:T{
SUPGID
T}:T{
Varsa, ek grupların grup kimlikleri. Bkz: **getgroups**(2).
T}
T{
supgrp
T}:T{
SUPGRP
T}:T{
Varsa, ek grupların grup adları. Bkz: **getgroups**(2)
T}
T{
suser
T}:T{
SUSER
T}:T{
Kayıtlı kullanıcı adı. Sağlanabiliyorsa ve alan genişliği izin veriyorsa kullanıcı adı yoksa kullanıcı numarası. (**svuser** ile özdeş).
T}
T{
svgid
T}:T{
SVGID
T}:T{
Bkz: **sgid**. (**sgid** ile özdeş).
T}
T{
svuid
T}:T{
SVUID
T}:T{
Bkz: **suid**. (**suid** ile özdeş).
T}
T{
svuser
T}:T{
SVUSER
T}:T{
Bkz: **suser** (**suser** ile özdeş).
T}
T{
sz
T}:T{
SZ
T}:T{
Sürecin çekirdek imgesinin fiziksel sayfa olarak boyutu. Buna metin, veri ve yığıt dahildir. Aygıt eşlemleri şu an hariç tutulmuştur; bu ileride değişebilir. Bkz: **vsz** ve **rss**.
T}
T{
tgid
T}:T{
TGID
T}:T{
Görevin ait olduğu evre grubunun kimliği (**pid** ile özdeş). Evre grup liderinin süreç kimliğidir.
T}
T{
thcount
T}:T{
THCNT
T}:T{
Bkz: **nlwp**. (**nlwp** ile özdeş). Sürecin sahip olduğu çekirdek evrelerinin sayısı.
T}
T{
tid
T}:T{
TID
T}:T{
Sevk edilebilir öğenin eşsiz numarası (**lwp** ve **spid** ile özdeş). Bu değer şu şekilde de görünebilir: süreç kimliği (**pid**), süreç grubu kimliği (**pgrp**), oturum lideri için oturum kimliği (****), ileti dizisi grubu lideri için ileti dizisi grubu kimliği (****) ve süreç grubu lideri için uçbirim süreç grubu kimliği (****).
T}
T{
time
T}:T{
TIME
T}:T{
Toplam olarak işlemci zamanı, "[GG-]SS:DD:ss" biçeminde. (**cputime** ile özdeş).
T}
T{
timens
T}:T{
TIMENS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
times
T}:T{
TIME
T}:T{
Toplam saniye olarak işlemci zamanı (**cputimes** ile özdeş).
T}
T{
tname
T}:T{
TTY
T}:T{
Denetim uçbirimi. (**tt** ve **tty** ile özdeş).
T}
T{
tpgid
T}:T{
TPGID
T}:T{
Sürecin bağlı olduğu uçbirimdeki önalan süreç grubunun kimliği veya süreç bir uçbirime bağlı değilse -1.
T}
T{
trs
T}:T{
TRS
T}:T{
Metne atanan yerleşik boyut, çalıştırılabilir koda ayrılan fiziksel bellek miktarı.
T}
T{
tt
T}:T{
TT
T}:T{
Denetim uçbirimi. (**tname** ve **tty** ile özdeş).
T}
T{
tty
T}:T{
TT
T}:T{
Denetim uçbirimi. (**tname** ve **tt** ile özdeş).
T}
T{
ucmd
T}:T{
CMD
T}:T{
Bkz: **comm**. (**comm** ve **ucomm** ile özdeş).
T}
T{
ucomm
T}:T{
COMMAND
T}:T{
Bkz: **comm**. (**comm** ve **ucmd** ile özdeş).
T}
T{
uid
T}:T{
UID
T}:T{
Bkz: **euid**. (**euid** ile özdeş).
T}
T{
uname
T}:T{
USER
T}:T{
Bkz: **euser**. (**euser** ve **user** ile özdeş).
T}
T{
unit
T}:T{
UNIT
T}:T{
Systemd desteği varsa, sürecin ait olduğu birim.
T}
T{
user
T}:T{
USER
T}:T{
Bkz: **euser**. (**euser** ve **uname** ile özdeş).
T}
T{
userns
T}:T{
USERNS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası.  Bkz: **namespaces**(7).
T}
T{
uss
T}:T{
USS
T}:T{
Eşsiz atama boyutu, başka bir görevle paylaşılmayan, takaslanmamış fiziksel bellek.
T}
T{
utsns
T}:T{
UTSNS
T}:T{
Sürecin ait olduğu isim alanını belirleyen eşsiz dosya düğümü numarası. Bkz: **namespaces**(7).
T}
T{
uunit
T}:T{
UUNIT
T}:T{
Systemd desteği varsa, sürecin ait olduğu kullanıcı birimi.
T}
T{
vsize
T}:T{
VSZ
T}:T{
Bkz: **vsz**. (**vsz** ile özdeş).
T}
T{
vsz
T}:T{
VSZ
T}:T{
KiB cinsinden sürecin sanal bellek boyutu. Aygıt eşlemleri şu an hariç tutulmuştur; bu ileride değişebilir. (**vsize** ile özdeş).
T}
T{
wbytes
T}:T{
WBYTES
T}:T{
Bu sürecin depolama katmanına gönderilmesine neden olan bayt sayısı.
T}
T{
wcbytes
T}:T{
WCBYTES
T}:T{
İptal edildiğinden yazılmayan bayt sayısı.
T}
T{
wchan
T}:T{
WCHAN
T}:T{
Sürecin uyuduğu çekirdek işlevinin ismi.
T}
T{
wchars
T}:T{
WCHARS
T}:T{
Bu görevden kaynaklanan veya diske yazılmasına neden olacağı bayt sayısı.
T}
T{
wops
T}:T{
WOPS
T}:T{
Yaz G/Ç işlemlerinin sayısı; yani, **write**(2) ve **pwrite**(2) gibi sistem çağrılarının sayısı.
T}
## ORTAM DEĞİŞKENLERİ


**ps** aşağıdaki ortam değişkenlerinden etkilenebilir.
**COLUMNS**
: Öntanımlı ekran genişliğini geçersiz kılar.

**LINES**
: Öntanımlı ekran yüksekliğini geçersiz kılar.

**PS_PERSONALITY**
: Şunlardan biridir: posix, old, linux, bsd, sun, digital... (Devamı için bkz: **KİŞİLİK**)

**CMD_ENV**
: Şunlardan biridir: posix, old, linux, bsd, sun, digital... (Devamı için bkz: **KİŞİLİK**)

**I_WANT_A_BROKEN_PS**
: Eski komut satırı yorumlamasını zorlar.

**LC_TIME**
: Tarih biçemi

**LIBPROC_HIDE_KERNEL**
: Normalde **-e** seçeneğiyle görüntülenen çekirdek evrelerini gizlemek için herhangi bir değere ayarlanabilir. **--ppid 2 -p 2 --deselect** seçenek kullanımına eşdeğerdir. BSD kipinde de çalışır.

**PS_COLORS**
: Henüz desteklenmiyor.

**PS_FORMAT**
: Öntanımlı çıktı biçemini geçersiz kılar. **-o** seçeneği için kullanılan türden bir biçem dizgesi belirtilebilir. **DefSysV** ve **DefBSD** değerleri özellikle kullanışlıdır.

**POSIXLY_CORRECT**
: Kötü "özellikleri" görmezden gelmek için bahaneler bulunmaz.

**POSIX2**
: "On" atanırsa **POSIXLY_CORRECT** gibi davranır.

**UNIX95**
: Kötü "özellikleri" görmezden gelmek için bahaneler bulunmaz.

**_XPG**
: **CMD_ENV**=*irix* standartdışı davranışını iptal eder.
  Genel olarak, bu değişkenleri tanımlamak kötü fikirdir. Tek istisna, normal sistemler için Linux olarak tanımlanabilen **CMD_ENV** veya **PS_PERSONALITY**'dir. Bu tanım olmadan **ps**, Unix98 standardının yararsız ve kötü kısımlarını izler.

## KİŞİLİK

```
390    OS/390 OpenEdition **ps** gibidir
aix    AIX **ps** gibidir
bsd    FreeBSD **ps** gibidir (tamamen standart-dışı)
compaq   Digital Unix **ps** gibidir
debian   Eski Debian **ps** gibidir
digital  Tru64 (Digital Unix idi, OSF/1 idi) **ps** gibidir
gnu    Eski Debian **ps** gibidir
hp     HP-UX **ps** gibidir
hpux    HP-UX **ps** gibidir
irix    Irix **ps** gibidir
**linux   ***** önerilen *******
old    ilk Linux **ps** gibidir (tamamen standart-dışı)
os390   OS/390 Open Edition **ps** gibidir
posix   ard
s390    OS/390 Open Edition **ps** gibidir
sco    SCO **ps** gibidir
sgi    Irix **ps** gibidir
solaris2  Solaris 2+ (SunOS 5) **ps** gibidir
sunos4   SunOS 4 (Solaris 1) **ps** gibidir (tamamen standart-dışı)
svr4    standart
sysv    standart
tru64   Tru64 (Digital Unix idi, OSF/1 idi) **ps** gibidir
unix    standart
unix95   standart
unix98   standart
```
## İLGİLİ BELGELER


**pgrep**(1), **pstree**(1), **top**(1), **proc**(5).
## STANDARTLAR


**ps**'nin bu sürümü şu standartlarla uyumludur:
* 1.

Single Unix Belirtiminin 2. sürümü
* 2.
The Open Group Teknik Standardının Temel Belirtimleri, Sayı 6
* 3.
IEEE Std 1003.1, 2004 Sürümü
* 4.
X/Open Sistem Arayüzleri Eklentisi [UP XSI]
* 5.
ISO/IEC 9945:2003
## YAZAN


**ps** ilk olarak Branko Lankester tarafından yazılmıştır. Michael K. Johnson, *proc* dosya sistemini kullanmak için önemli ölçüde yeniden yazdı ve süreçteki birkaç şeyi değiştirdi. Michael Shields, PID listesi özelliğini ekledi. Charles Blake, çok düzeyli sıralama, dirent tarzı kütüphane, aygıt adından numaraya eşlenmiş veritabanı, doğrudan *System.map* üzerinde yaklaşık ikil arama ve birçok kod ekledi ve belge temizliği yaptı. David Mossberger-Tang, psupdate için genel BFD desteğini yazdı. Albert Cahalan, tam Unix98 ve BSD desteği için, bazı çirkin kodlamalarla eski ve yabancı sözdizimini yeniden yazdı.

Hata raporları için lütfen procps (at) freelists.org adresini kullanın. Üyelik gerekmez veya önerilmez.
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
