#Synchronous Execution and Asynchrnous
#Sync -->function waits for an operation
#to finish
#Aync --> can suspend while waiting for
#an awaitable operation
'''import time
def task(name):
    """To illustrate basic execution"""
    time.sleep(2)
    print(name,"Completed")
task("Order for Yash:")
task("Order for Sandeep:")
task("Order for Vyshnavi:")
#Concurrent mechanism
import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(name,"Completed")

async def main():
    await asyncio.gather(task("Order:Yash"),
                         task("Order:Sandeep"),
                         task("Order:Vyshanvi"))
asyncio.run(main())'''
#Use async def with non-blocking,awaiting libraries.. --> FASTAPI
#FASTAPI runs ordinary route functions,in a thread pool..
#Pydantic --> Python data validation and serialization library

from fastapi import FastAPI
import uvicorn
#create an object
app = FastAPI(title="Welcome")
@app.get('/')
def home():
    return {"message":"Welcome to Journey of FASTAPI",
            "batch":"PFS-VSP-006,005",
            "names":["Saketh","Sanjay"]}
    #return "Welcome to the Journey of FASTAPI"
if __name__ == "__main__":
    uvicorn.run(app,port=8002)
    