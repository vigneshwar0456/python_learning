# Question 1: Student Result Analyzer
def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 50:
        return "C"
    return "Fail"


def analyze_results(students):
    report = {}
    topper = None
    highest = -1

    for name, marks in students.items():
        avg = sum(marks) / len(marks)
        report[name] = (round(avg, 2), get_grade(avg))

        if avg > highest:
            highest = avg
            topper = name

    return report, topper


students = {
    "Aman": [85, 90, 78],
    "Riya": [92, 88, 95],
    "Kabir": [35, 40, 28],
    "Neha": [70, 65, 80]
}

report, topper = analyze_results(students)

for name, (avg, grade) in report.items():
    print(name, avg, grade)

print("Topper:", topper)


# second quention 

# Bank Transaction System
def process_transactions(balance, transactions):
    failed = []

    for kind, amount in transactions:
        if amount <= 0:
            failed.append((kind, amount, "Invalid amount"))
        elif kind == "deposit":
            balance += amount
        elif kind == "withdraw":
            if amount > balance:
                failed.append((kind, amount, "Insufficient balance"))
            else:
                balance -= amount
        else:
            failed.append((kind, amount, "Unknown type"))

    return balance, failed


transactions = [
    ("deposit", 500),
    ("withdraw", 2000),
    ("withdraw", 300),
    ("deposit", -50),
    ("transfer", 100)
]

final_balance, failed = process_transactions(1000, transactions)

print("Final Balance:", final_balance)
for item in failed:
    print(item)