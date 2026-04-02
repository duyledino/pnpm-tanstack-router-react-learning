from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config.settings import settings

engine = create_engine(url=settings.DB_URL,echo=True)

session = sessionmaker(bind=engine,autoflush=False,autocommit=False)

