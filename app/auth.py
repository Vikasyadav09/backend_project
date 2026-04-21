from jose import jwt
import requests

# 👉 अपने Cognito details डालो
REGION = "ap-south-1"
USER_POOL_ID = "ap-south-1_p16FueU4k"
APP_CLIENT_ID = "17kncji16g3ekc64bl14sgtk78"

JWKS_URL = f"https://cognito-idp.{REGION}.amazonaws.com/{USER_POOL_ID}/.well-known/jwks.json"

jwks = requests.get(JWKS_URL).json()

def verify_token(token: str):
    headers = jwt.get_unverified_header(token)

    key = None
    for k in jwks["keys"]:
        if k["kid"] == headers["kid"]:
            key = k

    if key is None:
        raise Exception("Public key not found")

    try:
        payload = jwt.decode(
            token,
            key,
            algorithms=["RS256"],
            audience=APP_CLIENT_ID,
        )
        return payload

    except Exception as e:
        raise Exception("Invalid token")