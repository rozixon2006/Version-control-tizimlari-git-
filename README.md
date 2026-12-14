# Amaliy 2 — GitFlow va CI/CD

## Maqsad
Git branch strategiyasi, commit sifati, pre-commit hook va GitHub Actions orqali avtomatik tekshiruvlarni namoyish qilish.

## Talablar
- Python 3.10 yoki undan yuqori
- Git
- (Ixtiyoriy) GitHub hisobi

## Windows PowerShell orqali ishga tushirish
Loyiha papkasida:
```powershell
git init
python -m src.app
python -m unittest discover -s tests -v
python src/app.py --test
```

Agar `python` buyrug‘i ishlamasa, `py` bilan sinab ko‘ring:
```powershell
py -m unittest discover -s tests -v
```

## Pre-commit hookni o‘rnatish
```powershell
python scripts/install_hook.py
```
Hook faqat mahalliy Git repository mavjud bo‘lgandan keyin o‘rnatiladi.

## CI/CD
`.github/workflows/ci.yml` GitHub repositoryga push yoki Pull Request yuborilganda Python sintaksisi va testlarni avtomatik tekshiradi. GitHub Actions natijasi repositorydagi Actions bo‘limida ko‘rinadi.

## GitFlow bo‘yicha tavsiya
- `main` — barqaror versiya
- `develop` — integratsiya branchi
- `feature/...` — alohida funksiyalar
- `fix/...` — xatolarni tuzatish

## Eslatma
Bu loyiha o‘quv namunasi. Pre-commit tekshiruvi maxfiy ma'lumotlarni to‘liq aniqlash kafolatini bermaydi; haqiqiy loyihalarda secret-scanning vositalaridan ham foydalaniladi.
