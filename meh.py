import sys

cursor_control: dict[str, str] = {
    "up": "\033[A",
    "clear": "\033[K"
}

def _print_error(message: str) -> None:
    print(f"{message}{cursor_control['up']}\r{cursor_control['clear']}", end="", flush=True)

def input_text(prompt: str) -> str:
    while True:
        try:
            answer = input(f"{cursor_control['clear']}{prompt}: ")
            print(f"\r{cursor_control['clear']}", end="", flush=True)
            return answer
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(130)

def input_number(prompt: str, min_value: float | None = None, max_value: float | None = None) -> float:
    while True:
        try:
            answer =  float(input(f"{cursor_control['clear']}{prompt}: "))
            if min_value is not None and answer < min_value:
                _print_error(f"Input is smaller than {min_value}, try again.")
                continue
            elif max_value is not None and answer > max_value:
                _print_error(f"Input is bigger than {max_value}, try again.")
                continue

            print(f"\r{cursor_control['clear']}", end="", flush=True)
            return answer
        except ValueError:
            _print_error("Invalid input, try again.")
        except KeyboardInterrupt:
            print("\nExiting...")
            sys.exit(130)
 
import random


subject_list: list[str] = ["Basic Programming", "Computer System", "Basic Networking", "Mathematics", "English"]
grade_total: float = 0

student_name: str = input_text("Enter student name", )

for subject in subject_list:
    print(f"Suggested {random.randint(0, 100)}")
    grade: float = input_number(f"Enter grade for subject {subject}", min_value=0, max_value=100)
    grade_total += grade

average_grade: float = grade_total / len(subject_list)
print(f"Average grade for {student_name}: {average_grade}")

if average_grade >= 90:
    print("Predicate: A")
elif average_grade >= 80:
    print("Predicate: B")
elif average_grade >= 75:
    print("Predicate: C")
else:
    print("Predicate: D")

