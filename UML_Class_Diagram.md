![alt text](image.png) 

classDiagram
    class Student {
        <<abstract>>
        -student_id
        -first_name
        -last_name
        -programme
        -marks
        +average_score()
        +grade()
        +update_marks()
        +calculate_average(*marks)$
        +student_type_info()* 
    }

    class AIUStudent {
        +student_type_info()
    }

    class ScholarshipStudent {
        +scholarship_amount
        +is_eligible()
        +student_type_info()
    }

    class PerformanceAnalyzer {
        -students
        +highest_average()
        +lowest_average()
        +class_average()
    }

    Student <|-- AIUStudent
    AIUStudent <|-- ScholarshipStudent
    PerformanceAnalyzer o-- Student : aggregates

    