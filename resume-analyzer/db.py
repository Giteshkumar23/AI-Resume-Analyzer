from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import text

DATABASE_URL = "mysql+pymysql://4YuTmGKR5QSENqv.root:Wk3eeM5DCsMzJLeV@gateway01.ap-southeast-1.prod.alicloud.tidbcloud.com:4000/test"
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl": {
            "ca": r"C:\Users\LENOVO\OneDrive\Desktop\projects\resume-analyzer\isrgrootx1.pem"
        }
    }
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("✅ Connected to TiDB!")
        print(result.scalar())
except Exception as e:
    print("❌ Connection failed")
    print(e)