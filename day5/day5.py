#Categories --> Patch and delete methods
from re import search

from unittest import result

from fastapi import FastAPI, HTTPException, Response, status, Query
from opentelemetry.trace import Status
from pydantic import BaseModel,Field
from typing import Annotated,Literal
from itertools import count
app = FastAPI(title="E-Commerce API")

class ProductInput(BaseModel):
    """Product input"""
    name:str = Field(min_length=2,max_length=100)
    price:float = Field(gt=0)
    stock:int = Field(ge=0)

class Product(ProductInput):
    id:int
products:dict[int,Product] = {}
product_ids = count(1) #here we are using count object
@app.get("/")
def home():
    return {"message":"Welcome to E-Commerce API"}  
@app.get("/products")
def list_products(
    q:Annotated[str|None,Query(min_length=2,max_length=100)] = None,
    max_price:Annotated[float|None,Query(gt=0)] = None,
    in_stock:bool|None = None,
    sort:Literal["price_asc","price_desc"]|None = None,
    page:Annotated[int,Query(gt=1)] = 1,
    page_size:Annotated[int,Query(gt=1,le=10)] = 10,
):
    result = list(products.values())
    if q is not None:
        search_query = q.casefold()
        result = [
            product for product in result
            if search_query in product.name.casefold()
        ]
    if max_price is not None:
        result = [
            product for product in result
            if product.price <= max_price
        ]
    if in_stock is not None:
        result = [
            product for product in result
            if (product.stock > 0) == in_stock
        ]
    if sort is not None:
        result.sort(
            key=lambda product: product.price,
            reverse=sort == "price_desc"
        )
    start = (page - 1) * page_size #convertspage number into
    #python list index,eg page_size= 2,page1 starts at index 0,page2 starts at index 2,page3 starts at index 4
    return result[start:start + page_size]
@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id:int):
    product = products.get(product_id)
    if product is None:
        raise HTTPException(status_code=404,detail="Product not found")

    return product  

@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(data:ProductInput):
    product = Product(id=next(product_ids),**data.model_dump())
    products[product.id] = product
    return product
@app.put("/products/{product_id}",response_model=Product)
def replace_product(product_id:int,data:ProductInput):
    if product_id not in products:
        raise HTTPException(status_code=404,detail="Product not found")
    product = Product(id=product_id,**data.model_dump())
    products[product.id] = product
    return product
# PATCH route
@app.patch("/products/{product_id}", response_model=Product)
def update_product(product_id: int, data: ProductInput):
    product = products.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product Not Found")
    changes = data.model_dump(exclude_unset=True)
    if not changes:
        raise HTTPException(status_code=422, detail="Send at least one field")
    if any(value is None for value in changes.values()):
        raise HTTPException(
            status_code=422,
            detail="Omit fields you want to keep,Updated." "fields cannot be empty",
        )
    update_product = product.model_copy(update=changes)
    products[product_id] = update_product
    return update_product

@app.delete("/products/{product_id}",
             status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
    deleted_product = products.pop(product_id, None)
    if deleted_product is None:
        raise HTTPException(status_code=404, detail="Product Not Found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)



















if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,port=8003)
