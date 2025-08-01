from storebase import User, Transaction
import passwd_gen

def get_username():
    username = ""
    while not username:
        username = input("\nWhat is your username? ")
    return username

def get_acc_num():
    user_acc_num = ""
    while not user_acc_num:
        user_acc_num = input("\nWhat is your account number? ")
    return user_acc_num

def get_user_passwd():
    user_passwd = ""
    while not user_passwd:
        user_passwd = input("\nWhat is your password? ")
    return user_passwd

def make_user_passwd():
    user_passwd = ""
    while not user_passwd:
        user_passwd = input("\nWhat is your password? (Type 'gen' to generate strong password.) ")
    if user_passwd.lower() == "gen":
        user_passwd = passwd_gen.make_password()
    return user_passwd

# TODO 1: Ask the user to log in or create an account

class Account:
    def __init__(self, acc_number, name, acc_password, orm_session):
        self.user_acc_num = acc_number
        self.username = name
        self.user_passwd = acc_password
        self.session = orm_session
        self.names = [item[0] for item in self.session.query(User.username).all()]
        self.acc_nums = [item[0] for item in self.session.query(User.acc_num).all()]
        self.passwords = [item[0] for item in self.session.query(User.password).all()]

    def check_user_logins(self):
        if self.username not in self.names:
            return True
        elif self.user_acc_num not in self.acc_nums:
            return True
        elif self.user_passwd not in self.passwords:
            return True
        else:
            return False

    def open_account(self):
        new_user = User(
                username=self.username, password=self.user_passwd, acc_num=self.user_acc_num,
                bank_balance=0, user_transactions=[
                    Transaction(amount=0, transaction_type="Opening")
                ]
            )
        self.session.add(new_user)
        self.session.commit()
        new_user = self.session.query(User).filter_by(username=self.username, acc_num=self.user_acc_num).first()
        return new_user

    def log_user_in(self):
        user = self.session.query(User).filter_by(username=self.username, acc_num=self.user_acc_num).first()
        return user