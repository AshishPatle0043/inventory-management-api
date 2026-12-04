from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi_pagination import add_pagination
from sqlalchemy import text

from app.database import Base, engine
from app import models
from app.routes import products

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Management API",
    description="Interactive Inventory and Stock Management System",
    version="1.0.0"
)

app.include_router(products.router)


@app.get("/", response_class=HTMLResponse, tags=["Dashboard"])
def home():

    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Inventory Management Dashboard</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: Arial, sans-serif;
            }

            body {
                background: #f1f5f9;
                color: #1e293b;
            }

            header {
                background: #172554;
                color: white;
                padding: 25px 8%;
            }

            header h1 {
                font-size: 28px;
                margin-bottom: 8px;
            }

            header p {
                color: #cbd5e1;
            }

            .container {
                max-width: 1100px;
                margin: 40px auto;
                padding: 0 20px;
            }

            .welcome {
                margin-bottom: 30px;
            }

            .welcome h2 {
                font-size: 25px;
                margin-bottom: 10px;
            }

            .cards {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 20px;
            }

            .card {
                background: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow: 0 3px 12px rgba(0,0,0,0.07);
            }

            .card h3 {
                margin-bottom: 12px;
                color: #172554;
            }

            .card p {
                color: #64748b;
                line-height: 1.5;
                margin-bottom: 18px;
            }

            button {
                background: #2563eb;
                border: none;
                color: white;
                padding: 11px 18px;
                border-radius: 7px;
                cursor: pointer;
                font-size: 14px;
            }

            button:hover {
                background: #1d4ed8;
            }

            .status {
                margin-top: 25px;
                padding: 20px;
                background: white;
                border-radius: 12px;
            }

            #result {
                margin-top: 12px;
                color: #475569;
                line-height: 1.6;
                overflow-wrap: anywhere;
            }

            footer {
                text-align: center;
                padding: 25px;
                color: #64748b;
            }
        </style>
    </head>

    <body>

        <header>
            <h1>Inventory Management System</h1>
            <p>Product and Stock Management Dashboard</p>
        </header>

        <div class="container">

            <div class="welcome">
                <h2>Welcome to Inventory Dashboard 👋</h2>
                <p>Manage your products, stock and API services from one place.</p>
            </div>

            <div class="cards">

                <div class="card">
                    <h3>📦 Product Management</h3>
                    <p>Create, view, update and delete inventory products.</p>
                    <button onclick="openAPI('/docs')">
                        Manage Products
                    </button>
                </div>

                <div class="card">
                    <h3>📊 API Documentation</h3>
                    <p>Explore and test all available REST API endpoints.</p>
                    <button onclick="openAPI('/docs')">
                        Open Swagger
                    </button>
                </div>

                <div class="card">
                    <h3>❤️ System Health</h3>
                    <p>Check whether the API and MySQL database are connected.</p>
                    <button onclick="checkHealth()">
                        Check Health
                    </button>
                </div>

                <div class="card">
                    <h3>📚 ReDoc Documentation</h3>
                    <p>View detailed API documentation in ReDoc.</p>
                    <button onclick="openAPI('/redoc')">
                        Open ReDoc
                    </button>
                </div>

            </div>

            <div class="status">
                <h3>System Status</h3>
                <p id="result">Click Check Health to check your system.</p>
            </div>

        </div>

        <footer>
            Inventory Management API | Powered by Python and FastAPI
        </footer>

        <script>
            function openAPI(path) {
                window.open(path, "_blank");
            }

            async function checkHealth() {
                const result = document.getElementById("result");
                result.innerText = "Checking system status...";

                try {
                    const response = await fetch("/health");
                    const data = await response.json();

                    result.innerText =
                        "API Status: " + data.api_status +
                        " | Database Status: " + data.database_status;
                } catch (error) {
                    result.innerText = "Unable to connect to health endpoint.";
                }
            }
        </script>

    </body>
    </html>
    """


@app.get("/health", tags=["Health"])
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "api_status": "Healthy",
            "database_status": "Connected"
        }

    except Exception:
        return {
            "api_status": "Running",
            "database_status": "Disconnected"
        }


add_pagination(app)