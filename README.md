# Petshop API

REST API for a marketplace with seller and buyer roles: products, orders with items, JWT authentication and an AI assistant (Ollama, function calling). Built with Django REST Framework.

## Features

- Custom user model with roles (buyer / seller)
- JWT authentication (access and refresh tokens)
- Products: only sellers can create them, only the owner can edit or delete
- Orders with items: the price is copied from the product at order time, stock is checked and decreased atomically
- Buyers see only their own orders
- AI assistant: answers questions about orders and product stock by calling the API on behalf of the current user

## Stack

Python, Django, Django REST Framework, PostgreSQL, JWT (simplejwt), Docker, Ollama (llama3.1:8b)

## How to run

1. Copy the example environment file and fill in the values:

```
cp .env.example .env
```

On Windows PowerShell: `copy .env.example .env`. Set `SECRET_KEY` and the PostgreSQL credentials (`POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`).

2. Start the project:

```
docker compose up --build
```

The API is available at http://127.0.0.1:8000/api/.

3. Create a user for testing:

```
docker compose exec web python manage.py createsuperuser
```

4. Get a token at `POST /api/token/`, then send it in the `Authorization: Bearer <access>` header.

## AI assistant

The assistant needs [Ollama](https://ollama.com) running on the host machine with the model pulled:

```
ollama pull llama3.1:8b
```

The container reaches it at `host.docker.internal:11434`. Without Ollama the rest of the API works as usual.

```
POST /api/assistant/
Authorization: Bearer <access>
Content-Type: application/json

{"message": "What is in order 1?"}
```

The model can call two tools: `get_order_detail` (order contents) and `check_inventory` (product price and stock). Tools call the API with the caller's own token, so a user cannot see other users' orders.

## Endpoints

- `POST /api/token/`, `POST /api/token/refresh/`
- `/api/products/`
- `/api/orders/`
- `POST /api/assistant/`

## Tests

```
docker compose exec web python manage.py test
```

## Notes

- Stock is not locked during checkout, so two simultaneous orders for the last items could both succeed.