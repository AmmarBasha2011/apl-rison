Last updated: 2026-12-12

# مكتبة rison للغة APL

مكتبة rison للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rison`.

## التثبيت

```
عمار مكتبة تحميل rison
```

أو من داخل مشروعك:

```apl
استورد rison
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rison`، فلازم تكون متسطبة:

```
pip install rison
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 28، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريسون_ديكودير_بارسير` | `rison.decoder.Parser` | دالة |
| `ريسون_ديكودير_بارسير_استثناء` | `rison.decoder.ParserException` | دالة |
| `ريسون_ديكودير_بارسير_اقرأ_قيمة` | `rison.decoder.Parser.read_value` | دالة |
| `ريسون_ديكودير_بارسير_التالي` | `rison.decoder.Parser.next` | دالة |
| `ريسون_ديكودير_بارسير_بارس` | `rison.decoder.Parser.parse` | دالة |
| `ريسون_ديكودير_بارسير_بارس_اري` | `rison.decoder.Parser.parse_array` | دالة |
| `ريسون_ديكودير_بارسير_بارس_افتح_بارين` | `rison.decoder.Parser.parse_open_paren` | دالة |
| `ريسون_ديكودير_بارسير_بارس_بانج` | `rison.decoder.Parser.parse_bang` | دالة |
| `ريسون_ديكودير_بارسير_بارس_رقم` | `rison.decoder.Parser.parse_number` | دالة |
| `ريسون_ديكودير_بارسير_بارس_سينجل_كوت` | `rison.decoder.Parser.parse_single_quote` | دالة |
| `ريسون_ديكودير_لودس` | `rison.decoder.loads` | دالة |
| `ريسون_ليكسيرس_A_ريسون_ليكسير` | `rison.lexers.ARisonLexer` | دالة |
| `ريسون_ليكسيرس_O_ريسون_ليكسير` | `rison.lexers.ORisonLexer` | دالة |
| `ريسون_ليكسيرس_ريسون_ليكسير` | `rison.lexers.RisonLexer` | دالة |
| `ريسون_وتيلس_كوت` | `rison.utils.quote` | دالة |
| `ريسون_ينكودير_دومبس` | `rison.encoder.dumps` | دالة |
| `ريسون_ينكودير_ينكود_اري` | `rison.encoder.encode_array` | دالة |
| `ريسون_ينكودير_ينكود_وبجيكت` | `rison.encoder.encode_object` | دالة |
| `ريسون_ينكودير_ينكود_وري` | `rison.encoder.encode_uri` | دالة |
| `ريسون_ينكودير_ينكودير` | `rison.encoder.Encoder` | دالة |
| `ريسون_ينكودير_ينكودير_رقم` | `rison.encoder.Encoder.number` | دالة |
| `ريسون_ينكودير_ينكودير_قائمة` | `rison.encoder.Encoder.list` | دالة |
| `ريسون_ينكودير_ينكودير_قاموس` | `rison.encoder.Encoder.dict` | دالة |
| `ريسون_ينكودير_ينكودير_لاشيء` | `rison.encoder.Encoder.none` | دالة |
| `ريسون_ينكودير_ينكودير_منطقي` | `rison.encoder.Encoder.bool` | دالة |
| `ريسون_ينكودير_ينكودير_نص` | `rison.encoder.Encoder.string` | دالة |
| `ريسون_ينكودير_ينكودير_ينكود` | `rison.encoder.Encoder.encode` | دالة |
| `ريسون_ينكودير_ينكودير_ينكودير` | `rison.encoder.Encoder.encoder` | دالة |
| `ريسون_ديكودير_وهيتيسباك` | `rison.decoder.WHITESPACE` | ثابت |
| `ريسون_كونستانتس_IDRX` | `rison.constants.IDRX` | ثابت |
| `ريسون_كونستانتس_NOT_يدتشار` | `rison.constants.NOT_IDCHAR` | ثابت |
| `ريسون_كونستانتس_NOT_يدستارت` | `rison.constants.NOT_IDSTART` | ثابت |
| `ريسون_كونستانتس_وهيتيسباك` | `rison.constants.WHITESPACE` | ثابت |
| `ريسون_كونستانتس_يدتشار_بونكتواتيون` | `rison.constants.IDCHAR_PUNCTUATION` | ثابت |
