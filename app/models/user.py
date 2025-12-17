from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)


class Formula(Base):
    __tablename__ = "formulas"

    id = Column(Integer, primary_key=True, index=True)
    formula = Column(Text, nullable=False)
    result = Column(String(255), nullable=True)
    params = Column(Text, nullable=True)


class CombinationTemplate(Base):
    __tablename__ = "combination_templates"

    id = Column(Integer, primary_key=True, index=True)
    n_blocks = Column(Integer, nullable=False)
    template = Column(String, nullable=False)
