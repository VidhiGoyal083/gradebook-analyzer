import csv

"""
GradeBook Analyzer - Tasks 1 to 6 + Bonus CSV Export
Author : Vidhi
Date   : 2025-11-26
"""


def print_header():
    print("=" * 50)
    print("        GradeBook Analyzer - Welcome!        ")
    print("=" * 50)
    print("Author: Vidhi | Date: 2025-11-26\n")


def print_menu():
    print("Please choose an input method:")
    print("1. Manual entry (type names and marks)")
    print("2. Load from CSV file (names and marks)")
    print("3. Exit\n")



def manual_entry():
    marks = {}
    print("\n--- Manual Entry Mode ---")
    n = int(input("How many students do you want to enter? "))

    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        score = float(input(f"Enter marks for {name}: "))
        marks[name] = score

    print("\nManual entry completed successfully!\n")
    return marks


def load_from_csv():
    marks = {}
    print("\n--- CSV Import Mode ---")
    file_path = input("Enter CSV filename (example: students.csv): ")

    try:
        with open(file_path, 'r') as f:
            reader = csv.reader(f)

            for row in reader:
                if not row:
                    continue

                row = [item.strip() for item in row]

                if len(row) < 2:
                    print("Skipping invalid row:", row)
                    continue

                name = row[0]
                score = row[1]

                if score.lower() == "marks":
                    continue

                try:
                    marks[name] = float(score)
                except:
                    print("Skipping invalid score:", row)

        print("\nCSV loaded successfully!\n")
        return marks

    except FileNotFoundError:
        print("\n❌ Error: CSV file not found!\n")
        return {}



def calculate_average(marks_dict):
    if len(marks_dict) == 0:
        return 0
    return sum(marks_dict.values()) / len(marks_dict)


def calculate_median(marks_dict):
    if len(marks_dict) == 0:
        return 0

    scores = sorted(marks_dict.values())
    n = len(scores)

    if n % 2 == 1:
        return scores[n // 2]
    return (scores[n//2 - 1] + scores[n//2]) / 2


def find_max_score(marks_dict):
    if len(marks_dict) == 0:
        return None, None
    name = max(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]


def find_min_score(marks_dict):
    if len(marks_dict) == 0:
        return None, None
    name = min(marks_dict, key=marks_dict.get)
    return name, marks_dict[name]



def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades


def grade_distribution(grades_dict):
    dist = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for grade in grades_dict.values():
        dist[grade] += 1
    return dist


def pass_fail_lists(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed



def print_results_table(marks, grades):
    print("\n--- Final Results Table ---")
    print("Name\t\tMarks\tGrade")
    print("----------------------------------------")

    for name in marks:
        print(f"{name}\t\t{marks[name]}\t{grades[name]}")
    print()



def export_to_csv(marks, grades):
    filename = input("Enter filename to save results (example: results.csv): ")

    try:
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Marks", "Grade"])

            for name in marks:
                writer.writerow([name, marks[name], grades[name]])

        print(f"\n✔ Results successfully saved to '{filename}'\n")

    except Exception as e:
        print("❌ Error while saving CSV:", e)




def main():
    print_header()

    while True:
        print_menu()
        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "1":
            marks = manual_entry()
        elif choice == "2":
            marks = load_from_csv()
        elif choice == "3":
            print("\nExiting GradeBook Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")
            continue

        if not marks:
            print("No data available.\n")
            continue

       
        avg = calculate_average(marks)
        med = calculate_median(marks)
        topper, top_marks = find_max_score(marks)
        lowest, low_marks = find_min_score(marks)

        print("\n--- Statistical Summary ---")
        print(f"Average Marks : {avg}")
        print(f"Median Marks  : {med}")
        print(f"Highest Score : {topper} ({top_marks})")
        print(f"Lowest Score  : {lowest} ({low_marks})\n")

        
        grades = assign_grades(marks)
        dist = grade_distribution(grades)

        print("--- Grade Assignment ---")
        for name, grade in grades.items():
            print(f"{name}: {grade}")

        print("\n--- Grade Distribution ---")
        for grade, count in dist.items():
            print(f"{grade}: {count} students")
        print()

        
        passed, failed = pass_fail_lists(marks)

        print("--- Pass / Fail Summary ---")
        print(f"Total Passed: {len(passed)}")
        print(f"Total Failed: {len(failed)}")
        print(f"Passed Students : {passed}")
        print(f"Failed Students : {failed}\n")

        
        print_results_table(marks, grades)

        
        choice_save = input("Do you want to export results to CSV? (yes/no): ").strip().lower()
        if choice_save == "yes":
            export_to_csv(marks, grades)


if __name__ == "__main__":
    main()
  
