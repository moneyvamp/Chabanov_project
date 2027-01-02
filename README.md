# Chabanov_project

Командный канбан-проект: ядро и сервер авторизации на OAuth 2.1. Вход через Яндекс ID и GitHub, токены в формате JWT.


## Стек

 - Python 3.12
 - Django 6.1
 - Django REST Framework 3.18
 - SQLite (для разработки)

## Установка и запуск

```bash
git clone https://github.com/moneyvamp/Chabanov_project.git
cd Chabanov_project

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

cp .env.example .env   # заполнить SECRET_KEY и ADMIN_PASSWORD

python manage.py migrate
python manage.py runserver
```
 - Админка: http://localhost:8000/admin/
 - Администратор создается миграцией `accounts.0002_seed_admin` (логин и пароль находятся в .env); своего суперпользователя можно добавить через `python manage.py createsuperuser`.

## Переменные окружения

Задаются в файле .env (в репозиторий не попадает, см. .env.example):

| Переменная           | Назначение                                                           |
|----------------------|----------------------------------------------------------------------|
| `SECRET_KEY`         | Секретный ключ Django (подпись сессий и т.п.)                        |
| `ADMIN_PASSWORD`     | Пароль администратора, создаваемого миграцией `0002_seed_admin`      |
| `GITHUB_TOKEN`       | Токен GitHub (пригодится для интеграции с GitHub IdP)                |
| `AUTH_SERVER_ISSUER` | Базовый URL сервера авторизации; по умолчанию `http://localhost:8000`|

## Roadmap

### Ядро (канбан)
- [x] Модели: проект, участники, доски, колонки, метки, карточки, комментарии, вложения
- [x] Миграции и админка
- [x] REST API (DRF): `/api/...`

### Сервер авторизации
- [x] Модели: User (AUT-02), OAuthClient (AUT-01), SigningKey (AUT-03), RefreshSession (AUT-04)
- [x] Ограничения целостности на уровне БД (CheckConstraint, частичный UniqueConstraint)
- [x] Миграции, админка, сид-миграция администратора
- [x] Метаданные сервера авторизации: `/.well-known/oauth-authorization-server` (AUT-06)
- [x] JWKS: `/oauth2/jwks` (AUT-07)
- [x] Генерация и ротация ключей подписи (команда `generate_signing_key`)
- [ ] Получение активного ключа подписи (AUT-03.1) — в работе
- [ ] Управление клиентами: создание, список, чтение, изменение, перевыпуск секрета (AUT-08…12)
- [ ] Хранилище состояний (Redis) и данные для процесса входа (AUT-05)
- [ ] Выдача токенов: `/oauth2/token` — общая часть и ветки authorization_code, refresh_token, token-exchange, device_code (AUT-27…31)
- [ ] Authorization code flow: `/oauth2/authorize`, вход через Яндекс ID и GitHub (AUT-20…24)
- [ ] Device flow: `/oauth2/device/authorize`, страница подтверждения (AUT-25, AUT-26)
- [ ] Профили пользователей: `/users/me`, `/users/{user_id}`, users/me/logout (AUT-13…15)
- [ ] Создание пользователя при первом входе (AUT-16)
- [ ] Администрирование пользователей: список, чтение, изменение (AUT-17…19)
- [ ] Тесты, README, финальная проверка сценариев
