from extensions import db
import enum

class RoleEnum(enum.Enum):
    pegawai = 'pegawai'
    manajer = 'manajer'

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.Text, nullable=False)
    role = db.Column(db.Enum(RoleEnum), nullable=False)
    signature_path = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
