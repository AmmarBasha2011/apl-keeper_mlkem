Last updated: 2026-12-06

# مكتبة keeper_mlkem للغة APL

مكتبة mlkem للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mlkem`.

## التثبيت

```
عمار مكتبة تحميل keeper_mlkem
```

أو من داخل مشروعك:

```apl
استورد mlkem
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mlkem`، فلازم تكون متسطبة:

```
pip install keeper-mlkem
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ملكيم_فاستماث_أضف_بولي` | `mlkem.fastmath.add_poly` | دالة |
| `ملكيم_فاستماث_أضف_ماتريكس` | `mlkem.fastmath.add_matrix` | دالة |
| `ملكيم_فاستماث_بيت_ديكود_بولي` | `mlkem.fastmath.byte_decode_poly` | دالة |
| `ملكيم_فاستماث_بيت_ديكود_ماتريكس` | `mlkem.fastmath.byte_decode_matrix` | دالة |
| `ملكيم_فاستماث_بيت_ينكود_بولي` | `mlkem.fastmath.byte_encode_poly` | دالة |
| `ملكيم_فاستماث_بيت_ينكود_ماتريكس` | `mlkem.fastmath.byte_encode_matrix` | دالة |
| `ملكيم_فاستماث_ديكومبريس_بولي` | `mlkem.fastmath.decompress_poly` | دالة |
| `ملكيم_فاستماث_ديكومبريس_ماتريكس` | `mlkem.fastmath.decompress_matrix` | دالة |
| `ملكيم_فاستماث_سوب_بولي` | `mlkem.fastmath.sub_poly` | دالة |
| `ملكيم_فاستماث_طبّق_نت_ماتريكس` | `mlkem.fastmath.map_ntt_matrix` | دالة |
| `ملكيم_فاستماث_طبّق_نت_ينف_ماتريكس` | `mlkem.fastmath.map_ntt_inv_matrix` | دالة |
| `ملكيم_فاستماث_عينة_بولي_كبد` | `mlkem.fastmath.sample_poly_cbd` | دالة |
| `ملكيم_فاستماث_عينة_نت` | `mlkem.fastmath.sample_ntt` | دالة |
| `ملكيم_فاستماث_كومبريس_بولي` | `mlkem.fastmath.compress_poly` | دالة |
| `ملكيم_فاستماث_كومبريس_ماتريكس` | `mlkem.fastmath.compress_matrix` | دالة |
| `ملكيم_فاستماث_مول_ماتريكس` | `mlkem.fastmath.mul_matrix` | دالة |
| `ملكيم_فاستماث_نت_ينف` | `mlkem.fastmath.ntt_inv` | دالة |
| `ملكيم_ملكيم_كور_MLKEM_باراميتير_ضبط` | `mlkem.mlkem_core.MLKEMParameterSet` | دالة |
| `ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون` | `mlkem.mlkem_core.MLKEMImplementation` | دالة |
| `ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون_ديكريبت` | `mlkem.mlkem_core.MLKEMImplementation.decrypt` | دالة |
| `ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون_مفتاح_جين` | `mlkem.mlkem_core.MLKEMImplementation.key_gen` | دالة |
| `ملكيم_ملكيم_كور_MLKEM_يمبليمينتاتيون_ينكريبت` | `mlkem.mlkem_core.MLKEMImplementation.encrypt` | دالة |
| `ملكيم_ملكيم_كور_ML_KEM` | `mlkem.mlkem_core.ML_KEM` | دالة |
| `ملكيم_ملكيم_كور_ML_KEM_ديكابس` | `mlkem.mlkem_core.ML_KEM.decaps` | دالة |
| `ملكيم_ملكيم_كور_ML_KEM_مفتاح_جين` | `mlkem.mlkem_core.ML_KEM.key_gen` | دالة |
| `ملكيم_ملكيم_كور_ML_KEM_ينكابس` | `mlkem.mlkem_core.ML_KEM.encaps` | دالة |
| `ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس` | `mlkem.mlkem_core.CryptographicHashFunctions` | دالة |
| `ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_برف` | `mlkem.mlkem_core.CryptographicHashFunctions.prf` | دالة |
| `ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_هاش_ج` | `mlkem.mlkem_core.CryptographicHashFunctions.hash_g` | دالة |
| `ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_هاش_ج_2` | `mlkem.mlkem_core.CryptographicHashFunctions.hash_j` | دالة |
| `ملكيم_ملكيم_كور_كريبتوجرافيك_هاش_فونكتيونس_هاش_ه` | `mlkem.mlkem_core.CryptographicHashFunctions.hash_h` | دالة |
