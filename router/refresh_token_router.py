from fastapi import HTTPException, APIRouter, status
from passlib.context import CryptContext
from utils import create_access_token
from schemas import RefreshToken
from jose import jwt, JWTError
from fastapi import HTTPException, status


ACCESS_TOKEN_EXPIRE_MINUTES = 30
SECRETE_KEY = 'your_secrete_key_12345'
ALGORITHM = 'HS256'   
router = APIRouter(prefix="/refresh_token", tags=["Refresh_Token"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/create")
def refresh_access_token(payload: RefreshToken):
    credential_exception = HTTPException(
        status_code = status.HTTP_401_UNAUTHORIZED,
        detail="Invalid refresh token",
        headers={"www.Authenticate": "Bearer"}
    )
    try:
        data = jwt.encode(payload.refresh_token, SECRETE_KEY, algorithm=[ALGORITHM])
        user_id = data.get("sub")
        role = data.get("role")
        
        if user_id is None or role is None:
            raise credential_exception
    except JWTError:
        raise credential_exception
    
    new_access_token = create_access_token({"sub": user_id, "role": role})
    return {"access_token": new_access_token, "token_type": "Bearer"}                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                