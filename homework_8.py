from abc import ABC, abstractmethod

class Exam(ABC):
    def __init__(self, student_name, exam_date):
        self.__student_name = student_name
        self.__exam_date = exam_date
        self.__score = 0

    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
        else:
            raise ValueError("Ball 0–100 oralig‘ida bo‘lishi kerak")

    def get_score(self):
        return self.__score

    def get_student_name(self):
        return self.__student_name

    def get_exam_date(self):
        return self.__exam_date

    @abstractmethod
    def calculate_grade(self):
        pass

    def _grade_from_score(self):
        score = self.get_score()
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

class MathExam(Exam):
    def __init__(self, student_name, exam_date, correct_answers, total_questions):
        super().__init__(student_name, exam_date)
        self.correct_answers = correct_answers
        self.total_questions = total_questions

        percent = (correct_answers / total_questions) * 100
        self.set_score(percent)

    def calculate_grade(self):
        return self._grade_from_score()

class PhysicsExam(Exam):
    def __init__(self, student_name, exam_date, lab_score, theory_score):
        super().__init__(student_name, exam_date)
        self.lab_score = lab_score
        self.theory_score = theory_score

        total = lab_score + theory_score
        self.set_score(total)

    def calculate_grade(self):
        return self._grade_from_score()

class EnglishExam(Exam):
    def __init__(self, student_name, exam_date, reading, writing, speaking, listening):
        super().__init__(student_name, exam_date)
        self.reading = reading
        self.writing = writing
        self.speaking = speaking
        self.listening = listening

        ortacha = (reading + writing + speaking + listening) / 4
        self.set_score(ortacha)

    def calculate_grade(self):
        return self._grade_from_score()


math = MathExam("Ali", "2026-01-20", 18, 20)
physics = PhysicsExam("Vali", "2026-01-21", 45, 40)
english = EnglishExam("Hasan", "2026-01-22", 85, 78, 90, 88)

print(math.get_student_name(), math.get_score(), math.calculate_grade())
print(physics.get_student_name(), physics.get_score(), physics.calculate_grade())
print(english.get_student_name(), english.get_score(), english.calculate_grade())
