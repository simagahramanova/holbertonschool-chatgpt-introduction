
#!/usr/bin/python3

class Checkbook:
    def __init__(self):
        """
        Function description:
            Initializes the Checkbook with a starting balance of zero.

        Parameters:
            None.

        Returns:
            None.
        """
        self.balance = 0.0

    def deposit(self, amount):
        """
        Function description:
            Deposits money into the checkbook.

        Parameters:
            amount (float): The amount of money to deposit.

        Returns:
            None.
        """
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
            return

        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        """
        Function description:
            Withdraws money if sufficient funds are available.

        Parameters:
            amount (float): The amount of money to withdraw.

        Returns:
            None.
        """
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
        elif amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        """
        Function description:
            Displays the current checkbook balance.

        Parameters:
            None.

        Returns:
            None.
        """
        print("Current Balance: ${:.2f}".format(self.balance))


def main():
    """
    Function description:
        Runs the Checkbook program and handles user commands.

    Parameters:
        None.

    Returns:
        None.
    """
    cb = Checkbook()

    while True:
        action = input(
            "What would you like to do? (deposit, withdraw, balance, exit): "
        )

        if action.lower() == 'exit':
            print("Goodbye!")
            break

        elif action.lower() == 'deposit':
            try:
                amount = float(input("Enter the amount to deposit: $"))
                cb.deposit(amount)
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        elif action.lower() == 'withdraw':
            try:
                amount = float(input("Enter the amount to withdraw: $"))
                cb.withdraw(amount)
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        elif action.lower() == 'balance':
            cb.get_balance()

        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
