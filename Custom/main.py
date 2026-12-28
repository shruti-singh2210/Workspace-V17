from fastapi import FastAPI  
app = FastAPI()  

@app.get('/api/world')
def read():
    return {"hello": "world"}




@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):    
    return {"item_id": item_id, "query": q}




#handling different http methods

#get method retrive data frpm the server
@app.get("/items/")
def get_items():
    return {"items" : ["item 1", "item 2", "item 3"]}


#get method
@app.post("/items/")
def post_items(item :dict):
    return {"item": item}


#put method
@app.put("/items/{item_id}")
def update_item(item_id:int, item:dict):
    return {"item_id" : item_id, "update_item" : item}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):    
    return {"message": f"Item {item_id} deleted"}
