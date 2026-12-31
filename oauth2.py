import jwt
import os
from datetime import datetime, timedelta, timezone

SECRET_KEY = "1388d621e00eb77aa9c6636fa286a5f3afc973fd3967ccd64b5538b7ed4093e0"
ALGORITHM = "HS256"

def create_access_token(user_id):


    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    payload = { "sub" : str(user_id) , "exp" : expire }

    token = jwt.encode(payload,SECRET_KEY,algorithm= ALGORITHM )

    return token

def verify_access_token(token):
    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms= [ALGORITHM],
            options= {"require": ["sub","exp"]}
    
        )

        user_id = int(payload["sub"])
        return user_id
    
    except (jwt.InvalidTokenError,ValueError):
        return None
    












 