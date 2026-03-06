# Backend Assessment

## Overview
This data pipeline retrieves mock customer data from a Flask API and ingests it into a PostgreSQL database using a FastAPI service and `dlt`.

## Run Instructions

1. **Start all services:**
   ```bash
   docker-compose up -d --build
   ```

2. **Wait a few seconds** for the database to initialize and the services to start.

3. **Test the Flask Mock Server Data Endpoint:**
   ```bash
   curl "http://localhost:5000/api/customers?page=1&limit=5"
   ```

4. **Trigger Data Ingestion (FastAPI Pipeline):**
   ```bash
   curl -X POST http://localhost:8000/api/ingest
   ```

5. **Retrieve Ingested Data from Database:**
   ```bash
   curl "http://localhost:8000/api/customers?page=1&limit=5"
   ```

6. **Retrieve a Single Customer from Database:**
   ```bash
   curl "http://localhost:8000/api/customers/CUST-001"
   ```

## Services
- `postgres`: Port 5432
- `mock-server` (Flask): Port 5000
- `pipeline-service` (FastAPI): Port 8000
