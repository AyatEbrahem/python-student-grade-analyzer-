print("WELCOME TO STUDENT GRADE ANALYZER 🤩!.")

while True:
    subjects = ["Math", "Python", "English", "Database", "Algorithms"]
    scores = []        
    grades = []

    for subject in subjects:
        while True:
            try:
                score = float(input(f"Enter grade for {subject}: "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Invalid! Please enter a grade between 0 and 100.")
            except ValueError:
                print("Invalid input! Numbers only (no letters or spaces).")
              
    for score in scores:
        if score >= 90:
            grades.append("A")
        elif score >= 80:
            grades.append("B")
        elif score >= 70:
            grades.append("C")
        elif score >= 60:
            grades.append("D")
        else:
            grades.append("F")
            
    total = 0
    for score in scores:
        total = total + score

    average = total / len(subjects)

    highest = scores[0]
    lowest = scores[0]

    for score in scores:
        if score > highest:
            highest = score
        if score < lowest:
            lowest = score

    passed_count = 0
    failed_count = 0

    for score in scores:
        if score >= 60:
            passed_count = passed_count + 1
        else:
            failed_count = failed_count + 1

    if failed_count == 0:
        overall_result =  "PASSED! Excellent, you passed 🤩🤩🤩."
    else:
        overall_result =  "FAILED! Good luck next time🥲🥲🥲."
      
    print("\n STUDENT GRADE ANALYZER👀:")
    print("Math       :", scores[0], "-", grades[0])
    print("Python     :", scores[1], "-", grades[1])
    print("English    :", scores[2], "-", grades[2])
    print("Database   :", scores[3], "-", grades[3])
    print("Algorithms :", scores[4], "-", grades[4])

    print("Total      :", total)
    print("Average    :", average)

    print("Highest    :", highest)
    print("Lowest     :", lowest)

    print("Passed     :", passed_count)
    print("Failed     :", failed_count)

    print("Result     :", overall_result)
    
    again = input("\nDo you want to analyze another student? (yes/no): ").strip().lower()
    if again == "no":
        print("Program stopped. Goodbye! 👋")
        break
