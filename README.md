# Çoklu Görüntü Dönüşümü ve Adaptif Özellik Füzyonu ile Ağ Saldırılarının Tespit Edilmesi

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-006699)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?logo=googlecolab&logoColor=white)
![CICIDS2017](https://img.shields.io/badge/Veri%20Seti-CICIDS2017-2563EB)

CICIDS2017 ağ akışlarını RGB Mapping, Gramian Angular Field (GAF) ve Recurrence Plot (RP) görüntülerine dönüştüren, CNN tabanlı özellik füzyonu ve klasik makine öğrenmesi yöntemlerini karşılaştıran akademik görüntü işleme projesidir.

**Gazi Üniversitesi · Teknoloji Fakültesi · Bilgisayar Mühendisliği**  
BMT426 Görüntü İşleme, 2026–2027 Güz Dönemi, Proje 1a

## Projenin öne çıkan özellikleri

- CICIDS2017 üzerinden oluşturulan **48.473 trafik penceresi**, üç görüntü temsili ve ortak eğitim, doğrulama ve test ayrımları.
- İkili ve çok sınıflı sınıflandırma için **22 deneysel model yapılandırması**.
- Doğrulama Macro-F1 ölçütüne dayalı model seçimi ve dört model seçim kilidi.
- Üç füzyon yöntemi, iki kollu katkı deneyleri, sınıf bazlı değerlendirme ve örneğe özgü adaptif ağırlık analizi.
- Hesaplama maliyeti, karışıklık matrisleri ve nihai test sonuçlarını içeren deneysel kayıtlar.

## Araştırma amaçları

- Ağ trafiğinin farklı görüntü temsillerine dönüştürülmesinin sınıflandırma başarısını incelemek.
- Tek temsil CNN modellerini, klasik makine öğrenmesi ve üç füzyon yöntemiyle karşılaştırmak.
- Temsil katkısını, adaptif ağırlıkları, sınıf bazlı performansı ve hesaplama maliyetini değerlendirmek.

## Veri seti ve ön işleme

Canadian Institute for Cybersecurity tarafından yayınlanan CICIDS2017, Temmuz 2017'de toplanan normal ve saldırı trafiğinin etiketli ağ akışlarını içerir. Projede IP ve zaman damgası alanlarını içeren **GeneratedLabelledFlows** sürümü kullanılmıştır. [Resmî veri seti ve indirme sayfası](https://www.unb.ca/cic/datasets/ids-2017.html).

Etiketsiz ve geçersiz kayıtlar temizlenmiş, zaman damgaları incelenmiş ve saldırı etiketleri üst kategorilere eşlenmiştir. Çift yönlü IP çiftleri ve 5 dakikalık zaman blokları üzerinden gruplama yapılmış, 60 saniyelik oturum boşluk eşiğiyle veri bölme kontrolü uygulanmıştır. Paket, süre, protokol ve TCP bayrağı bilgilerini kapsayan 20 özellik seçilmiştir. Min-Max normalizasyonu yalnızca eğitim verisinde öğrenilmiş ve değerler [0, 1] aralığına kırpılmıştır.

| Kayıt veya pencere | Sayı |
| --- | ---: |
| Ham kayıt | 3.119.345 |
| Etiketli ham kayıt | 2.830.743 |
| Temiz kayıt | 2.827.562 |
| Nihai pencere | 48.473 |
| Eğitim | 33.939 |
| Doğrulama | 7.267 |
| Test | 7.267 |

Her pencere 32 ardışık akış ve 20 özellik içerir (32 × 20). Adım uzunluğu 32, örtüşme %0'dır. Normal trafik ile tek saldırı türü içeren pencereler saldırı olarak etiketlenmiş, birden fazla saldırı türü içeren pencereler elenmiştir. Kaydedilen kontrollerde ortak oturum ve sayısal pencere hash sayısı sıfırdır. Pencere kimlikleri ve veri ayrımları sonraki aşamalarda korunmuştur.

- **İkili sınıflandırma:** BENIGN ve Saldırı.
- **Çok sınıflı sınıflandırma:** BENIGN, Botnet, Brute Force, DDoS, DoS, PortScan ve Web Attack.

[Ön işleme yapılandırması](sonuclar/veri_on_isleme/nihai_veri_yapilandirmasi.json) · [Pencere özeti](sonuclar/trafik_pencereleri/trafik_pencereleri_ozeti.txt)

## Deneysel iş akışı

```mermaid
flowchart TD
    A["CICIDS2017 GeneratedLabelledFlows"] --> B["Veri analizi ve temizleme"]
    B --> C["Zaman blokları, oturum kontrolü, veri bölme"]
    C --> D["Eğitim verisinde öğrenilen Min-Max normalizasyonu ve 32 x 20 pencereler"]
    D --> E["640 boyutlu vektör"]
    E --> F["Random Forest ve XGBoost"]
    D --> G["RGB / GAF / RP görüntüleri"]
    G --> H["Bağımsız CNN modelleri ve doğrulama ile seçim"]
    H --> I["Seçilen CNN modellerinin dondurulmuş 32 boyutlu özellikleri"]
    I --> J["Eğitim verisinden hesaplanan RMS ölçekleme"]
    J --> K["Concatenation / Equal Weight / Adaptive"]
    J --> L["İki kollu adaptif katkı analizi"]
    F --> M["Doğrulama Macro-F1 ile model seçimi ve seçim kilitleri"]
    H --> M
    K --> M
    L --> M
    M --> N["Nihai test ve performans analizi"]
```

## Görüntü dönüşümleri

| Temsil | Yöntem | Boyut |
| --- | --- | --- |
| RGB | Paket özellikleri kırmızı, zaman özellikleri yeşil, protokol ve bayraklar mavi kanala yazılır. Kullanılmayan sütunlar sıfırla doldurulur. | 32 × 32 × 3 |
| GAF | 20 özelliğin Gramian Angular Summation Field (GASF) matrisleri ortalanır ve [0, 1] aralığına dönüştürülür. | 32 × 32 × 1 |
| RP | RMS Öklid uzaklığı eşiklenir. Epsilon (0.001), doğrulama kümesinde ortalama ikili entropiye göre seçilmiştir. | 32 × 32 × 1 |

![RGB, GAF ve RP görüntü örnekleri](grafikler/goruntu_donusumleri/rgb_gaf_rp_karsilastirmasi.png)

[Görüntü dönüşümü özeti](sonuclar/goruntu_donusumleri/goruntu_donusumleri_ozeti.txt)

## Model mimarileri ve katkı analizi

**Random Forest ve XGBoost:** 32 × 20 matrisler 640 boyutlu vektörlere açılır. Aday modeller doğrulama Macro-F1 değerine göre seçilir.

**CNN:** Her temsil ve sınıflandırma görevi için bağımsız CNN kullanılır. Mimari 3 × 3 çekirdekli 16 ve 32 kanallı iki evrişim katmanı, ReLU, 2 × 2 maksimum havuzlama, 32 boyutlu tam bağlantılı özellik katmanı ve doğrusal sınıflandırıcıdan oluşur. Adam, ağırlıklı Cross-Entropy ve doğrulama Macro-F1 tabanlı erken durdurma uygulanmıştır. [CNN mimarisi](yardimci_kodlar/cnn_mimarisi.py)

**Füzyon:** Eğitilen CNN kolları dondurulur. Özellikler yalnızca eğitim kümesinden hesaplanan RMS katsayıları ile ölçeklenir. Her yöntemde doğrusal sınıflandırıcı kullanılır.

| Yöntem | Özellik birleştirme |
| --- | --- |
| Concatenation | Üç 32 boyutlu vektörün 96 boyutlu birleşimi |
| Equal Weight | Her kola 1/3 ağırlık verilerek 32 boyutlu ağırlıklı toplam |
| Adaptive Feature Fusion | Birleştirilmiş özelliklerden 32 birimli ReLU katmanı ve Softmax ile örneğe özgü kol ağırlıkları öğrenilir. Ağırlıklı toplam 32 boyutludur. |

[Füzyon mimarisi](yardimci_kodlar/fuzyon_mimarisi.py)

**Katkı analizi (ablation):** RGB+GAF, RGB+RP ve GAF+RP çiftleri için adaptif başlıklar ayrı eğitilmiştir. Üç tekli temsil, üç ikili kombinasyon ve üçlü adaptif füzyon karşılaştırılır. Her iki görevde toplam 22 yapılandırma değerlendirilmiştir (4 klasik ML, 6 CNN, 6 üç kollu füzyon, 6 iki kollu katkı modeli).

## Nihai test sonuçları

Model seçiminde doğrulama kümesinin Macro-F1 değeri kullanılmıştır. Bütün nihai sonuçlar aynı 7.267 test penceresine aittir. Accuracy doğru sınıflandırma oranını, Macro-F1 sınıf bazlı F1 skorlarının eşit ağırlıklı ortalamasını, FPR normal trafik pencerelerinin saldırı olarak sınıflandırılma oranını ve saldırı duyarlılığı gerçek saldırı pencerelerinin tespit edilme oranını ifade eder. Çok sınıflı görevde saldırı duyarlılığı, saldırı alt kategorisinin doğru tahmininden bağımsız olarak saldırı tespitini ölçer. Precision, recall, weighted F1, balanced accuracy ve karışıklık matrisleri de kayıtlıdır.

### İkili sınıflandırma

| Model | Accuracy (%) | Macro-F1 (%) | FPR (%) | Saldırı duyarlılığı (%) |
| --- | ---: | ---: | ---: | ---: |
| Random Forest | 98.3212 | 97.0952 | 0.0674 | 91.1278 |
| XGBoost | 98.4588 | 97.3464 | 0.1179 | 92.1053 |
| RGB CNN | 92.7756 | 88.7874 | 6.7206 | 90.5263 |
| GAF CNN | 90.3949 | 82.3571 | 3.3687 | 62.5564 |
| RP CNN | 87.4226 | 80.1377 | 9.4324 | 73.3835 |
| Concatenation | 92.7618 | 88.7171 | 6.5858 | 89.8496 |
| Equal Weight | 92.7618 | 88.6528 | 6.4005 | 89.0226 |
| Adaptive RGB+GAF+RP | 92.8306 | 88.8272 | 6.5521 | 90.0752 |
| Adaptive RGB+GAF | 92.8306 | 88.8444 | 6.6027 | 90.3008 |
| Adaptive RGB+RP | 92.8031 | 88.7901 | 6.5858 | 90.0752 |
| Adaptive GAF+RP | 89.1289 | 83.6096 | 9.9377 | 84.9624 |

### Çok sınıflı sınıflandırma

| Model | Accuracy (%) | Macro-F1 (%) | FPR (%) | Saldırı duyarlılığı (%) |
| --- | ---: | ---: | ---: | ---: |
| Random Forest | 96.7112 | 92.3194 | 0.0000 | 82.0301 |
| XGBoost | 97.3854 | 93.5758 | 0.0337 | 87.4436 |
| RGB CNN | 92.8031 | 85.1284 | 6.5353 | 91.6541 |
| GAF CNN | 90.3674 | 58.2202 | 7.6470 | 84.6617 |
| RP CNN | 83.8585 | 55.6529 | 13.1716 | 82.2556 |
| Concatenation | 92.9545 | 85.3221 | 6.6195 | 93.2331 |
| Equal Weight | 90.9729 | 74.7209 | 7.3943 | 85.4887 |
| Adaptive RGB+GAF+RP | 92.9545 | 82.7700 | 6.5858 | 93.1579 |
| Adaptive RGB+GAF | 92.2251 | 81.0161 | 7.1753 | 90.6767 |
| Adaptive RGB+RP | 91.1105 | 75.2635 | 7.0743 | 91.2030 |
| Adaptive GAF+RP | 88.1794 | 64.4161 | 10.8809 | 87.1429 |

[22 modelin nihai test sonuçları (CSV)](sonuclar/nihai_test/tum_22_model_nihai_test_sonuclari.csv) · [Sınıf bazlı sonuçlar](sonuclar/nihai_test/tum_22_model_sinif_performansi.csv)

![İkili test karşılaştırması](grafikler/nihai_test/genel_karsilastirma/ikili_accuracy_macro_f1.png)

![Çok sınıflı test karşılaştırması](grafikler/nihai_test/genel_karsilastirma/cok_sinifli_accuracy_macro_f1.png)

### Bulguların değerlendirilmesi

XGBoost, değerlendirilen yapılandırmalar arasında her iki görevde en yüksek gözlenen test Macro-F1 değerine ulaşmıştır. RGB CNN, her iki görevde tek görüntü kullanan CNN modelleri arasında en yüksek Macro-F1 değerini elde etmiştir. Çok sınıflı görevde Concatenation füzyonu, RGB CNN'ye göre sınırlı bir Macro-F1 artışı göstermiştir. İkili görevde RGB+GAF adaptif modeli, görüntü tabanlı yapılandırmalar arasında en yüksek gözlenen test Macro-F1 değerine sahiptir.

Çok sınıflı adaptif modelde PortScan pencerelerinde GAF, DDoS pencerelerinde RGB ve BENIGN pencerelerinde RP baskın ağırlık almıştır. Bu gözlemler elde edilen ağırlık dağılımlarını betimler. Temsillerin nedensel katkısı ve diğer veri setlerine genellenebilirlik için ek deneyler gerekir.

![Temsil kombinasyonlarının test Macro-F1 karşılaştırması](grafikler/nihai_test/genel_karsilastirma/yedi_goruntu_kombinasyonu_test_macro_f1.png)

![Çok sınıflı adaptif ağırlıkların sınıflara göre dağılımı](grafikler/nihai_test/adaptif_agirlik_analizi/cok_sinifli_adaptif_sinif_agirliklari.png)

[Nihai bilimsel sonuç özeti](sonuclar/proje_nihai_ozeti/proje_bilimsel_sonuc_ozeti.txt)

## Hesaplama maliyeti

| Model grubu | Cihaz | Model sayısı | Toplam eğitim süresi (sn) |
| --- | --- | ---: | ---: |
| Klasik ML | CPU | 4 | 186.1120 |
| CNN | GPU | 6 | 531.1911 |
| Füzyon | GPU | 6 | 301.2164 |
| Katkı | GPU | 6 | 341.9732 |

Kaydedilen toplam görüntü dönüşüm süresi 6.8952 sn, eğitim ve doğrulama CNN özellik çıkarma süresi 9.4258 sn'dir. Füzyon ve katkı süreleri dondurulmuş özelliklerle eğitilen başlıkları kapsar. CNN süreleri doğrulamayı da içerir. CPU ve GPU ölçümleri farklı donanımlarda yapılmıştır. Toplu tahmin süreleri, disk ve dönüşüm maliyetleri dahil uçtan uca tek pencere gecikmesini temsil etmez.

[Eğitim maliyetleri](sonuclar/performans_degerlendirme/hesaplama_maliyeti/model_grubu_egitim_maliyetleri.csv) · [ML tahmin ve model boyutları](sonuclar/performans_degerlendirme/hesaplama_maliyeti/nihai_ml_hesaplama_maliyetleri.csv) · [Derin öğrenme tahmin maliyetleri](sonuclar/performans_degerlendirme/hesaplama_maliyeti/derin_ogrenme_test_tahmin_maliyetleri.csv)

## Bilimsel sınırlılıklar

- Bazı zaman damgaları dakika hassasiyetindedir. Dakika içi gerçek sıra belirsizdir ve saat düzeltmesi varsayımlara dayanır.
- Oturum ayrımı ve hash kontrolleri olası bağımlılıkları azaltır. Saldırı kampanyalarının bağımsızlığını garanti etmez.
- Botnet test kümesinde yalnızca 3 pencere vardır. Heartbleed, Infiltration ve SQL Injection nihai pencerelerde temsil edilmemiştir. DoS alt türleri kümeler arasında farklı dağılmıştır.
- GAF ve RP dönüşümleri bilgi kaybına yol açabilir. RP görüntülerinde tekrarlar vardır ve farklı pencereler aynı görüntüyü üretebilir.
- Bağımsız CNN özellik uzaylarının bileşenleri anlamsal olarak hizalanmış olmayabilir. Adaptif ağırlıklar tek başına nedensel katkı kanıtı sağlamaz.
- Deneyler tek rastgele tohumla gerçekleştirilmiştir. Farklı veri setleri ve koşullara genellenebilirlik ayrıca incelenmelidir.

## Depo yapısı

```text
.
├── kodlar/                 # 9 Jupyter notebook
├── yardimci_kodlar/        # CNN ve füzyon mimarileri
├── grafikler/              # Görüntü örnekleri ve performans grafikleri
├── sonuclar/               # Deneysel kanıtlar ve analizler
│   ├── veri_seti_analizi/
│   ├── veri_on_isleme/
│   ├── trafik_pencereleri/
│   ├── goruntu_donusumleri/
│   ├── makine_ogrenmesi/
│   ├── cnn_modelleri/
│   ├── ozellik_fuzyonu/
│   ├── katki_analizi/
│   ├── nihai_test/
│   ├── performans_degerlendirme/
│   └── proje_nihai_ozeti/
├── veriler/                # Pencere ve görüntü manifestoları
├── dosya_envanteri.csv
├── requirements.txt
└── README.md
```

## Kurulum ve Google Colab

Notebook'lar Google Colab ve Google Drive ortamında çalışacak şekilde hazırlanmıştır. Paketler [requirements.txt](requirements.txt) dosyasındadır. Tarihsel ortam bilgileri [ML deney ortamı](sonuclar/makine_ogrenmesi/deney_ortami.json) ve [füzyon deney ortamı](sonuclar/ozellik_fuzyonu/fuzyon_deney_ortami.json) dosyalarında kayıtlıdır. Yeterli RAM ve Drive alanı gerekir. CNN ve füzyon çalışmaları için GPU seçin ve Colab PyTorch/CUDA uyumunu koruyun.

1. Depo içeriğini Google Drive'da `MyDrive/Proje1a_CICIDS2017` klasörüne yerleştirin. Notebook'ların varsayılan yolu `/content/drive/MyDrive/Proje1a_CICIDS2017` şeklindedir.
2. Resmî siteden GeneratedLabelledFlows arşivini indirin ve sekiz CSV dosyasını `veriler/ham/` altında çıkarın. İlk notebook bu dizini özyinelemeli tarar.
3. Notebook'u Colab'da açın, Drive bağlantısına izin verin ve gerekli paketler eksikse bir hücrede aşağıdaki komutu çalıştırın.

   ```python
   %pip install -r /content/drive/MyDrive/Proje1a_CICIDS2017/requirements.txt
   ```

4. Yeni deneyleri ayrı bir Drive kopyasında yürütün. Notebook hücreleri sonuçları ve model seçim kayıtlarını yeniden yazabilir.

### Çalıştırma sırası

1. [01_veri_seti_analizi.ipynb](kodlar/01_veri_seti_analizi.ipynb)
2. [02_veri_on_isleme.ipynb](kodlar/02_veri_on_isleme.ipynb)
3. [03_trafik_pencereleri.ipynb](kodlar/03_trafik_pencereleri.ipynb)
4. [04_goruntu_donusumleri.ipynb](kodlar/04_goruntu_donusumleri.ipynb)
5. [05_makine_ogrenmesi.ipynb](kodlar/05_makine_ogrenmesi.ipynb)
6. [06_cnn_modelleri.ipynb](kodlar/06_cnn_modelleri.ipynb)
7. [07_ozellik_fuzyonu.ipynb](kodlar/07_ozellik_fuzyonu.ipynb)
8. [08_katki_analizi.ipynb](kodlar/08_katki_analizi.ipynb)
9. [09_nihai_test_degerlendirmesi.ipynb](kodlar/09_nihai_test_degerlendirmesi.ipynb)

## Tekrarlanabilirlik ve yayın kapsamı

Ham CSV verileri, IP içeren grup kayıtları, işlenmiş akış matrisleri, görüntü ve CNN özellik dizileri (`.npy`, `.npz`), model ağırlıkları, ölçekleyiciler ve checkpoint dosyaları yayın kapsamı dışındadır. Depoda manifestolar, dört model seçim kilidi, 22 modelin deneysel sonuçları, tahminler, grafikler ve notebook çıktıları yer almaktadır.

Yeni bir uçtan uca çalışma için ham veri, ara dosyalar ve eğitilmiş modellerin yeniden üretilmesi veya özgün Drive ortamından sağlanması gerekir. Yerel kurulumun tam tekrarlanabilirliği doğrulanmamıştır.

### Veri seti atfı

Iman Sharafaldin, Arash Habibi Lashkari ve Ali A. Ghorbani, *Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization*, ICISSP, 2018. [CICIDS2017 resmî sayfası](https://www.unb.ca/cic/datasets/ids-2017.html).
