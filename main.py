from student import StudentProfile
from portal import CoursePortal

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