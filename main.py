import acc_manager, os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from transactions import Teller
from storebase import Base, User, Transaction

os.makedirs("bank-accounts", exist_ok=True)
user_table = User
transaction_table = Transaction
engine = create_engine("sqlite:///bank-accounts/bank_data.db")
Session = sessionmaker(bind=engine)
session = Session()

Base.metadata.create_all(bind=engine)

def user_choice(prompt, *options : str):
    user_opt = ""

    while not user_opt:
        try:
            user_opt = input(f"{prompt} {options} ").lower()
        except ValueError:
            print("Invalid input.")
            user_opt = ""

        if user_opt not in options:
            print("Invalid input.")
            user_opt = ""

    return user_opt

# TODO 1: Have the user make or access a bank account

def banking():
    login_not_success = True

    while login_not_success:

        ask_login = user_choice("Would you like to login?", "y", "n")

        if ask_login == "y":
            username = acc_manager.get_username()
            acc_num = acc_manager.get_acc_num()
            password = acc_manager.get_user_passwd()

            bank_manager = acc_manager.Account(
                name=username, acc_number=acc_num, acc_password=password, orm_session=session
            )

            login_not_success = bank_manager.check_user_logins()
            if login_not_success:
                print("Invalid login details.")
            else:
                bank_user = bank_manager.log_user_in()

        elif ask_login == "n":
            ask_make_account = user_choice("Would you like to open an account with us?", "y", "n")

            if ask_make_account == "y":
                username = acc_manager.get_username()
                acc_num = acc_manager.get_acc_num()
                password = acc_manager.make_user_passwd()
                bank_manager = acc_manager.Account(acc_number=acc_num, name=username, acc_password=password,
                                                orm_session=session)
                bank_user = bank_manager.open_account()
                login_not_success = False

            elif ask_make_account == "n":
                print("Alright, goodbye.")
                session.close()
                exit()

    teller = Teller(orm_session=session, user=bank_user)
    print(teller.show_bank_balance())

    # TODO 2: Have the user choose whether they want to wdr, dep, or chb

    still_transacting = True

    while still_transacting:
        choice = user_choice("What would you like to do?", "wdr", "dep", "smt", "exit")

        # TODO 3: Allow the user to withdraw (wdr)
        if choice == "wdr":
            teller.wdr()

        # TODO 4: Allow the user to deposit (dep)
        elif choice == "dep":
            teller.dep()

        elif choice == "smt":
            print(teller.smt())

        else:
            print("Alright, goodbye.")
            session.close()
            exit()

        if user_choice("Would you like to still transact?", "y", "n") == "n":
            still_transacting = False
    banking()

banking()