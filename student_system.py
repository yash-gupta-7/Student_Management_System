import os

# 1️⃣ Data Structure
# Store student records as a list of lists.
# Populated with 10 students across 3 subjects (Math, Physics, Chemistry)
records = [
    ["Aman", "Math", 88],
    ["Priya", "Physics", 91],
    ["Rahul", "Math", 76],
    ["Neha", "Chemistry", 85],
    ["Karan", "Physics", 95],
    ["Simran", "Chemistry", 78],
    ["Rohan", "Math", 92],
    ["Aditi", "Physics", 88],
    ["Vikas", "Chemistry", 90],
    ["Sneha", "Math", 82]
]

def load_data():
    """Load records from file if it exists."""
    global records
    if os.path.exists("students.txt"):
        with open("students.txt", "r") as f:
            lines = f.readlines()
            
            # Expected Learning: demonstrate 'pop'
            # We pop off trailing empty lines if any exist
            while lines and not lines[-1].strip():
                lines.pop()
                
            if lines:
                # If file had data, overwrite the default list
                records = []
                for line in lines:
                    line = line.strip()
                    if line:
                        name, subject, marks = line.split(",")
                        records.append([name, subject, int(marks)])

# 2️⃣ Implement the Following Functions

def add_student(name, subject, marks):
    """Adds a student record using append. Prevents duplicate name + subject combinations."""
    for r in records:
        if r[0] == name and r[1] == subject:
            print(f"Record for {name} in {subject} already exists!")
            return
            
    # Expected Learning: demonstrate 'append'
    records.append([name, subject, marks])
    print(f"Added {name} in {subject} with marks {marks}.")

def get_toppers(subject):
    """Return top 3 students in a specific subject, sorted by marks."""
    # Filter by subject
    subject_records = [r for r in records if r[1] == subject]
    
    # Expected Learning: demonstrate sorted(... key=...)
    sorted_records = sorted(subject_records, key=lambda x: x[2], reverse=True)
    
    # Expected Learning: demonstrate slicing
    return sorted_records[:3]

def class_average(subject):
    """Return average marks for a subject using list comprehension."""
    # Expected Learning: demonstrate list comprehension
    subject_marks = [m[2] for m in records if m[1] == subject]
    
    if not subject_marks:
        return 0
    return sum(subject_marks) / len(subject_marks)

def above_average_students():
    """Return students scoring above the overall class average."""
    if not records:
        return []
    
    # Calculate overall average
    all_marks = [m[2] for m in records]
    overall_avg = sum(all_marks) / len(all_marks)
    
    # Expected Learning: demonstrate comprehension with nested logic
    above_avg = [r for r in records if r[2] > overall_avg]
    return above_avg, overall_avg

def remove_student(name):
    """Remove all records of a student using filter with comprehension."""
    global records
    
    # Expected Learning: Do NOT use remove() inside a loop. Use filter with comprehension.
    records = [r for r in records if r[0] != name]
    print(f"Removed all records for {name}.")

def save_data():
    """Save all records to students.txt"""
    # Expected Learning: demonstrate file write
    with open("students.txt", "w") as f:
        for r in records:
            f.write(f"{r[0]},{r[1]},{r[2]}\n")

# 3️⃣ Menu-Driven Interface
def main():
    load_data()
    
    while True:
        print("\n=== Student Management System ===")
        print("1 Add student")
        print("2 Show toppers")
        print("3 Show class average")
        print("4 Show above-average students")
        print("5 Remove student")
        print("6 Exit")
        
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '1':
            name = input("Enter student name: ")
            subject = input("Enter subject: ")
            try:
                marks = int(input("Enter marks: "))
                add_student(name, subject, marks)
            except ValueError:
                print("Invalid input! Marks must be an integer.")
                
        elif choice == '2':
            subject = input("Enter subject to find toppers: ")
            toppers = get_toppers(subject)
            if toppers:
                print(f"\nTop {len(toppers)} students in {subject}:")
                for i, t in enumerate(toppers, 1):
                    print(f"{i}. {t[0]} - {t[2]} marks")
            else:
                print(f"No records found for {subject}.")
                
        elif choice == '3':
            subject = input("Enter subject to find average: ")
            avg = class_average(subject)
            if avg > 0:
                print(f"Class average for {subject}: {avg:.2f}")
            else:
                print(f"No records found for {subject}.")
                
        elif choice == '4':
            above_avg_data = above_average_students()
            if above_avg_data:
                above_avg, overall_avg = above_avg_data
                print(f"\nOverall Average across all subjects: {overall_avg:.2f}")
                print("Students scoring above overall average:")
                for r in above_avg:
                    print(f"{r[0]} ({r[1]}): {r[2]} marks")
            else:
                print("No records available.")
                
        elif choice == '5':
            name = input("Enter student name to remove: ")
            remove_student(name)
            
        elif choice == '6':
            # 4️⃣ File Saving
            save_data()
            # Expected Learning: demonstrate file read/write (write happens in save_data)
            print("Records saved to students.txt. Exiting program.")
            break
            
        else:
            print("Invalid choice. Please select from 1-6.")

if __name__ == "__main__":
    main()
