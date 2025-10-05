from fastapi import Depends,FastAPI;
from model import Product
from database import SessionLocal, engine
import  database_models 
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

database_models.Base.metadata.create_all(bind=engine)
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
)



products = [
    Product(id=1, name="Laptop", description="A high-end laptop", price=1500.00, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=800.00, quantity=25),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=200.00, quantity=50),
    Product(id=4, name="Monitor", description="4K UHD Monitor", price=400.00, quantity=15),
    Product(id=5, name="Keyboard", description="Mechanical keyboard", price=100.00, quantity=30),
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# def init_db():
#     db = SessionLocal()
#     for product in products:
#         db.add(database_models.Product(**product.model_dump()))

#     db.commit()

# init_db()

@app.get("/products/")
async def read_root(db:Session =Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{product_id}")
def read_product(product_id: int,db:Session =Depends(get_db)):
    db_product= db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}
@app.post("/products/")
async def create_product(product: Product, db:Session =Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product,db:Session =Depends(get_db)):
    db_product= db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.description = updated_product.description
        db_product.price = updated_product.price
        db_product.quantity = updated_product.quantity
        db.commit()
        return db_product
    return {"error": "Product not found"}
@app.delete("/products/{product_id}")
def delete_product(product_id: int,db:Session =Depends(get_db)):
    db_product= db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"error": "Product not found"}
