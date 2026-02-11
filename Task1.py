# Check whether login is successful
# Username: admin, Password: 1234
# Print "Login Successful" if both match, otherwise "Invalid Credentials"

def check_login(username, password):
    correct_username = "admin"
    correct_password = "1234"
    
    if username == correct_username and password == correct_password:
        print("Login Successful")
    else:
        print("Invalid Credentials")


if __name__ == "__main__":
    username = "admin"
    password = "1234"
    
    check_login(username, password)
    
    print("\n--- Testing with incorrect credentials ---")
    check_login("user", "5678")
