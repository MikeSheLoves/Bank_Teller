from storebase import User, Transaction
from datetime import datetime
from sqlalchemy import text
from prettytable import PrettyTable, from_db_cursor
import sqlite3

def validate_input(prompt : str, zero_min : bool = False):
    while True:
        try:
            text = float(input(prompt))
        except ValueError:
            print("Invalid input.")
        else:
            if zero_min:
                if text <= 0:
                    print("Invalid input.")
                else:
                    break
            else:
                break
    return text

class Teller:
    def __init__(self, orm_session, user):
        self.session = orm_session
        self.name = user.username
        self.acc_number = user.acc_num
        self.user = user
        self.user_account_id = self.user.id
        self.user_bank_bal = self.user.bank_balance
        self.date = datetime.now().strftime("%Y-%m-%d")

    def show_bank_balance(self):
        return f"\nYour current bank balance is R{self.user_bank_bal}"

    def wdr(self):
        user_input = validate_input(prompt="\nHow much would you like to withdraw? R")

        if user_input > self.user_bank_bal or self.user_bank_bal == 0:
            print("\nYou have insufficient funds for this withdrawal.")
        else:
            self.user_bank_bal -= user_input
            self.user.bank_balance = self.user_bank_bal
            self.session.commit()
            user_transaction = Transaction(
                user_id=self.user_account_id, account_holder=self.user, amount=(-1 * user_input), date=self.date,
                transaction_type="Withdrawal"
            )
            self.session.add(user_transaction)
            self.session.commit()
            print(f"\nWithdrawal successful. {self.show_bank_balance()}")

    def dep(self):
        user_input = validate_input(prompt="\nHow much would you like to deposit? R", zero_min=True)
        self.user_bank_bal += user_input
        self.user.bank_balance = self.user_bank_bal
        self.session.commit()
        user_transaction = Transaction(
            user_id=self.user_account_id, account_holder=self.user, amount=user_input, date=self.date,
            transaction_type="Deposit"
        )
        self.session.add(user_transaction)
        self.session.commit()
        print(f"Deposit successful. {self.show_bank_balance()}")

    def smt(self):
        # transaction_history = self.session.query(Transaction).filter_by(user_id=self.user_account_id).all()
        #
        # table = PrettyTable()
        # table.field_names = ["Date", "Transaction Id", "Amount", "Transaction Type"]
        #
        # for row in transaction_history:
        #     table.add_row()

        with sqlite3.connect("bank-accounts/bank_data.db") as conn:
            cursor = conn.cursor()
            query = """
                SELECT date AS Date, user_id AS "Transaction Id", amount AS Amount, transaction_type AS "Transaction Type"
                FROM transactions
                WHERE user_id = :id
                ORDER BY user_id DESC
            """
            cursor.execute(query, {"id": self.user_account_id})
            transaction_history = from_db_cursor(cursor)
            return transaction_history