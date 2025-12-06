students = {}
def students_add():
    name = input("Enter student name: ")
    vize = float(input("Enter student vize: "))
    final = float(input("Enter student final: "))

    avg = (0.4*vize) + (0.6*final)

    if avg >= 90:
        letter_grade = "AA"
    elif avg >= 80:
        letter_grade = "AB"
    elif avg >= 70:
        letter_grade = "BB"
    elif avg >= 60:
        letter_grade = "BC"
    elif avg >= 50:
        letter_grade = "CD"
    else:
        letter_grade = "FF"

    students[name] = {
        "name": name,
        "vize": vize,
        "final": final,
        "avg": avg,
        "letter_grade": letter_grade
    }
    print("Students added successfully!")

def students_list():
    print("\n--- students list ---\n")

    for name,data in students.items():
        print(f"name : {name}")
        print(f"vize :{data['vize']}")
        print(f"final :{data['final']}")
        print(f"avg : {data['avg']:.2f}")
        print("-" * 20)

def main():
    while True:
        print("\n1 - student add")
        print("2 - student list")
        print("3 - exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            students_add()
        elif choice == "2":
            students_list()
        elif choice == "3":
            print("Thank you for playing!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()












