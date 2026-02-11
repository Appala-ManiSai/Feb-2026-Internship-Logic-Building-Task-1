# Analyze message sizes
# Messages: ["Hi", "Welcome to the platform", "OK"]
# Print length of each message
# Flag messages longer than 10 characters

def analyze_message_lengths(messages):
    print("Message Length Analysis")
    
    for message in messages:
        length = len(message)
        
        if length > 10:
            print(f"'{message}' - Length: {length} (FLAGGED: Long message)")
        else:
            print(f"'{message}' - Length: {length}")


if __name__ == "__main__":
    messages = ["Hi", "Welcome to the platform", "OK"]
    analyze_message_lengths(messages)
