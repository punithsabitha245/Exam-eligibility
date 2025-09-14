total_classes = int(input("Enter total number of working days: "))
absent_classes = int(input("Enter total number of days absent: "))

attended = total_classes - absent_classes
percentage = (attended / total_classes) * 100

if percentage >= 75:
    print("Student is allowed to sit in exam")
else:
    print("Student is not allowed to sit in exam")
