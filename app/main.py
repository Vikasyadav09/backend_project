from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .auth import verify_token
from .database import read_users, write_users

app = FastAPI()

# ✅ CORS (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev mode
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend running 🚀"}


# ---------------------------------------------------
# REGISTER USER (FROM TOKEN)
# ---------------------------------------------------
@app.post("/user-register")
def register_user(Authorization: str = Header(None)):
    
    if not Authorization:
        raise HTTPException(status_code=401, detail="Token missing")

    token = Authorization.split(" ")[1]

    try:
        payload = verify_token(token)
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    users = read_users()

    email = payload.get("email")
    name = payload.get("name", "No Name")

    # check duplicate
    for user in users:
        if user["email"] == email:
            return {"message": "User already exists"}

    new_user = {
        "name": name,
        "email": email
    }

    users.append(new_user)
    write_users(users)

    return {
        "message": "User registered successfully",
        "user": new_user
    }


# ---------------------------------------------------
# PROTECTED ROUTE
# ---------------------------------------------------
@app.get("/dashboard")
def dashboard(Authorization: str = Header(None)):

    if not Authorization:
        raise HTTPException(status_code=401, detail="Token missing")

    token = Authorization.split(" ")[1]

    try:
        payload = verify_token(token)
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    return {
        "message": "Welcome to dashboard",
        "user": payload
    }