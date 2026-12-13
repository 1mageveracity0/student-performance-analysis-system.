
from abc import ABC, abstractmethod


class Student(ABC):

    def __init__(self, student_id, first_name, last_name, programme, marks):
        self._student_id = student_id
        self._first_name = first_name
        self._last_name = last_name
        self._programme = programme

        # Private attribute for encapsulation
        self.__marks = {}
        self.update_marks(marks)

    @property
    def student_id(self):
        return self._student_id

    @property
    def full_name(self):
        return f"{self._first_name} {self._last_name}"

    @property
    def programme(self):
        return self._programme

    @property
    def marks(self):
        return self.__marks.copy()

    def update_marks(self, new_marks):
        if not new_marks:
            raise ValueError("At least one mark is required.")

        validated_marks = {}

        for subject, mark in new_marks.items():
            mark = float(mark)

            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100.")

            validated_marks[subject] = mark

        self.__marks = validated_marks

    def average_score(self):
        return sum(self.__marks.values()) / len(self.__marks)

    def grade(self):
        average = self.average_score()

        if average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "E"

    @staticmethod
    def calculate_average(*marks):
        if not marks:
            raise ValueError("Enter at least one mark.")

        return sum(marks) / len(marks)

    @abstractmethod
    def student_type_info(self):
        pass


class AIUStudent(Student):

    def student_type_info(self):
        return f"{self.full_name} is an AIU student."


class ScholarshipStudent(AIUStudent):

    def __init__(self, student_id, first_name, last_name,
                 programme, marks, scholarship_amount=20000):

        super().__init__(
            student_id, first_name, last_name, programme, marks
        )

        self.scholarship_amount = scholarship_amount

    def is_eligible(self):
        return self.average_score() >= 85

    # Method overriding
    def student_type_info(self):
        if self.is_eligible():
            return (
                f"{self.full_name} qualifies for a scholarship "
                f"of KES {self.scholarship_amount}."
            )

        return f"{self.full_name} does not qualify for a scholarship."
