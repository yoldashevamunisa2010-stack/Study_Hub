# StudyHub

O‘qishni rejalashtirish va natijalarni kuzatish uchun Django platformasi.

## Imkoniyatlar

- Kurs va o‘quv materiallarini boshqarish
- Test yaratish va natijalarni ko‘rish
- Vazifalarni rejalashtirish va bajarilganini belgilash
- O‘qish faolligi statistikasi
- Umumiy chat
- O‘zbek tilidagi boshqaruv paneli (/admin/)

## O‘rnatish

Python 3.12+ talab qilinadi.

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Sayt: http://127.0.0.1:8000/  
Admin panel: http://127.0.0.1:8000/admin/

Admin akkauntini yaratishda username va parolni o‘zingiz belgilang.

## Sozlamalar

Loyiha DJANGO_SECRET_KEY, DJANGO_DEBUG va DJANGO_ALLOWED_HOSTS muhit o‘zgaruvchilarini qabul qiladi. .env.example namuna sifatida berilgan; .env faylingizni GitHub’ga yuklamang.

SQLite ma’lumotlar bazasi (db.sqlite3) va virtual muhit (.venv) .gitignore orqali Git’ga qo‘shilmaydi. Yangi muhitda python manage.py migrate bazani yaratadi.
