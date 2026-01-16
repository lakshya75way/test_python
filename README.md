- **Enterprise Architecture**: Built using a robust Service-Repository-Controller pattern with advanced Dependency Injection.
- **Advanced Authentication**: Secure Signup and Login flow featuring a Dual Token System (Access & Refresh JWTs).
- **Role-Based Access Control (RBAC)**: Fine-grained authorization logic to protect sensitive endpoints.
- **Production-Ready DB**: Managed via SQLModel and Alembic for type-safe database interactions and reliable migrations.
- **Modern Validation**: Leverages Pydantic V2 for high-performance data schemas and environment-based configuration.
- **Product Management**: Fully implemented CRUD operations with integrated permission checks.
- **Scalable Design**: Stateless architecture optimized for high-concurrency environments.

```text
app/
├── api/v1/            # API routing, controllers, and dependency injection
├── core/              # Global security, settings, and constants
├── db/                # Engine initialization and session management
├── models/            # SQLModel table definitions (Database Schemas)
├── repositories/      # Data access layer (CRUD operations)
├── services/          # Business logic layer
├── schemas/           # Pydantic models for request/response validation
└── main.py            # Fastapi application entry point
```

```env
PROJECT_NAME="test"
VERSION="1.0.0"
API_V1_STR="/api/v1"
DATABASE_URL="postgresql://user:password@localhost:5432/dbname"
SECRET_KEY="your-super-secret-key"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_MINUTES=10080
```

```bash
pip install -r requirements.txt
```

```bash
alembic upgrade head
```

```bash
uvicorn app.main:app --reload
```

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
