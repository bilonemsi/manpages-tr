---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

## İSİM


install - dosyaları kopyalar, özniteliklerini ayarlar
## KULLANIM

* **install**

[*SEÇENEK*]... [**-T**] *KAYNAK HEDEF*
* **install**
[*SEÇENEK*]... *KAYNAK*... *DİZİN*
* **install**
[*SEÇENEK*]... **-t** *DİZİN KAYNAK*...
* **install**
[*SEÇENEK*]... **-d** *DİZİN*...
## AÇIKLAMA


Bu kurulum uygulaması, (genellikle yeni derlenmiş) dosyaları seçtiğiniz hedef konumlara kopyalar. Bir GNU/Linux sistemine kullanıma hazır bir paket indirmek ve kurmak istiyorsanız, bunun yerine **yum**(1) veya **apt**(1) gibi bir paket yöneticisi kullanmanız gerekir.

İlk üç biçimde *KAYNAK* *HEDEF*e veya birden fazla *KAYNAK* mevcut *DİZİN*e kopyalanır, aynı zamanda izin kiplerini ve sahip/grup bilgilerini de tanımlar. Dördüncü biçimde, ilgili *DİZİN*(ler)in bütün bileşenlerini oluşturur.

Uzun seçeneklerdeki girdiler zorunlu olsun olmasın kısa seçeneklerde de geçerlidir.
**--backup**[=*YÖNTEM*]
: Varolan hedef dosyalarının her birini yedekler.

**-b**
: **--backup** gibidir fakat herhangi bir girdi kabul etmez.

**-c**
: Yoksayılır.

**-C**, **--compare**
: Kaynak ve hedef dosya çiftlerinin her birini karşılaştırır. Bazı durumlarda hedefi değiştirmeden bırakır.

**-d**, **--directory**
: Tüm girdileri dizin adı olarak ele alınır; belirtilen dizinlerin tüm bileşenleri oluşturulur.

**-D**
: *HEDEF*in veya **--target-directory** hedefininin sonuncu hariç tüm bileşenleri oluşturulduktan sonra *KAYNAK* *HEDEF*e kopyalanır.

**-g**, **--group=***GRUP*
: Sürecin geçerli grubu yerine *GRUP* atanır.

**-m**, **--mode=***KİP*
: İzin kipini rwxr-xr-x yerine *KİP* olarak atar (**chmod**(1) gibi).

**-o**, **--owner=***SAHİP*
: Sahibi atar (yalnızca root yapabilir).

**-p** **--preserve-timestamps**
: *KAYNAK* dosyalarının erişim/değişim zaman damgalarını ilgili hedef dosyalarına uygular.

**-s**, **--strip**
: Simge tablolarını soyar.

**--strip-program=***UYGULAMA*
: İkil dosyaları soyan uygulama

**-S**, **--suffix=***SONEK*
: Öntanımlı yedek soneki yerine *SONEK* kullanır.

**-t**, **--target-directory=***DİZİN*
: Tüm *KAYNAK* dosyalarını *DİZİN*e kopyalar.

**-T**, **--no-target-directory**
: *HEDEF*, normal dosya olarak ele alınır.

**-v**, **--verbose**
: Oluşturuldukça her dizinin adını gösterir

**--preserve-context**
: SELinux güvenlik bağlamını korur. Yalnızca SELinux'un etkin olduğu çekirdeklerde çalışır.

**-Z**
: Hedef dosyanın SELinux güvenlik bağlamını ve oluşturulan her dizine öntanımlı türü tanımlar.

**--context**[=*BAĞLAM*]
: girdisiz kullanılırsa **-Z** gibidir. *BAĞLAM* belirtilirse SELinux veya SMACK güvenlik bağlamına *BAĞLAM* atanır.

**--help**
: Yardım iletisini gösterir ve çıkar.

**--version**
: Sürüm bilgilerini gösterir ve çıkar.
  **--suffix** seçeneği veya **SIMPLE_BACKUP_SUFFIX** ortam değişkeni ile belirtilmediği sürece, yedekleme soneki '**~**' dir. Sürüm denetim yöntemi **VERSION_CONTROL** ile veya **--backup** seçeneği ile seçilebilir. Değerler şunlardır:

**none, off**
: Asla yedekleme yapmaz (**--backup** belirtilmiş olsa bile)

**numbered, t**
: Numaralı yedekleme yapılır.

**existing, nil**
: Numaralandırılmış yedekler varsa, numaralı, aksi durumda basit yedekleme yapar.

**simple, never**
: Daima basit yedekleme yapar.

## YAZAN


David MacKenzie tarafından yazılmıştır.
## GERİBİLDİRİM


GNU coreutils sayfası: <http://www.gnu.org/software/coreutils/>
## TELİF HAKKI


Telif hakkı © 2021 Free Software Foundation, Inc. Lisans GPLv3+: GNU GPL sürüm 3 veya üstü <http://gnu.org/licenses/gpl.html> Bu bir özgür yazılımdır: Yazılımı değiştirmek ve dağıtmakta özgürsünüz. Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
## İLGİLİ BELGELER


GNU coreutils sayfasında: <http://www.gnu.org/software/coreutils/install>
Veya sisteminizde: **info '(coreutils) install invocation'**
## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
