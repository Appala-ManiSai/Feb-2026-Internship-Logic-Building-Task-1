# Clean and standardize user names
# Names: [" Alice ", "bob", " CHARLIE "]
# Remove extra spaces and convert to lowercase

def clean_names(names):
    cleaned_names = []
    
    for name in names:
        cleaned_name = name.strip().lower()
        cleaned_names.append(cleaned_name)
    
    return cleaned_names


if __name__ == "__main__":
    names = [" Alice ", "bob", " CHARLIE "]
    
    print("Data Cleaner")
    print(f"Original Names: {names}")
    
    cleaned_names = clean_names(names)
    print(f"Cleaned Names: {cleaned_names}")
