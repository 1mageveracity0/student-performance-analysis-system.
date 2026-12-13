
class PerformanceAnalyzer:

    def __init__(self, students):
        if not students:
            raise ValueError("No student records available.")

        # Composition: analyzer works with Student objects
        self.students = students

    def highest_average(self):
        return max(
            self.students,
            key=lambda student: student.average_score()
        )

    def lowest_average(self):
        return min(
            self.students,
            key=lambda student: student.average_score()
        )

    def class_average(self):
        total = sum(
            student.average_score()
            for student in self.students
        )

        return total / len(self.students)
