from fastapi import FastAPI
app = FastAPI(title='Dummy app')
 
app.get("/health")
def health():
    return {
        "status":"ok"
    }
