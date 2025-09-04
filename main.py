def check_exam_eligibility():
    print("---- Exam Eligibility Checker ----")
    
    try:
        total_classes = int(input("Enter the total number of classes held: "))
        attended_classes = int(input("Enter the number of classes you attended: "))
        
        if total_classes <= 0:
            print("Total classes must be greater than 0.")
            return
        
        attendance_percentage = (attended_classes / total_classes) * 100
        
        print(f"\nYour attendance percentage is: {attendance_percentage:.2f}%")
        
        if attendance_percentage >= 75:
            print("You are eligible to sit in the exam.")
        else:
            print("You are NOT eligible to sit in the exam due to low attendance.")
    
    except ValueError:
        print("Invalid input! Please enter numeric values only.")


if __name__ == "__main__":
    check_exam_eligibility()