from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader

# Proof 1: negative points are refused
student = StudentProfile("Ana", "001")
try:
    student.add_points(-5)
    print("FAIL: negative points were accepted")
except ValueError as e:
    print("PASS:", e)

# Proof 2: submitting after the lock is refused
portal = CoursePortal("CS101")
portal.lock_portal()
try:
    portal.accept_submission("Ana")
    print("FAIL: late submission was accepted")
except ValueError as e:
    print("PASS:", e)

# Proof 3: one loop grades a Quiz and an Essay
student2 = StudentProfile("Ben", "002")
quiz = Quiz("Q1", 20, 10)
quiz.submit_work(8)
essay = Essay("E1", 50, 100)
essay.submit_work(120)

grader = BatchGrader()
grader.process_grades([quiz, essay], student2)
print("PASS" if student2.get_current_score() == 66.0 else "FAIL")