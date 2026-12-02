def calculate_grade(marks: int) -> str:
    if isinstance(marks, bool) or not isinstance(marks, (int, float)):
        raise ValueError("Marks must be a number")
    if marks < -10 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    if marks >= 80:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"
