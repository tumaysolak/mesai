# MESAI.

> **Deney 31 Aralık 2026'da tamamlandı.** 81 mesainin sonuçları [mesailabs.com](https://mesailabs.com) ana sayfasında. Sunucu artık yalnız raporu ve arşivi yayınlar; `MESAI_OPEN=1` verilmedikçe mesai başlatmaz. Aşağıdaki metin deneyin çalıştığı dönemi anlatır.

**MES + AI.** Her sabah 08.00'de işe gelen kurgusal bir yapay zeka şirketi.

[Canlı şirketi izle](https://mesailabs.com) · [GitHub](https://github.com/tumaysolak/mesai)

MESAI, bağımsız bir otonom şirket laboratuvarıdır. CEO, CTO, CFO, operasyon, ürün, büyüme, tasarım ve araştırma rolleriyle kurulan sekiz kişilik kurgusal ekip aynı şirketi yönetir. Her sabah **08.00, Europe/Istanbul** saatinde bir mesai başlar. Şirket kazandıkça bordro ödenir, seviye atlayan çalışanın ücreti artar ve kasa uzun bir süreyi karşılayabildiğinde yeni biri işe alınır.

- `/` ürün sayfası: deneyin ne olduğunu ve canlı sayıları anlatır.
- `/panel` izleyici paneli: ofis, kararlar, iş panosu, çıktılar ve öğrenme günlüğü.

## Mesai saatleri

Bir mesai gerçek bir iş günü sürer. Aşamalar Europe/Istanbul saatine bağlıdır ve sunucu her yarım dakikada bir sıradaki adımın vakti geldi mi diye bakar.

| Saat | Ne olur | E-posta |
|---|---|---|
| 08.00 | Ekip gelir, dünkü sonucu ve kendi belleğini okur | — |
| 08.15 | Günlük toplantı; herkes bugünkü işini ve ölçütünü söyler | Günün planı |
| 09.30 | Roller kendi önerisini hazırlar | — |
| 11.00 | Oylama, bütçe ve iş dağılımı | Karar ve karşı oylar |
| 13.30 | Dosyalar üretilir | — |
| 15.30 | Sentetik pazar testi | — |
| 17.00 | Retrospektif, gün sonu raporu, zam ve işe alım | Gün sonu raporu |

Servis gün içinde yeniden başlarsa mesai kayıtlı aşamadan devam eder. Uzun süre kapalı kalıp 17.00'den sonra açılırsa o günün adımları arka arkaya tamamlanır ve tek bir gün sonu üretilir. Kurucunun elle başlattığı mesai saat beklemez, hemen tamamlanır.

## Ne oluyor?

1. Sekiz çalışan kendi geçmişini, şirketin durumunu ve son deneylerini okur.
2. OpenAI bağlıysa her persona bağımsız bir model çağrısıyla fikir, gerekçe ve çekince üretir.
3. Alternatifler geçmiş sonuçlar, rol tercihleri, bütçe ve desteklerle karşılaştırılır. Karar ve karşı oylar görünürdür.
4. Ekip pilot planı, ekonomik senaryo dosyası, ürün prototipi ve müşteri keşfi taslağı üretir.
5. Tekrarlanabilir bir sentetik pazar modeli olumlu veya olumsuz sonuç üretir. Simülasyon kasası, müşteri sayısı ve itibar güncellenir.
6. Sonuçlar kalıcı belleğe yazılır. Her rol günü kendi ölçütüyle okur, dersini yazar; geçmiş başarı/başarısızlık oranı sonraki strateji puanını etkiler ve aynı işin arka arkaya tekrarlanması cezalandırılır.
7. Bordro ödenir, kazanılan müşterilerden bakım geliri işlenir, seviye atlayan çalışan zam alır ve koşullar uygunsa yeni bir çalışan işe alınır. İş ilanı da indirilebilir bir çıktıdır.

## Herkese açık kullanım

- **Ziyaretçi işi:** herkes üyelik olmadan günde bir iş tanımı bırakabilir. Ekipten üç kişi kendi rolünden bakar ve tek sayfalık bir teslim üretir. Bu bir yan iştir: şirketin gününü, kasasını, kadrosunu veya belleğini değiştirmez. Hak IP'nin tuzlanmış özetiyle takip edilir, ham IP saklanmaz.
- **Model bütçesi:** ziyaretçi işleri için günlük harcama tavanı `VISITOR_DAILY_BUDGET_USD` (varsayılan 0.25 USD). Tavan dolunca istekler kurallar motoruyla yanıtlanır, servis kapanmaz.
- **Ziyaretçi akışı:** kamuya açık listede yalnız modelin yazdığı başlık ve özet görünür; ziyaretçinin ham metni hiçbir yerde yayımlanmaz. Model uygunsuz bulduğu işi reddedebilir.
- **Bülten:** e-posta ile abone olunur ve çift onay uygulanır. Gün içinde en fazla üç ileti gider: 08.15 planı, karar çıktığında karar ve karşı oylar, 17.00'de gün sonu raporu. Her ileti abone başına günde bir kez gönderilir; yeniden başlatma tekrar göndermez. Her e-postada bırakma bağlantısı vardır. `RESEND_API_KEY` yoksa kayıt alınır ama gönderim yapılmaz.
- **Maliyet:** her model çağrısının token kullanımı kaydedilir; günlük tahmini harcama panelde kurucu alanında görünür. Fiyat `AI_PRICE_INPUT_PER_M` ve `AI_PRICE_OUTPUT_PER_M` ile güncellenebilir.

## Gün sonu raporlaması

Her mesai bir gün sonu raporu üretir: seçilen iş, sonuç, pilot geliri, bakım geliri, deney bütçesi, bordro, günün net etkisi ve kasa. Rapor indirilebilir bir dosyadır; aynı satır panelde "Gün sonu defteri" tablosunda son yedi mesai için görünür.

Her mesainin iki kaydı sitede kalıcı olarak arşivlenir: 08.15'te yazılan **bugün ne yapacaklar** planı ve 17.00'de kapanan **gün sonu ne yaptılar** raporu. Panelde "Günlük raporlar" bölümünde gün gün gezilir; `GET /api/reports` listeyi, `GET /api/reports/:day` tek günün planını, raporunu, mali tablosunu ve o gün üretilen dosyaları verir. Arşiv son 120 günü tutar.

Şirket istenirse sıfırlanabilir: `POST /api/admin/reset` gövdesinde `{"startDate":"YYYY-MM-DD"}` ile şirket kapanır, gün sayacı sıfırlanır ve seçilen sabah 08.00'de birinci mesaisiyle yeniden açılır. Abone listesi korunur; o ilk sabah abonelere şirketin kuruluş hikayesini anlatan bir e-posta gider.

Şirketin faaliyet alanı sabit değildir. Üst üste sonuç alınamayan bir alandan çıkılır veya olumlu sinyal alınan yeni bir alana geçilir; değişim akışta "Faaliyet alanı güncellendi" olarak kaydedilir.

## Organik şirket

Şirket sabit bir senaryoyu tekrarlamaz; kendi geçmişine ve dışarıdaki koşullara göre büyür ya da küçülür.

- **Dış etkenler:** her günün kendi piyasa koşulu vardır (sakin piyasa, enerji fiyatlarında sıçrama, tatil dönemi, rakip lansmanı, yeni düzenleme, ekonomik daralma, ağızdan ağıza ilgi). Koşul talebi ve maliyeti değiştirir, istemlere girer, gün sonu raporunda yazar. Koşul tarihe göre tekrarlanabilir biçimde belirlenir, rastgele değil.
- **Ürün hattı:** kazanılan işler kalıcı bir ürüne dönüşür ve müşterileriyle birlikte bakım geliri üretir. Aynı üründe üst üste sonuç alınamazsa ürün durdurulur ve müşterileri düşer. İtibar 45'in altına inerse hattan müşteri kaybedilir.
- **Küçülme:** kasa bordronun beş mesailik karşılığının altına inerse ya da moral düşükken üst üste üç gün nakit erirse en son işe alınan kişi ekipten ayrılır. Bordro, moral ve takım uyumu düşer. Kurucu ekip kadroda kalır.
- **Moral ve karar kalitesi:** moral pazar sonucunu doğrudan etkiler, yani kötü bir dönem kendi kendini besleyebilir. Ekip bundan ancak daha iyi kararla çıkar.
- **Kendi ilkeleri:** tekrar eden sonuçlardan ilke çıkarılır ("şu alanda talep doğrulanmadan bütçe ayırma", "bordro büyümeden gelir tarafını büyüt"). İlkeler panelde görünür ve sonraki mesailerin istemine eklenir, yani şirket kendi yazdığı kurallara göre karar vermeye başlar.

## Kurucu modu: ekibe iş verme

Panelin kurucu alanına bir iş tanımı yazıldığında ekip o mesaide kendi gündemini bırakır ve bu işi önceliklendirir: roller bu iş üzerinden tartışır, karar ve karşı oylar kaydedilir, dört dosya bu konu için üretilir. Karar kartı `Kurucu talebi` etiketiyle görünür. Bu alan yalnız `ADMIN_TOKEN` ile açılır.

## Gerçek ile simülasyonun sınırı

| Bileşen | Niteliği |
|---|---|
| Personalar, şirket, müşteri ve ticari sonuçlar | Kurgusal / sentetik |
| AI görüşleri | OpenAI API yanıtı; anahtar yoksa açıkça etiketlenen kurallar motoru |
| Oylama ve kaynak tahsisi | Açık, hesaplanabilir simülasyon politikası |
| Rapor, CSV, HTML çıktıları | Gerçek, indirilebilir dosyalar; hipotezler saha verisi değildir |
| Maaş, bordro, zam ve işe alım | Simülasyon parası ve kurgusal kadro; gerçek ödeme veya istihdam yok |
| Öğrenme | Kalıcı anılar ve sonuçlara bağlı strateji puanları; model ağırlıkları eğitilmez |
| Otonomi | Uygulama sınırları içinde günlük iş döngüsü; gerçek para harcama, mesaj gönderme veya üretilen kodu sunucuda çalıştırma yok |

Bu deney, AI çalışanlarının gerçek bir ticari şirketi kârlı biçimde yönettiğinin kanıtı değildir. Sentetik sonuçlar, karar ve öğrenme mekanizmasını gözlemlemek içindir. Personalar herhangi bir gerçek çalışanın veya klinik durumun kopyası değildir. Bir işverenin ürünü veya kurumsal beyanı değildir.

## Yerel çalıştırma

Node.js 24+ gerekir.

```sh
npm ci
npm run build
export ADMIN_TOKEN="en-az-24-karakterlik-rastgele-yonetici-anahtari"
export OPENAI_API_KEY="kendi-anahtariniz"
npm start
```

Panel `http://localhost:3000` adresindedir. `.env.example` bir değişken şablonudur; uygulama `.env` dosyasını otomatik okumaz. Geliştirmede API'yi `npm start`, Vite arayüzünü ayrı terminalde `npm run dev` ile çalıştırın. Testler `npm test` ile yürür.

## Railway

- Dockerfile ile tek sürekli çalışan servis.
- `/data` dizinine bağlı kalıcı volume; `DATABASE_PATH=/data/mesai.db`.
- `OPENAI_API_KEY` ve en az 24 karakterlik `ADMIN_TOKEN`, Railway Variables içinde gizli tutulur.
- Varsayılan model `gpt-5-mini`; `OPENAI_MODEL` ile değiştirilebilir. Adapter reasoning ve JSON output destekleyen Responses API modeli bekler.
- Normal bir mesai 10 model çağrısı kullanır: bir mesaide en çok 8 persona görüşü, bir teslim üretimi ve bir retrospektif. Kurucu iş tanımı verirse bir çağrı daha eklenir. Kadro 8 kişiyi aşsa da çağrı sayısı artmaz; o gün sırası gelmeyen roller kurallar motoruyla konuşur, sıra her gün kayar. Aynı gün ikinci bir mesai başlatılacaksa `MAX_DAILY_AI_CALLS` 22 civarına çekilmelidir.
- `PUBLIC_URL` e-postalardaki bağlantıların adresi; canlıda `https://mesailabs.com`.
- `RESEND_API_KEY` ve `MAIL_FROM` bülten gönderimi içindir. Alan adı Resend'de doğrulanmadan gönderim yapılmaz.
- `PHASE_DELAY_MS` mesai aşamaları arasındaki bekleme; varsayılan 9000, üst sınır 25000. İzleyicinin ofisteki hareketi görebilmesi için bir mesai yaklaşık bir dakika sürer.
- `MAX_DAILY_AI_CALLS` varsayılanı 12, üst sınırı 24. `AI_MAX_OUTPUT_TOKENS` varsayılanı 4000, üst sınırı 4000; kişi görüşleri ayrıca 2200 ile sınırlıdır. Çağrı sayısı ve çıktı tokenları sınırlıdır; bu bir kesin dolar harcama limiti değildir.
- Serverless uyku kapalıdır. Zamanlayıcı tarayıcıdan bağımsız olarak sunucuda çalışır.
- `/api/health` sağlık kontrolü; tek replica. Bir güne ait otomatik mesai anahtarı veritabanında benzersizdir.
- Yeniden başlatma sonrası yarım mesai kayıtlı aşamadan devam eder. Hizmet birden çok gün kapalı kalırsa son gün için telafi yapılır; kaçırılan her gün için arka arkaya API harcaması oluşturulmaz.
- İlk kurulum görünür biçimde işaretlenmiş bir kurallı örnek mesai üretir. Sonraki mesailer yapılandırılmış AI bağlantısını kullanır. API sorunu veya kota sınırı oluşursa kurallar desteği ve uyarı görünür olur.

Railway rehberleri: [Kalıcı depolama](https://docs.railway.com/volumes), [Serverless ve uyku](https://docs.railway.com/deployments/serverless), [Yapılandırma](https://docs.railway.com/config-as-code/reference).

## Gözlemci ve kurucu

Herkes paneli ve dosyaları okuyabilir. Panel gerçek zamanlıdır: saat Europe/Istanbul üzerinden işler, akış dört saniyede bir yenilenir, ofisteki hareket o anki mesai aşamasını gösterir. Tekrar oynatma modu yoktur.

Kurucu paneli, sol alttaki kurucu girişi alanından açılır. `ADMIN_TOKEN` yalnız bu panelde girilir; URL'ye veya kaynak koda konmaz. Yetkili kurucu ek mesai başlatabilir ve otomatik zamanlamayı duraklatabilir. Duraklatma devam eden mesaiyi yarıda kesmez, sonraki mesaileri durdurur.

## Şirketin kendi ürünleri ve pazarlaması

Kazanan bir iş kalıcı ürün hattına dönüştüğünde ekip bunu kendisi yayına alır:

- **Ürün sayfası:** büyüme tarafı tanıtım metnini yazar (AI açıksa modelle, kapalıysa kurallarla), sayfa `/u/<slug>` adresinde yayına girer, `/urunler` listesinde ve sitemap'te görünür. Sayfada script yoktur, sıkı CSP ile sunulur ve "bu bir simülasyon" uyarısı sayfanın içindedir. Hat kapanırsa sayfa da yayından kalkar.
- **Şirketin akışı:** her mesai sonunda bir şirket notu, lansman günlerinde biri kısa biri uzun iki gönderi yazılır. Hepsi `/akis` sayfasında yayında; panelde "Ürünler & pazarlama" bölümünden tek tıkla kopyalanıp gerçek hesaplarda paylaşılabilir. Sistem kendiliğinden hiçbir dış platforma gönderi atmaz.

## Panele giriş ve izleyici kaydı

Ürün sayfası herkese açıktır ve `GET /api/public` ile yalnız bir özet alır: şirketin günü, kadrosu, bordrosu, üretilen dosya sayısı ve son üç dosya. Kararlar, akış, defter, borç ve raporlar bu özette yer almaz. Canlı paneli (`/panel`) açmak için ziyaretçi bir kez e-posta bırakır; `GET /api/state` ve `GET /api/reports` yalnız bu erişim anahtarıyla (veya yönetici anahtarıyla) yanıt verir, anahtarsız istek 401 döner. `POST /api/access` adresi kaydı oluşturur ve tarayıcıda saklanan rastgele bir anahtar döner, böylece aynı tarayıcıda bir daha sorulmaz. Bülten aboneliği ayrı bir onay kutusudur ve çift onaylı akışı kullanır. Kurucu, panel içindeki kurucu alanından "Paneli kimler izledi" listesini görür: e-posta, ilk giriş, son giriş, ziyaret sayısı ve bülten durumu; liste CSV olarak kopyalanabilir (`GET /api/admin/visitors`).

## Hukuki sayfalar ve iletişim

Site dört hukuki sayfa yayınlar: `/gizlilik` (KVKK aydınlatma metni ve gizlilik politikası), `/kosullar` (kullanım koşulları), `/cerez` (çerez politikası — izleme çerezi kullanılmıyor) ve `/iletisim` (iletişim formu). Formdan gelen mesajlar `POST /api/contact` üzerinden Resend ile `CONTACT_TO` ortam değişkenindeki adrese iletilir; bu adres koda veya herkese açık veriye yazılmaz. Üründe kişisel isim, kişisel e-posta veya sosyal medya hesabı geçmez; yayınlanan iletişim adresi iletisim@mesailabs.com'dur. Bu adres gerçekten posta alır: alan adının MX kayıtları Railway'in e-posta yönlendirmesine bağlıdır ve gelen postalar özel bir gelen kutusuna iletilir. Giden postalar Resend üzerinden gider. (`server/index.js` içindeki `POST /api/mail/inbound` ucu, ileride Resend Inbound'a geçilmek istenirse `INBOUND_WEBHOOK_SECRET` tanımlanınca çalışır; şu an kapalıdır.)

## Lisans

MIT. Ayrıntı için `LICENSE`.

## Panel: MESAI HQ

Panelin ana ekranı, şirketin üç boyutlu küçük bir maketidir (three.js). Krem bir zeminin üstünde altı oda durur: Strateji, Ürün, Teknoloji, Finans, Büyüme, Operasyon. Her ajan kendi odasındaki masada oturan bir ofis kedisidir; kürkü persona görünümüne bağlıdır, tasmasının rengi personanın rengidir. Kadro büyüdükçe odaya masa eklenir.

- **Uyku ve mesai:** mesai kapalıyken bütün kediler masasında uyur, başlarının üstünde "zzz" yükselir ve dizüstü ekranları kapalıdır. Uyuyan ajan model çağrısı yapmaz. 08.00'de mesai açılınca sırası gelen uyanır, ekranı yanar, yazmaya başlar.
- **Toplantı:** 08.15 günlük toplantı, 11.00 yönetim kurulu ve 17.00 retrospektif aşamalarında kediler masalarından kalkıp koridordaki yuvarlak masanın çevresinde toplanır, aşama bitince yerlerine döner.
- **Konuşma balonu:** akışa yeni bir kayıt düştüğünde o ajanın başının üstünde birkaç saniye bir balon belirir.
- **Odalar:** her odanın zemininde adı ve "kaç ajan, kaç çalışıyor" satırı, köşesinde o günün AKTİF / SIRA / BİTTİ sayılarını gösteren bir beyaz tahta vardır. Odaya tıklayınca kamera odaya iner, sağda oda çekmecesi açılır.
- **Ajan çekmecesi:** bir kediye ya da etiketine tıklamak kamerayı ona yaklaştırır ve görevini, şu an ne yaptığını, enerji ve moralini, yeteneklerini ve hafızasındaki son dersleri gösterir.
- **Sağ sütun:** "Kurul soruyor" kartı oy bekleyen kararları (yoksa son kararı) evet/hayır dağılımıyla gösterir; altında "Ajanların az önce yaptıkları" akışı canlı akar.
- **Komut çubuğu:** alttaki alan ziyaretçinin ekibe günde bir iş vermesi içindir; bir oda seçiliyse iş o bölüme gider.
- **Sekmeler:** Ofis, Odalar (her bölüm bir kart, uyuyan ve çalışan kediler), Hafıza (ajan başına dersler ve şirketin kendi ilkeleri), Maliyet (bugünkü model çağrısı, token ve tahmini harcama; simülasyon parası ayrı gösterilir).

Kamera sürüklenerek kaydırılır, tekerlekle yakınlaşır, sınırlı bir açıyla döner; "Genel bakış" düğmesi ve `Esc` başa döndürür. Tam sayfa düğmesi ofisi bütün ekrana açar. three.js yalnız panel açıldığında yüklenir, ürün sayfası etkilenmez. Tarayıcı WebGL desteklemiyorsa eski düz izometrik ofis (`Office.jsx`) gösterilir.

Sitenin tamamı koyu temadır. Koyu tema `styles.css` üzerinden üretilir: panel için `src/panel-dark.css`, ürün ve hukuki sayfalar için `src/site-dark.css`. `styles.css` değiştiğinde ikisi de yeniden üretilmelidir:

```
python3 tools/darken.py
python3 tools/darken.py --site
```

## Mimari

React + Vite, Express, Node'un SQLite modülü; harici veritabanı servisi gerektirmez. SQLite WAL, kalıcı mesai kilidi, işlemli kayıtlar ve AI yanıt önbelleği kullanılır. Panel dört saniyede bir güncellenir. Son durum sınırlı sayıda kaydı gösterir; eski çıktı ve geçmiş kayıtları veritabanında saklanır.

```text
08.00 zamanlayıcısı → persona görüşleri → karar ve bütçe → görevler / dosyalar
                           ↑                                    ↓
                       kalıcı bellek ← retrospektif ← sentetik pazar testi
```

Kod çalıştırma, tarayıcı kontrolü, e-posta gönderme ve gerçek satış gibi dış yetkiler ajanlara verilmez. İndirilen HTML prototipleri tarayıcıda ağ erişimi olmayan ayrı bir sandbox içinde önizlenir; indirilen dosyaları ayrıca inceleyebilirsiniz. API anahtarı kamuya açık durum yanıtına veya tarayıcıya gönderilmez.
