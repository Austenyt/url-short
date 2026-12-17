from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine('postgresql+psycopg://postgres:postgres@localhost:5432/url_short')

session_maker = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_session():
    session = session_maker()
    try:
        yield session
    finally:
        session.close()
