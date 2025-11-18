Flask Users REST API

This is a minimal Flask REST API that manages user data in memory.

Files:
- `app.py`: Flask app with GET/POST/PUT/DELETE endpoints.
- `requirements.txt`: Python dependencies.

Run locally (Windows PowerShell):

```powershell
python -m pip install -r requirements.txt
python app.py
```

The server listens on `http://0.0.0.0:5000`.

Endpoints:
- `GET /users` — list all users
- `GET /users/{id}` — get a user by id
- `POST /users` — create a user. JSON body: `{ "name": "Alice", "email": "a@b.com" }`
- `PUT /users/{id}` — update a user. JSON body can include `name` and/or `email`
- `DELETE /users/{id}` — delete a user

Example curl (create user):

```bash
curl -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com"}'
```

Example PowerShell using `Invoke-RestMethod` (create user):

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/users -ContentType "application/json" -Body (@{name="Bob";email="bob@example.com"} | ConvertTo-Json)
```

Notes:
- Data is stored in memory and will be lost when the process stops.
- This is for development/testing only. For production, use a persistent database and add validation/security.
