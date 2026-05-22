def get_grade_and_points(score):
    """Converts a numerical score into a letter grade and grade points."""
    if score >= 70 and score <= 100:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0

print("--- Student Grade System (GPA Calculator) ---")
print("Enter your courses below. Type 'done' as the course name when you are finished.\n")

# We will store each course dictionary inside this master list
all_courses = []

while True:
    course_name = input("Course name (or type 'done'): ")
    if course_name.lower() == 'done':
        break
        
    try:
        score = float(input(f"Enter score for {course_name}: "))
        credit_unit = int(input(f"Enter credit units for {course_name}: "))
        
        # Make sure the score is within a realistic range
        if score < 0 or score > 100:
            print("Score must be between 0 and 100. Let's try this course again.\n")
            continue
        if credit_unit <= 0:
            print("Credit units must be greater than 0. Let's try this course again.\n")
            continue
            
    except ValueError:
        print("Invalid input! Score and credit units must be numbers. Restarting this course entry.\n")
        continue

    # Use our helper function to find the letter grade and point value
    grade, grade_point = get_grade_and_points(score)
    
    # Store everything cleanly inside a dictionary for this specific course
    course_data = {
        "name": course_name,
        "grade": grade,
        "points": grade_point,
        "credits": credit_unit
    }
    
    # Add this course dictionary to our master list
    all_courses.append(course_data)
    print(f"Added! Grade: {grade} (Points: {grade_point})\n")

# --- Final Calculations ---
# Check if the user actually entered any courses before doing math
if len(all_courses) == 0:
    print("No courses were entered. Goodbye!")
else:
    total_quality_points = 0
    total_credits = 0
    
    print("\n--- Summary Report ---")
    # Loop through our list of courses to calculate totals
    for course in all_courses:
        # Grade Point * Credit Unit
        quality_points = course["points"] * course["credits"]
        
        total_quality_points += quality_points
        total_credits += course["credits"]
        
        print(f"Course: {course['name']} | Grade: {course['grade']} | Credits: {course['credits']}")
    
    # Calculate final GPA
    final_gpa = total_quality_points / total_credits
    
    # round(final_gpa, 2) keeps the decimal nicely trimmed to 2 places (e.g., 4.60)
    print("----------------------")
    print(f"Total Credit Units: {total_credits}")
    print(f"Final GPA = {round(final_gpa, 2)}")