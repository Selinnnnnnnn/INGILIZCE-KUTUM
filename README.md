### INGILIZCE-KUTUM
İngilizce kelimeleri kısa testlerle çalışabileceğin ve zorlandığın kelimeleri tekrar kutunda biriktirebileceğin çevrimdışı bir Python uygulaması.
Programın amacı, İngilizce kelimeleri farklı soru türleriyle çalışmak ve zorlandığın kelimeleri sonraki çalışman için saklamak. En önemli özelliği de şu: Bir kelimeyi yanlış bildiğinde tekrar kutuna giriyor, daha sonra kendi başına doğru bildiğinde kutudan çıkıyor.
Uygulama, örnek cümleleriyle birlikte 29 kelime içerir. Kendi kelimelerinizi ekleyerek sözlüğü genişletebilirsiniz.

## Kullanım

Python 3.8 veya üzeri gerekir. Uygulama yalnızca Python standart kütüphanesini kullanır.

1. Depoyu indirin veya klonlayın.
2. Terminali [main.py](main.py) dosyasının bulunduğu klasörde açın.
3. İşletim sisteminize uygun komutu çalıştırın.

**Windows**

```powershell
py -3 main.py
```

**macOS ve Linux**

```bash
python3 main.py
```

İlk tur için menüden **6. Yazarak hatırla** seçeneğini seçin. Her turda en fazla 10 farklı kelime sorulur.

## Menü

| Seçim | İşlev |
| --- | --- |
| 1 · İngilizce → Türkçe | İngilizce kelimenin Türkçe karşılığını dört şık arasından seçin. |
| 2 · Türkçe → İngilizce | Verilen Türkçe anlama karşılık gelen İngilizce kelimeyi seçin. |
| 3 · Cümlede bul | Örnek cümledeki boşluğu tamamlayan kelimeyi seçin. |
| 4 · Tekrar kutum | Tekrar kutunuzdaki kelimeleri İngilizce → Türkçe sorularıyla çalışın. |
| 5 · Kelime ekle | İngilizce kelimeyi, Türkçe karşılığını ve kaynak bağlantısını kaydedin. İsterseniz bir örnek cümle ekleyin. |
| 6 · Yazarak hatırla | İngilizce kelimenin Türkçe karşılığını klavyeyle yazın. |
| 0 · Çıkış | Uygulamayı kapatın. |

## Örnek alıştırma

```text
suggest Türkçede ne demek?
Cevabın (? ipucu, 0 bilmiyorum, /menü dön): ÖNERMEK…
Kendi başına doğru. suggest = tavsiye etmek
Kaynak: https://en.wiktionary.org/wiki/suggest
```

Bu kartta hem **önermek** hem de **tavsiye etmek** kayıtlıdır. Yazılı test, kayıtlı karşılıklardan herhangi birini kabul eder. Büyük harfler, fazladan boşluklar ve sondaki noktalama işaretleri bu örnekte sonucu etkilemez.

Soru sırasında `?` ilk harfi ve karakter sayısını gösterir. `0` soruyu “Bilmiyorum” olarak geçer. `/menü` turu bitirir. Tekrar kutusu her cevaptan sonra kaydedildiği için turdan erken ayrıldığınızda da güncel kalır.

## Kendi kelimenizi ekleme

**5. Kelime ekle** seçeneğinde birden fazla Türkçe karşılığı noktalı virgülle ayırabilirsiniz. Örneğin `rescue` için `kurtarmak; kurtuluşa kavuşturmak` girilebilir. Kaynak olarak sözlük maddesinin bağlantısını ekleyin. Cümlede bul modunda kullanmak için kelimenin yerine bir kez üç alt çizgi yazın: `Firefighters helped ___ the cat.`

## Kayıt dosyaları

Kayıtlar `main.py` ile aynı klasörde tutulur. İlk çalıştırmada yalnızca `main.py` yeterlidir.

| Dosya | İçerik |
| --- | --- |
| `kelimelerim.json` | Eklediğiniz kelimeler, kabul edilen anlamlar, örnek cümleler ve kaynaklar |
| `yanlislar.json` | Tekrar kutunuzdaki kelimeler |
| `vikisozluk.json` | Varsa önceki sürümlerden aktarılan çevrimdışı sözlük |

Uygulama bir kayıt dosyasını düzeltirken özgün dosyayı '.bak' uzantısıyla yedekler. Okunabilir bir dosyada geçersiz kartlar varsa sağlam kartları yükler.


