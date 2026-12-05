
import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL
from datetime import timedelta

load_dotenv()


class Config:

    SECRET_KEY = os.getenv("SECRET_KEY")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)

    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "4000")),
        database=os.getenv("DB_NAME"),
        query={
            "ssl_ca": os.getenv(
                "DB_SSL_CA",
                "/etc/ssl/certs/ca-certificates.crt"
            ),
            "ssl_verify_cert": "true",
            "ssl_verify_identity": "true"
        }
    )

    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,
        "pool_recycle": 300
    }

    SQLALCHEMY_TRACK_MODIFICATIONS = False
