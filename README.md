# inventory-management-api


# 📦 Inventory Management API

## 📖 Project Overview

The Inventory Management API is a RESTful backend application
designed to efficiently manage products and inventory operations.

Built using Python, FastAPI, MySQL, and SQLAlchemy, the application
provides product management, stock tracking, search, filtering,
sorting, and pagination.

The project uses Docker and Docker Compose for containerization,
providing a consistent and portable development environment.

## 🚀 Features

- Create, Read, Update, and Delete Products
- Add and Remove Product Stock
- Product Search by Name and Category
- Category-Based Filtering
- Product Sorting
- Pagination
- Low Stock Management
- Input Validation using Pydantic
- RESTful API Architecture
- Interactive Swagger API Documentation
- MySQL Database Integration
- Docker Containerization
- Persistent Database Storage
- Health Check Endpoint
- Error Handling

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| FastAPI | Backend Framework |
| MySQL | Relational Database |
| SQLAlchemy | Object Relational Mapping |
| Pydantic | Data Validation |
| Uvicorn | ASGI Server |
| Docker | Containerization |
| Docker Compose | Multi-Container Management |
| Swagger UI | API Documentation |
| Git | Version Control |
| GitHub | Source Code Management |
| VS Code | Development Environment |

## 📂 Project Structure

```text
inventory-management-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routes/
│       ├── __init__.py
│       └── products.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── .dockerignore
└── README.md
```

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Client / Swagger UI] --> B[FastAPI REST API]
    B --> C[Product Routes]
    C --> D[Pydantic Validation]
    C --> E[SQLAlchemy ORM]
    E --> F[(MySQL Database)]
    F --> G[Docker Persistent Volume]
```

## ⚙️ Prerequisites

Make sure the following tools are installed:

- Git
- Docker Desktop
- Docker Compose
- MySQL Workbench (Optional)
- Python 3.12 (For local development)

## 📥 Clone the Repository

```bash
git clone https://github.com/Ashu0023-debug/inventory-management-api.git
```

Navigate to the project directory:

```bash
cd inventory-management-api
```

## 🔐 Environment Configuration

Create a local environment file:

```bash
cp .env.example .env
```

Configure the database credentials in the `.env` file.

Never commit actual database credentials to GitHub.

## 🐳 Run the Application Using Docker

Build and start the containers:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

## 🌐 Application URLs

| Service | URL |
|---------|-----|
| FastAPI Application | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/health |

## 🗄️ MySQL Database Configuration

| Configuration | Value |
|---------------|-------|
| Database | inventory_db |
| Host | localhost |
| External Port | 3307 |
| Internal Port | 3306 |
| Username | Configured MySQL User |
| Password | Configured Environment Password |

The MySQL database can be accessed using MySQL Workbench.

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home Endpoint |
| GET | /health | Health Check |
| POST | /products/ | Create Product |
| GET | /products/ | Get All Products |
| GET | /products/search | Search Products |
| GET | /products/low-stock | Get Low Stock Products |
| GET | /products/{product_id} | Get Product by ID |
| PUT | /products/{product_id} | Update Product |
| PATCH | /products/{product_id}/add-stock | Add Stock |
| PATCH | /products/{product_id}/remove-stock | Remove Stock |
| DELETE | /products/{product_id} | Delete Product |

## 📝 Sample API Request

### Create Product

POST /products/

```json
{
    "name": "Laptop",
    "category": "Electronics",
    "price": 45000,
    "stock": 10
}
```

### Sample Response

```json
{
    "id": 1,
    "name": "Laptop",
    "category": "Electronics",
    "price": 45000,
    "stock": 10
}
```

### Add Product Stock

PATCH /products/1/add-stock

```json
{
    "quantity": 15
}
```

### Remove Product Stock

PATCH /products/1/remove-stock

```json
{
    "quantity": 5
}
```

### Search Products

```text
GET /products/search?keyword=Laptop
```

### Filtering, Sorting and Pagination

```text
GET /products/?category=Electronics&sort_by=price&order=asc&page=1&size=10
```

## 📊 HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Successful Request |
| 201 | Product Created |
| 400 | Bad Request |
| 404 | Product Not Found |
| 422 | Validation Error |
| 500 | Internal Server Error |

## 🧪 API Testing

The API can be tested using:

- Swagger UI
- Postman
- MySQL Workbench for database verification

## 🔒 Security and Best Practices

- Environment-based database configuration
- Sensitive credentials excluded using .gitignore
- Request validation using Pydantic
- SQLAlchemy ORM for database operations
- Docker-based application isolation
- Persistent MySQL database storage
- Structured API error handling

## 🔄 DevOps Implementation

Current implementation:

- Git and GitHub Version Control
- Docker Image Creation
- Docker Compose Configuration
- Container Networking
- Persistent Database Volumes
- Application Logging
- Health Check Endpoint

## 🎯 Future Enhancements

- Automated Testing using Pytest
- Jenkins CI/CD Pipeline
- AWS EC2 Deployment
- AWS Elastic Container Registry (ECR)
- Kubernetes Container Orchestration
- AWS Elastic Kubernetes Service (EKS)
- Prometheus Monitoring
- Grafana Dashboards
- AWS CloudWatch
- JWT Authentication and Authorization
- Role-Based Access Control

## 👨‍💻 Author

**Ashish Manoj Patle**

- GitHub: https://github.com/Ashu0023-debug
- LinkedIn: https://www.linkedin.com/in/ashish-patle-750251250/

## 🤝 Contributions

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

## ⭐ Support

If you find this project useful, consider giving it a star
on GitHub.
