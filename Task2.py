# Analyze student results
# Marks: [45, 78, 90, 33, 60]
# Student passes if marks >= 50
# Count total pass and fail students

def analyze_results(marks):
    pass_count = 0
    fail_count = 0
    
    for mark in marks:
        if mark >= 50:
            pass_count += 1
        else:
            fail_count += 1
    
    print("Student Results Analysis")
    print(f"Total Students: {len(marks)}")
    print(f"Passed Students: {pass_count}")
    print(f"Failed Students: {fail_count}")
    print(f"\nMarks Details: {marks}")


if __name__ == "__main__":
    marks = [45, 78, 90, 33, 60]
    analyze_results(marks)
