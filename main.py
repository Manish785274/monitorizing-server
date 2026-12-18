from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel
from datetime import datetime
from database import (
    init_db, save_log, get_all_logs,
    add_company, get_all_companies, update_company_status,
    create_ticket, get_all_tickets, update_ticket_status
)
import secrets

app = FastAPI()
security = HTTPBasic()

# Admin ko username/password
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

init_db()

app.mount("/static", StaticFiles(directory="static"), name="static")

# ---------- Data models ----------
class ActivityLog(BaseModel):
    staff_name: str
    message: str

class Company(BaseModel):
    company_name: str
    contact_email: str

class CompanyStatus(BaseModel):
    status: str  # "active" ya "inactive"

class Ticket(BaseModel):
    company_name: str
    subject: str
    description: str

class TicketStatus(BaseModel):
    status: str  # "open" ya "closed"

# ---------- Basic routes ----------
@app.get("/")
def home():
    return {"status": "Monitorizing server chalirako chha!"}

@app.get("/dashboard")
def dashboard(username: str = Depends(check_admin)):
    return FileResponse("static/dashboard.html")

# ---------- Activity logs ----------
@app.post("/log")
def receive_log(data: ActivityLog):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_log(now, data.staff_name, data.message)
    print(f"Naya log aayo: {data.staff_name} - {data.message}")
    return {"status": "received"}

@app.get("/logs")
def get_logs(username: str = Depends(check_admin)):
    return get_all_logs()

# ---------- Companies (subscription) ----------
@app.post("/companies")
def add_new_company(data: Company, username: str = Depends(check_admin)):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    add_company(data.company_name, data.contact_email, now)
    return {"status": "company added"}

@app.get("/companies")
def list_companies(username: str = Depends(check_admin)):
    return get_all_companies()

@app.put("/companies/{company_id}/status")
def change_company_status(company_id: int, data: CompanyStatus, username: str = Depends(check_admin)):
    update_company_status(company_id, data.status)
    return {"status": "updated"}

# ---------- Support tickets ----------
@app.post("/tickets")
def new_ticket(data: Ticket):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    create_ticket(data.company_name, data.subject, data.description, now)
    return {"status": "ticket created"}

@app.get("/tickets")
def list_tickets(username: str = Depends(check_admin)):
    return get_all_tickets()

@app.put("/tickets/{ticket_id}/status")
def change_ticket_status(ticket_id: int, data: TicketStatus, username: str = Depends(check_admin)):
    update_ticket_status(ticket_id, data.status)
    return {"status": "updated"}