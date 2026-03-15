from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Database_URL = "mysql+pymysql://root:root123@localhost/newsdb"

engine = create_engine(Database_URL)

sessionmLocal = sessionmaker(autocommit = False,
                             autoflush= False,
                             bind= engine)

Base = declarative_base()

