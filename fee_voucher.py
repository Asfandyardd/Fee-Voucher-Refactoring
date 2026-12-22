# Named constants for scholarship eligibility and rate
SCHOLARSHIP_THRESHOLD = 50000
SCHOLARSHIP_RATE_PERCENT = 10


def calculate_total_fee(number_of_courses: int, fee_per_course: int) -> int:
    """Return the total semester fee before any scholarship."""
    return number_of_courses * fee_per_course


def calculate_scholarship(total_fee: int) -> float:
    """Return a 10% scholarship if total fee exceeds 50000, otherwise 0."""
    if total_fee > SCHOLARSHIP_THRESHOLD:
        return total_fee * SCHOLARSHIP_RATE_PERCENT / 100
    return 0


def display_fee_voucher(student_name: str, number_of_courses: int, fee_per_course: int) -> None:
    """Compute and display a student's fee voucher details."""
    total_fee = calculate_total_fee(number_of_courses, fee_per_course)
    scholarship = calculate_scholarship(total_fee)
    final_fee = total_fee - scholarship
    print(student_name, number_of_courses, fee_per_course, total_fee, scholarship, final_fee)


def main() -> None:
    students = [
        ("Asfand Yar", 4, 15000),
        ("Zainab", 3, 18000),
        ("Omar", 2, 12000),
    ]
    for student_name, courses, fee_per_course in students:
        display_fee_voucher(student_name, courses, fee_per_course)


if __name__ == "__main__":
    main()