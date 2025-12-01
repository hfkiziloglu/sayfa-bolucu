# Sayfa Bölücü

A4 boyutunda kelime kartları oluşturmak için özelleştirilebilir satır ve sütun sayısına göre grid'lere bölen PDF oluşturucu. Bir yüzüne yabancı dil, diğer yüzüne Türkçe karşılığını yazarak etkili kelime çalışması yapabilirsiniz.

## Örnek Çıktı

![4x5 Grid Örneği](cikti_ornekleri/4x5.jpg)

*4 sütun x 5 satır grid örneği - 20 kelime kartı*

## Özellikler

- Özelleştirilebilir satır ve sütun sayısı
- A4 sayfa formatında PDF çıktısı
- Temiz ve minimal grid çizgileri
- Kelime kartları oluşturmak için idealdir

## Kurulum

Python 3.x yüklü olmalıdır. Gerekli kütüphaneyi yüklemek için:

```bash
pip install reportlab
```

veya

```bash
pip install -r requirements.txt
```

## Kullanım

1. `sayfa-bolucu.py` dosyasını indirin
2. Dosyayı bir metin editörü ile açın
3. **27. ve 28. satırlarda** `rows` (satır) ve `cols` (sütun) değerlerini istediğiniz gibi değiştirin:

```python
# rows ve cols değerlerini belirleyin
rows = 5  # Satır sayısı
cols = 4  # Sütun sayısı
```

4. Scripti çalıştırın:

```bash
python sayfa-bolucu.py
```

5. PDF dosyanız `{cols}x{rows}.pdf` formatında oluşturulacaktır.

## Örnek Grid Boyutları

İhtiyacınıza göre farklı kart boyutları:

- **3x3 grid**: `rows = 3`, `cols = 3` → 9 kelime kartı (büyük kartlar)
- **4x5 grid**: `rows = 5`, `cols = 4` → 20 kelime kartı (orta boy)
- **5x7 grid**: `rows = 7`, `cols = 5` → 35 kelime kartı (standart)
- **6x8 grid**: `rows = 8`, `cols = 6` → 48 kelime kartı (küçük kartlar)

## Lisans

MIT
