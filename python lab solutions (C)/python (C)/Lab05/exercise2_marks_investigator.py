# Lab 05 - Exercise 2
# Student Marks Investigator
# each student = [id, name, [mark1, mark2, mark3]]

students = [
    [201, "Amina", [78, 85, 90]],
    [202, "Rahim", [65, 70, 68]],
    [203, "Nadia", [92, 88, 95]],
    [204, "Hasan", [55, 60, 65]],
    [205, "Tania", [80, 80, 80]]
]


def is_valid_marks(marks):
    # returns an error message, or None if marks are ok
    if len(marks) == 0:
        return "no marks found"
    for m in marks:
        if m < 0 or m > 100:
            return "invalid mark " + str(m)
    return None


def calculate_average(marks):
    if len(marks) == 0:
        return None     # can't divide by zero
    total = 0
    for m in marks:
        total += m
    return total / len(marks)


def classify_performance(average):
    if average >= 80:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 60:
        return "Satisfactory"
    else:
        return "Needs Improvement"


def display_report(students):
    if len(students) == 0:
        print("No student records.")
        return

    print(f"{'ID':<6}{'Name':<10}{'Average':<10}{'Category'}")
    print("-" * 45)

    for s in students:
        sid = s[0]
        name = s[1]
        marks = s[2]

        error = is_valid_marks(marks)
        if error is not None:
            print(f"{sid:<6}{name:<10}{'-':<10}Skipped ({error})")
            continue

        avg = calculate_average(marks)
        category = classify_performance(avg)
        print(f"{sid:<6}{name:<10}{avg:<10.2f}{category}")


# ---------------- main ----------------
print("===== Student Report =====")
display_report(students)


# ---------------- testing ----------------
print("\n\n========== TESTING ==========")

test_students = [
    [301, "Equal", [75, 75, 75]],     # same marks in all assessments
    [302, "TieOne", [70, 80, 90]],    # avg 80
    [303, "TieTwo", [80, 80, 80]],    # avg 80 too -> tied with TieOne
    [304, "BadMark", [85, 110, 90]],  # 110 is invalid
    [305, "Negative", [-5, 60, 70]],  # negative is invalid too
    [306, "NoMarks", []]              # no marks at all
]

display_report(test_students)

# tied averages check
print("\nChecking for tied averages:")
averages = {}
for s in test_students:
    if is_valid_marks(s[2]) is None:
        avg = calculate_average(s[2])
        if avg in averages:
            averages[avg].append(s[1])
        else:
            averages[avg] = [s[1]]

tie_found = False
for avg in averages:
    if len(averages[avg]) > 1:
        print(f"Average {avg:.2f} is shared by: {', '.join(averages[avg])}")
        tie_found = True
if not tie_found:
    print("No ties.")

print("\nEmpty student list:")
display_report([])

