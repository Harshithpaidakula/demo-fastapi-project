from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db
from fastapi import Request
from fastapi.templating import Jinja2Templates
from fastapi import Form
from models import User,StudentProfile
from utils import hash_password,verify_password
from fastapi.responses import RedirectResponse
from oauth2 import create_access_token 
from fastapi.responses import JSONResponse
from oauth2 import current_user



app = FastAPI()                                       # Creating an application object
templates = Jinja2Templates(directory="templates")    # here we are creating app object using FastAPI class
                                                      # telling fastapi that templates are there in directory templates folder


@app.get("/register") # This tells FastAPI which URL and HTTP method our function handles.
def register_page(request : Request ):
    return templates.TemplateResponse(
        request=request,
        name="register.html"
    )


@app.post("/register")
def register(username:str = Form(...),password:str = Form(...),fullname:str = Form(...),email:str = Form(...),db:Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        return {"message" : "username already taken"}

    existing_email = db.query(User).filter(User.email == email).first()

    if existing_email:
        return {"message" : "email already registred try login"}

    

    hashed_password = hash_password(password)

    new_student = User(
        username = username,
        fullname = fullname,
        password_hash = hashed_password,
        email = email,
        role = "Student"
    )

    new_profile = StudentProfile()

    new_student.student_profile = new_profile


    db.add(new_student)
    db.commit()


    return RedirectResponse(url="/dashboard", status_code= 303)


@app.post("/login")
def login(username : str = Form(...), password : str = Form(...), db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.username == username).first()

    if not existing_user :
        return "Invalid username or password"

    verification = verify_password(password,existing_user.password_hash)

    if not verification:
        return "Enter Valid username or password"

    if not existing_user.isactive:
        return "Not Active"

    token = create_access_token(existing_user.id)

    if existing_user.role == "Admin":
        dashboard_url = "/admin/dashboard"

    elif existing_user.role == "Examiner":
        dashboard_url = "/examiner/dashboard"

    elif existing_user.role == "Student":
        dashboard_url = "/student/dashboard"

    else:
        raise HTTPException(status_code=403, detail="Invalid role")

    
    response = RedirectResponse(url=dashboard_url, status_code=303)

    response.set_cookie(key="access_token",value=token,httponly = True,samesite="lax")
    return response 

# file:///C:/Users/LENOVO/Desktop/Screenshots/Screenshot%202027-01-02%20082039.png
    
@app.get('/login')
def login_page(request : Request):
    return templates.TemplateResponse(
        request = request,
        name = 'login.html'
    )





# Dashboard routes

# 1. Admin Dasboard routes

@app.get("/admin/dashboard")
def admin_dashboard(request:Request,user= Depends(current_user)):

    if not user:
        return RedirectResponse(url="/login",status_code = 303)
    if user.role != "Admin":
        raise HTTPException(status_code=403, detail="Admin access required")
        
    

    return templates.TemplateResponse(
        request = request,
        name = "admin_dashboard.html",
        context={"user": user}
    )
    
    
    
@app.get("/student/dashboard")
def student_dashboard(request:Request,user = Depends(current_user)):

    if not user:
        return RedirectResponse(url  = "/login",status_code = 303)

    if user.role != "Student":
        raise HTTPException(status_code=403, detail="Student access required")

    return templates.TemplateResponse(
            request = request,
            name = "student_dashboard.html",
            context={"user": user}
        )


@app.get("/examiner/dashboard")
def examiner_dashboard(request:Request,user = Depends(current_user)):

    if not user:
        return RedirectResponse(url = "/login",status_code= 303)
    if user.role != "Examiner":
        raise HTTPException(status_code= 403, detail="examiner access Required")
        

    return templates.TemplateResponse(
            request = request,
            name = "examiner_dashboard.html",
            context={"user": user}
        )
















@app.get("/")        # Whenever someone sends a GET request to /, execute the function written below.
def home():
    return { "Hello" : "Welcome to First code by learning"}

#FastAPI automatically converts the returned Python dictionary into a JSON response.




@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):

    result = db.execute(text("SELECT current_database()"))

    database_name = result.scalar()

    return {"database": database_name}


@app.post("/logout")
def logout():

    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie(key="access_token")

    return response
