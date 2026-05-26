from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Transaction
from app.schemas import (
    TransactionCreate,
    TransactionResponse
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post(
    "/",
    response_model=TransactionResponse
)
def create_transaction(
    transaction: TransactionCreate,
    db: Session = Depends(get_db)
):
    new_transaction = Transaction(
        title=transaction.title,
        amount=transaction.amount,
        category=transaction.category,
        owner_id=1
    )

    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)

    return new_transaction

@router.get("/")
def get_transactions(
    db: Session = Depends(get_db)
):
    transactions = db.query(
        Transaction
    ).all()

    total_balance = sum(
        transaction.amount
        for transaction in transactions
    )

    return {
        "balance": total_balance,
        "transactions": transactions
    }