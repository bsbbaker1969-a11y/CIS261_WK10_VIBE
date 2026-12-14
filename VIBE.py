#Bruce Baker
#CIS261
#WK10 VIBE Coding

FILE_NAME = "student_grades.txt"


def calculate_grade(average):
	if average >= 90:
		return "A"
	if average >= 80:
		return "B"
	if average >= 70:
		return "C"
	if average >= 60:
		return "D"
	return "F"


def calculate_average(test1, test2, test3):
	return (test1 + test2 + test3) / 3


def load_students():
	students = []
	try:
		with open(FILE_NAME, "r", encoding="utf-8") as file:
			for line_number, line in enumerate(file, start=1):
				fields = line.rstrip("\n").split("|")
				if len(fields) != 7:
					print(f"Skipped invalid record on line {line_number}.")
					continue

				name, student_id = fields[:2]
				try:
					test1, test2, test3 = map(float, fields[2:5])
				except ValueError:
					print(f"Skipped invalid scores on line {line_number}.")
					continue

				if not name or not student_id or any(
					score < 0 or score > 100 for score in (test1, test2, test3)
				):
					print(f"Skipped invalid record on line {line_number}.")
					continue

				average = calculate_average(test1, test2, test3)
				students.append({
					"name": name,
					"id": student_id,
					"test1": test1,
					"test2": test2,
					"test3": test3,
					"average": average,
					"grade": calculate_grade(average),
				})
	except FileNotFoundError:
		pass
	except OSError as error:
		print(f"Could not load student records: {error}")
	else:
		if students:
			print(f"Loaded {len(students)} student record(s).")
	return students


def save_students(students):
	try:
		with open(FILE_NAME, "w", encoding="utf-8") as file:
			for student in students:
				file.write(
					f"{student['name']}|{student['id']}|"
					f"{student['test1']:.2f}|{student['test2']:.2f}|"
					f"{student['test3']:.2f}|{student['average']:.2f}|"
					f"{student['grade']}\n"
				)
	except OSError as error:
		print(f"Could not save student records: {error}")
		return False
	print(f"Saved {len(students)} student record(s) to {FILE_NAME}.")
	return True


def prompt_score(test_number):
	while True:
		try:
			score = float(input(f"Test {test_number} score (0-100): "))
			if 0 <= score <= 100:
				return score
			print("Enter a score from 0 to 100.")
		except ValueError:
			print("Enter a valid number.")


def add_student(students):
	print("\nAdd Student")
	name = input("Student name: ").strip()
	student_id = input("Student ID: ").strip()
	if not name or not student_id:
		print("Name and student ID cannot be blank.")
		return
	if "|" in name or "|" in student_id:
		print("Name and student ID cannot contain the | character.")
		return

	scores = [prompt_score(number) for number in range(1, 4)]
	average = calculate_average(*scores)
	students.append({
		"name": name,
		"id": student_id,
		"test1": scores[0],
		"test2": scores[1],
		"test3": scores[2],
		"average": average,
		"grade": calculate_grade(average),
	})
	print(f"Added {name}: average {average:.2f}, grade {calculate_grade(average)}.")
	save_students(students)


def display_students(students):
	if not students:
		print("No student records to display.")
		return

	headings = ["Name", "Student ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"]
	rows = [
		[
			student["name"],
			student["id"],
			f"{student['test1']:.2f}",
			f"{student['test2']:.2f}",
			f"{student['test3']:.2f}",
			f"{student['average']:.2f}",
			student["grade"],
		]
		for student in students
	]
	widths = [max(len(heading), *(len(row[index]) for row in rows)) for index, heading in enumerate(headings)]
	print("\n" + " | ".join(heading.ljust(widths[index]) for index, heading in enumerate(headings)))
	print("-+-".join("-" * width for width in widths))
	for row in rows:
		print(" | ".join(value.ljust(widths[index]) for index, value in enumerate(row)))


def display_statistics(students):
	if not students:
		print("No student records available for statistics.")
		return

	highest = max(students, key=lambda student: student["average"])
	lowest = min(students, key=lambda student: student["average"])
	class_average = sum(student["average"] for student in students) / len(students)
	print(f"Highest average: {highest['name']} ({highest['average']:.2f})")
	print(f"Lowest average:  {lowest['name']} ({lowest['average']:.2f})")
	print(f"Class average:   {class_average:.2f}")


def search_students(students):
	search_name = input("Enter a name to search for: ").strip().casefold()
	matches = [student for student in students if search_name in student["name"].casefold()]
	if matches:
		display_students(matches)
	else:
		print("No matching students found.")


def main():
	students = load_students()
	while True:
		print("\nStudent Grade Calculator")
		print("1. Add student")
		print("2. Display all students")
		print("3. Search by Name")
		print("4. View Class Statistics")
		print("5. Save and Exit")
		print("Press ESC to exit")
		try:
			choice = input("Select an option: ").strip()
		except EOFError:
			print("\nExiting.")
			save_students(students)
			break

		if choice == "\x1b" or choice.casefold() == "esc":
			save_students(students)
			print("Goodbye.")
			break
		if choice == "1":
			add_student(students)
		elif choice == "2":
			display_students(students)
		elif choice == "3":
			search_students(students)
		elif choice == "4":
			display_statistics(students)
		elif choice == "5":
			save_students(students)
			print("Goodbye.")
			break
		else:
			print("Please choose 1-5 or press ESC to exit.")


if __name__ == "__main__":
	try:
		main()
	except KeyboardInterrupt:
		print("\nProgram interrupted.")