from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from datetime import datetime
from database import init_db, save_log, get_all_logs
import secrets

app = FastAPI()
security = HTTPBasic()

# Admin ko username/password (paxi yo database maa rakhhne, ahile sajilo ko lagi yahi)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "monitor123"

def check_admin(credentials: HTTPBasicCredentials = Depends(security)):
    correct_username = secrets.compare_digest(credentials.username, ADMIN_USERNAME)
    correct_password = secrets.compare_digest(credentials.password, ADMIN_PASSWORD)
    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=401,
            detail="Username ya password galat chha",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

# Server suru huda database/table banaune (nabhaye)
init_db()

app.mount("/static", StaticFiles(directory="static"), name="static")

class ActivityLog(BaseModel):
    staff_name: str
    message: str

@app.get("/")
def home():
    return {"status": "Monitorizing server chalirako chha!"}

@app.get("/dashboard")
def dashboard(username: str = Depends(check_admin)):
    return FileResponse("static/dashboard.html")

# Agent le data pathaune bela login nasodhne (agent lai chaidaina)
@app.post("/log")
def receive_log(data: ActivityLog):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_log(now, data.staff_name, data.message)
    print(f"Naya log aayo: {data.staff_name} - {data.message}")
    return {"status": "received"}

# Admin matra herna paune, login chahine
@app.get("/logs")
def get_logs(username: str = Depends(check_admin)):
    return get_all_logs()