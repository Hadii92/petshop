# Petshop API

REST API for a marketplace with seller and buyer roles: products, orders with items, and JWT authentication. Built with Django REST Framework.

## Features

- Custom user model with roles (buyer / seller)
- JWT authentication (access and refresh tokens)
- Products: only sellers can create them, only the owner can edit or delete
- Orders with items: the price is copied from the product at order time, stock is checked and decreased atomically
- Buyers see only their own orders

## Stack

Python, Django, Django REST Framework, PostgreSQL, JWT (simplejwt), Docker, docker-compose

## How to run

```
docker compose up --build
```

The API is available at http://127.0.0.1:8000/api/. To create a user for testing:

```
docker compose exec web python manage.py createsuperuser
```

Get a token at `POST /api/token/`, then send it in the `Authorization: Bearer <access>` header.

## Endpoints

- `POST /api/token/`, `POST /api/token/refresh/`
- `/api/products/`
- `/api/orders/`

## Tests

```
python manage.py test
```