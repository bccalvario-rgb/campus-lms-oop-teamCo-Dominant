class StudentProfile:
    def __init__(self, student_name: str, student_id: str, max_allowed_points: int = 200):
        self.student_name = student_name
        self.student_id = student_id
        self.__max_allowed_points = max_allowed_points
        self.__total_score = 0

    def add_points(self, points_earned: float):
        if points_earned < 0:
            raise ValueError("Cannot add negative points!")
        if self.__total_score + points_earned > self.__max_allowed_points:
            raise ValueError(
                f"Cannot exceed maximum allowed points ({self.__max_allowed_points})!"
            )
        self.__total_score += points_earned

    def get_current_score(self) -> float:
        return self.__total_score
