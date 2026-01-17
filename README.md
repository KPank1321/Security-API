# 🔐 Security API (FastAPI)

A production-ready backend API template built with **FastAPI**, focusing on advanced security patterns, request orchestration, and comprehensive auditing. 

This project demonstrates a professional approach to protecting RESTful services using a modular middleware-based architecture.

---

## 🧠 Architectural Overview

The system uses a sequential middleware chain to validate every incoming request before it reaches the business logic. This ensures that security, rate limiting, and auditing are handled globally and consistently.



### Request Lifecycle:
1. **Audit (Start):** Capture entry timestamp and client metadata.
2. **Authentication:** Validate `X-API-Key` and assign a Security Context (Admin/User/Anonymous).
3. **Rate Limiting:** Check quotas based on the assigned role.
4. **Execution:** Process business logic (e.g., Bookings).
5. **Audit (End):** Record status code, response time, and final result.

---

## 🚀 Key Features

- **Multi-Role Authentication:** Dynamic role identification via API headers.
- **Smart Rate Limiting:** Role-based throttling with standard `Retry-After` headers.
- **Security Auditing:** Persistent logging of every request, including failed attempts (401, 403, 429).
- **Clean Architecture:** Modular structure (Core, Services, DB, Middleware) for high scalability.
- **Self-Documenting:** Fully integrated Swagger UI and ReDoc.

---

## 🛠️ Tech Stack

- **Framework:** FastAPI / Python 3.11+
- **Asgi Server:** Uvicorn
- **ORM:** SQLAlchemy + Alembic (Migrations)
- **Database:** SQLite (Easily swappable to PostgreSQL)
- **Security:** Starlette Middleware, Pydantic (Data Validation)

---

## 🚦 Security Policies

The API enforces strict limits to prevent abuse and ensure stability:

| Role | Access Level | Rate Limit | Compliance |
| :--- | :--- | :--- | :--- |
| **Admin** | Full Access | High Burst | Full Audit |
| **User** | Standard | Medium Burst | Full Audit |
| **Anonymous**| Restricted | Low (Safety) | IP-based Audit |

---

## 📂 Project Structure

```text
app/
├── api/          # Route handlers (End points)
├── core/         # Security logic, rate limiters, global config
├── db/           # Models, session management, migrations
├── middleware/   # Custom logic (Audit, Security, Throttling)
├── services/     # Business logic layer
├── schemas/      # Pydantic data models
└── main.py       # Application entry point

▶️ Installation & Setup
1. Clone the repository

git clone [https://github.com/KPank1321/security-api.git](https://github.com/KPank1321/security-api.git)
cd security-api

2. Setup Environment

python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or 
.venv\Scripts\activate     # Windows

3. Install Dependencies

pip install -r requirements.txt

4. Run Application

uvicorn app.main:app --reload

📖 API Documentation

Once the server is running, explore the API interactively:

    Swagger UI: http://127.0.0.1:8000/docs

    ReDoc: http://127.0.0.1:8000/redoc

🔮 Future Roadmap (Scaling to Production)

    [ ] Transition to Redis for distributed rate limiting.

    [ ] Implement JWT + OAuth2 for user-session management.

    [ ] Add Prometheus/Grafana integration for real-time security monitoring.

    [ ] Add full Pytest coverage for security middlewares.

👨‍💻 Contact

Kyrylo Pankratov LinkedIn: linkedin.com/in/kyrylo-pankratov

Email: k.pankratov.fi@gmail.com

Disclaimer: This is a portfolio project demonstrating backend security patterns. Not intended for direct production deployment without further configuration.