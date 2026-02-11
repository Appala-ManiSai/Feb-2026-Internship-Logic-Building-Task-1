# Detect error messages from system logs
# Logs: ["INFO", "ERROR", "WARNING", "ERROR"]
# Count the number of "ERROR" entries

def detect_errors(logs):
    error_count = 0
    
    for log in logs:
        if log == "ERROR":
            error_count += 1
    
    print("Error Message Detection")
    print(f"System Logs: {logs}")
    print(f"Total Error Count: {error_count}")


if __name__ == "__main__":
    logs = ["INFO", "ERROR", "WARNING", "ERROR"]
    detect_errors(logs)
