from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
import jwt
from jwt.exceptions import InvalidTokenError
from pydantic_schemas import TokenData
from fastapi.security import OAuth2PasswordBearer
from config import settings

# --- Hashing Setup ------------------------------------------------
# Automatically configures the recommended secure hashing algorithm (bcrypt)
pwd_context = PasswordHash.recommended()

# Function to hash the password
def hash_password(password: str) -> str:
    # Uses pwdlib to hash the plain text password securely
    return pwd_context.hash(password)

# Function to verify the password 
def verify_password(org_password: str, hashed_password: str) -> bool:
    # Verifies if the plain text password matches the stored database hash
    return pwd_context.verify(org_password, hashed_password)



# --- JWT Configuration ----------------------------------------------------------------
# WARNING: Keep your secret key a secret in production (use environment variables!)
# 1. SECRET_KEY
SECRET_KEY = settings.secret_key  
# 2. Algorithm
ALGORITHM = settings.algorithm
# 3. Expiration time
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes

# OAuth2PasswordBearer. A built-in FastAPI class that tells your application
# to expect a Bearer token inside the Authorization header of an HTTP request 
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
# It creates a security dependency that extracts an access token from incoming requests.

# function to create access token 
def create_access_token(data: dict) -> str:
    """Generates a secure JSON Web Token."""
    # all the data to encode in jwt token
    to_encode = data.copy()
    
    # Calculate expiration timestamp
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # Update the payload data dictionary with expiration ('exp')
    to_encode.update({"exp": expire})
    
    # Encode and return the string token - creates the token
    jwt_token = jwt.encode(to_encode, SECRET_KEY, algorithm= ALGORITHM)
    
    return jwt_token

# function to verify access token
def verify_access_token(token : str , credentials_exception):   
    try:
        # verify the token 
        payload = jwt.decode(token, SECRET_KEY, algorithms= [ALGORITHM])
        
        # get the user id 
        user_id = payload.get("user_id")
        
        if user_id is None:
            raise credentials_exception
        
        token_data = TokenData(id=int(user_id))
        return token_data 
        
    except InvalidTokenError:
        raise credentials_exception
 