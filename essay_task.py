from base_task import AcademicTask

class Essay(AcademicTask):
    def __init__(self, title: str, max_points: int, minimum_words: int):
        super().__init__(title, max_points)
        self.__minimum_words = minimum_words
        self.submitted_word_count = 0

    def submit_work(self, word_count: int):
        if word_count < 0:
            raise ValueError("Word count cannot be negative.")
        self.submitted_word_count = word_count
        print(f"Essay submitted: {self.title}")

    def grade_work(self) -> float:
        self.is_graded = True
        if self.submitted_word_count >= self.__minimum_words:
            return float(self.max_points)
        return self.max_points - (self.max_points * 0.20)

    def get_details(self):
        print(
            f"[ESSAY] {self.title} - Max Points: {self.max_points} "
            f"| Min Words: {self.__minimum_words}"
        )
