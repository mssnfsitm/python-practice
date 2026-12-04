from fastapi import FastAPI, HTTPException

app = FastAPI()

laptops = {1: "Lenovo ThinkPad", 2: "Dell XPS", 3: "Apple MacBook Air"}


@app.get("/laptops/count")
def laptops_count():
    return {"count": len(laptops)}


@app.get("/laptops/{laptop_id}")
def get_laptop(laptop_id: int):
    if laptop_id not in laptops:
        raise HTTPException(status_code=404, detail="Laptop not found")
    return {"id": laptop_id, "name": laptops[laptop_id]}


@app.get("/laptops")
def list_laptops(limit: int = 10):
    names = list(laptops.values())
    return {"laptops": names[:limit]}


@app.get("/health")
def get_status():
    return {"status": "ok"}