# مكتبة nzgeom للغة APL

مكتبة nzgeom للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nzgeom`.

## التثبيت

```
عمار مكتبة تحميل nzgeom
```

أو من داخل مشروعك:

```apl
استورد nzgeom
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nzgeom`، فلازم تكون متسطبة:

```
pip install nzgeom
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 5، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نزجيوم_ريجيونس_NZ_ريجيونس` | `nzgeom.regions.NZRegions` | دالة |
| `نزجيوم_ريجيونس_NZ_ريجيونس_جلب_ريجيون_بوليجون` | `nzgeom.regions.NZRegions.get_region_polygon` | دالة |
| `نزجيوم_ريجيونس_NZ_ريجيونس_جلب_ريجيون_جيوداتافرام` | `nzgeom.regions.NZRegions.get_region_geodataframe` | دالة |
| `نزجيوم_ريجيونس_NZ_ريجيونس_قائمة_ريجيونس` | `nzgeom.regions.NZRegions.list_regions` | دالة |
| `نزجيوم_كوستلينيس_جلب_NZ_كوستلينيس` | `nzgeom.coastlines.get_NZ_coastlines` | دالة |
| `نزجيوم_كوستلينيس_لاتلون` | `nzgeom.coastlines.LATLON` | ثابت |
