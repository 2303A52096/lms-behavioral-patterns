from abc import ABC, abstractmethod

# --- Strategy Interface ---
class GradingStrategy(ABC):
    @abstractmethod
    def calculate_grade(self, marks):
        pass


# --- Concrete Strategies ---
class PercentageGrading(GradingStrategy):
    def calculate_grade(self, marks):
        return f"Percentage: {marks}%"


class CGPAGrading(GradingStrategy):
    def calculate_grade(self, marks):
        cgpa = marks / 9.5
        return f"CGPA: {cgpa:.2f}"


class PassFailGrading(GradingStrategy):
    def calculate_grade(self, marks):
        return "Pass ✅" if marks >= 40 else "Fail ❌"


# --- Context Class ---
class GradingContext:
    def __init__(self, strategy: GradingStrategy = None):
        self.strategy = strategy

    def set_strategy(self, strategy: GradingStrategy):
        self.strategy = strategy

    def execute_strategy(self, marks):
        return self.strategy.calculate_grade(marks)
