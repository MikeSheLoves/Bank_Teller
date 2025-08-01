from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Float, ForeignKey
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False)
    password = Column(String, nullable=False)
    acc_num = Column(String, nullable=False)
    bank_balance = Column(Float, nullable=False)
    user_transactions = relationship("Transaction", back_populates="account_holder")

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    date = Column(String)
    amount = Column(Float, nullable=False)
    transaction_type = Column(String)
    account_holder = relationship("User", back_populates="user_transactions")