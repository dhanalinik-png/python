# Import the built-in datetime module
import datetime

def greet_user(name):
    """Function to print a greeting and the current time."""
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"Hello, {name}! The current time is {current_time}.")

# The entry point of the script
if __name__ == "__main__":
    user_name = input("Enter your name: ")
    greet_user(user_name)
