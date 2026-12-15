
# Amaliy 2 — GitFlow va CI/CD loyihasi

## Loyiha haqida

Ushbu loyiha Git versiya boshqaruv tizimi, GitFlow branch strategiyasi va GitHub Actions yordamida CI/CD jarayonlarini amalda o‘rganish uchun ishlab chiqilgan.

Loyiha kichik kutubxona boshqaruv dasturidan iborat.

## Loyihaning maqsadi

- Git branch strategiyasini o‘rganish.
- GitFlow asosida ishlash.
- Commit xabarlarini standartlashtirish.
- Python dasturini avtomatik testlash.
- GitHub Actions orqali CI/CD jarayonini tashkil qilish.

## Texnologiyalar

- Python 3.14
- Git
- GitHub
- GitHub Actions
- unittest

## Branch tuzilishi

- main — asosiy barqaror branch.
- develop — ishlab chiqish branchi.
- feature/book-search — kitob qidirish funksiyasi.

## Dastur imkoniyatlari

1. Kitoblar ro‘yxatini chiqarish.
2. Kitobni band qilish.
3. Kitobni qaytarish.
4. Kitob nomi bo‘yicha qidirish.
5. Muallif bo‘yicha qidirish.

## Testlash

Testlarni ishga tushirish:

```bash
py -m unittest discover -s tests -v
```

Dastur tekshiruvi:

```bash
py src/app.py --test
```

## CI/CD

GitHub Actions quyidagi tekshiruvlarni avtomatik bajaradi:

- Python kodini kompilyatsiya qilish.
- Unit testlarni bajarish.
- Dastur ishlashini tekshirish.
- Commit xabarlarini tekshirish.

## Xulosa

Ushbu loyiha orqali GitFlow branch strategiyasi, GitHub bilan ishlash, Python dasturini testlash va CI/CD jarayonlarini amalda qo‘llash o‘rganildi.
