---
tags: ['linux', 'manpage', 'turkish', 'command', 'user_command']
---

U * nless required by applicable law or agreed to in writing, software
d * istributed under the License is distributed on an "AS IS" BASIS,
W * ITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
S * ee the License for the specific language governing permissions and
l * imitations under the License.
## İSİM


logresolve - Apache günlük dosyalarındaki IP adreslerini konak isimlerine dönüştürür
## KULLANIM

* **logresolve**

[ **-s** *dosyaismi* ] [ **-c** ] < *günlük_dosyası* > *yeni_günlük_dosyası*
## AÇIKLAMA


**logresolve**, Apache'nin erişim günlüklerindeki IP adreslerini çözümlemek için bir ardıl işlem uygulamasıdır. İsim sunucunuza bindirdiği yükü en aza indirmek için **logresolve** kendi arabelleğinde oluşturduğu eşleme tablosunu kullanır.

Apache günlük dosyasını standart girdisinden okur. IP adresleri günlük dosyası satırlarında ilk bileşen olmalı ve sonraki bileşenlerden bir boşluk ile ayrılmalıdır.
## SEÇENEKLER

**-s** *dosyaismi*
: İstatistiklerin kaydedileceği dosyanın ismi belirtilir.

**-c**
: **logresolve** uygulamasının bazı DNS sorguları yapmasına sebep olur: IP adresine karşılık olan konak ismini bulduktan sonra özgün adresle karşılaştırmak için bu konak ismine karşılık gelen IP adresini sorgular.

## ÇEVİREN


© 2022 Nilgün Belma Bugüner
Bu çeviri özgür yazılımdır: Yasaların izin verdiği ölçüde HİÇBİR GARANTİ YOKTUR.
Lütfen, çeviri ile ilgili bildirimde bulunmak veya çeviri yapmak için https://github.com/TLBP/manpages-tr/issues adresinde "New Issue" düğmesine tıklayıp yeni bir konu açınız ve isteğinizi belirtiniz.
