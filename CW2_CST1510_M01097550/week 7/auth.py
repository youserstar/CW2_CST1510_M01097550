import bcrypt
import os

def hash_password(plain_text_password):
    password_bytes = plain_text_password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    return hashed_password
	
def verify_password(plain_text_password, hashed_password):
    password_bytes = plain_text_password.encode('utf-8')
    hashed_password_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(password_bytes, hashed_password_bytes)

test_password = "SecurePassword123"

hashed = hash_password(test_password)
print(f"Original password: {test_password}")
print(f"Hashed password: {hashed}")
print(f"Hash length: {len(hashed)} characters")

is_valid = verify_password(test_password, hashed)
print(f"\nVerification with correct password: {is_valid}")

is_invalid = verify_password("WrongPassword", hashed)
print(f"Verification with incorrect password: {is_invalid}")

USER_DATA_FILE = "users.txt"

def register_user(username, password): 

        hashed_password = hash_password(password) 
        with open("users.txt", "a") as f: 
                
                f.write(f"{username},{hashed_password}\n") 
       
        print(f"User '{username}' registered.")

def user_exists(username):
       
       with open("users.txt", 'r') as file:
        
        for line in file:
            line = line.strip()
            
            if line: 
                stored_username = line.split(',')[0]
               
                if stored_username == username:
                    return True

def login_user(username, password): 

        with open("users.txt", "r") as f: 
                
                 for line in f.readlines(): 
                        user, hash = line.strip().split(',', 1) 
                        
                        if user == username:
	                        return verify_password(password, hash) 

def validate_username(username):
    pass

def validate_password(password):
    pass

## main menu 

def display_menu():
    print("\n" + "="*50)
    print(" MULTI-DOMAIN INTELLIGENCE PLATFORM")
    print(" Secure Authentication System")
    print("="*50)
    print("\n[1] Register a new user")
    print("[2] Login")
    print("[3] Exit")
    print("-"*50)

def main():

    print("\nWelcome to the Week 7 Authentication System!")

    while True:
         display_menu()
         choice = input("\nPlease select an option (1-3): ").strip()
    
    if choice == '1':
        print("\n--- USER REGISTRATION ---")
    username = input("Enter a username: ").strip()


    is_valid, error_msg = validate_username(username)
    if not is_valid:
        print(f"Error: {error_msg}")

    password = input("Enter a password: ").strip()
    is_valid, error_msg = validate_password(password)
    if not is_valid:
        print(f"Error: {error_msg}")


