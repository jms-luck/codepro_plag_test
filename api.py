from fastapi import FastAPI,Form    
from pydantic import BaseModel
import uvicorn
app = FastAPI()

class Item(BaseModel):
    language: str
    ipv4: str
    problemId: str
    Code: str

@app.post("/submit")
def submit_data(language: str = Form(...), ipv4: str = Form(...), problemId: str = Form(...), Code: str = Form(...)):
    print(f"Received data: language={language}, ipv4={ipv4}, problemId={problemId}, Code={Code}")
    return {
        "message": "Data received",
        "language": language,
        "ipv4": ipv4,
        "problemId": problemId,
        "Code": Code
        
    }

if __name__ == "__main__":
    uvicorn.run(app, host="10.1.34.155", port=8000)
