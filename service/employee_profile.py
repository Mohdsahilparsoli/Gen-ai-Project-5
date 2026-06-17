from jwt.auth_handler import verify_token
from database.db import employe_auth
from fastapi import HTTPException
def employee_profile(data):
    token = data.replace(
        "Bearer ",
        ""
    )
    data = verify_token(token) 
    if not data:
        raise HTTPException(status_code=500,detail="Invalid token!")  
    check = employe_auth.find_one({"email_id":data["email_id"]},{"_id":0,"password": 0})
    return check