class CoursePortal:
    def __init__(self, course_name):
        self.course_name = course_name
        self.__is_locked = False

    def lock_portal(self):
        self.__is_locked = True
        print("Deadline passed. Portal locked.")

    def accept_submission(self, student_name):
        if self.__is_locked:
            raise ValueError("Error: Deadline has passed. Submission rejected.")
        if not student_name.strip():
            raise ValueError("Error: Student name cannot be blank.")
        print(f"Submission accepted for {student_name}.")


if __name__ == "__main__":
    portal = CoursePortal("CS101")
    portal.accept_submission("Alice")
    portal.lock_portal()
    try:
        portal.accept_submission("Bob")
    except ValueError as e:
        print(e)