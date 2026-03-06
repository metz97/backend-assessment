import os
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import engine, get_db, Base
from models.customer import Customer
import dlt

# Ensure tables exist
Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/api/ingest")
def ingest_data(db: Session = Depends(get_db)):
    try:
        from services.ingestion import customer_source

        database_url = os.environ.get("DATABASE_URL", "postgresql://postgres:password@localhost:5432/customer_db")


        pipeline = dlt.pipeline(
            pipeline_name="customer_pipeline",
            destination=dlt.destinations.postgres(database_url),
            dataset_name="public"
        )

        pipeline.run(customer_source())

        records_processed = db.query(Customer).count()

        return {"status": "success", "records_processed": records_processed}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customers")
def get_customers(page: int = Query(1, ge=1), limit: int = Query(10, ge=1, le=100), db: Session = Depends(get_db)):
    skip = (page - 1) * limit
    customers = db.query(Customer).offset(skip).limit(limit).all()
    total = db.query(Customer).count()
    return {
        "data": customers,
        "total": total,
        "page": page,
        "limit": limit
    }

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer
