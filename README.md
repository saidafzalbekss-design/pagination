# 📚 Kutubxona — Django loyiha

## Lokal ishga tushirish

```bash
python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

cp .env.example .env
# .env faylini oching va SECRET_KEY, ALLOWED_HOSTS ni o'zgartiring

python manage.py migrate
python manage.py loaddata main/fixtures/initial_data.json
python manage.py createsuperuser
python manage.py runserver
```

## Deploy (VPS / Ubuntu server)

```bash
# 1. Paketlar
pip install -r requirements.txt

# 2. .env fayl
cp .env.example .env
nano .env
# DEBUG=False
# SECRET_KEY=uzun-random-kalit
# ALLOWED_HOSTS=sizning-domeningiz.com

# 3. Migratsiya va static fayllar
python manage.py migrate
python manage.py loaddata main/fixtures/initial_data.json
python manage.py collectstatic --noinput
python manage.py createsuperuser

# 4. Gunicorn bilan ishga tushirish
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

## Nginx konfiguratsiya (server uchun)

```nginx
server {
    listen 80;
    server_name sizning-domeningiz.com;

    location /static/ {
        alias /loyiha/yo'li/staticfiles/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Imkoniyatlar

- Pagination, Qidiruv, Filter, Sortlash
- PDF yuklab olish
- Unfold admin panel
- Whitenoise (static fayllar)
- Gunicorn (production server)
- python-dotenv (.env orqali sozlash)
