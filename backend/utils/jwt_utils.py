import jwt
import datetime
from flask import current_app

def generate_token(user_id, role, expires_in=None):
    payload = {
        'user_id': user_id,
        'role': role.value if hasattr(role, 'value') else role,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=expires_in or current_app.config['JWT_EXPIRATION_DELTA'])
    }
    return jwt.encode(payload, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')

def decode_token(token):
    try:
        return jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
