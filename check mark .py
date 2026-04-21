def grade_checker():
    print("=== Grade Checker ===")
    
    try:
        mark = float(input("Enter your mark (0 - 100): "))
        
        if mark < 0 or mark > 100:
            print("Invalid mark. Please enter between 0 and 100.")
        elif mark >= 75:
            print(f"Your grade is Distinction (A).")
        elif mark >= 65:
            print(f"Your grade is Merit (B).")
        elif mark >= 50:
            print(f"Your grade is Pass (C).")
        else:
            print(f"Your grade is Fail (F).")
    
    except ValueError:
        print("Invalid input. Please enter a number.")

grade_checker()