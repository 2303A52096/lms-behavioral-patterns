from abc import ABC, abstractmethod

# --- Command Interface ---
class Command(ABC):
    @abstractmethod
    def execute(self):
        pass


# --- Receiver Class ---
class LMSService:
    def enroll_course(self, student, course):
        print(f"✅ {student} enrolled in {course}")

    def drop_course(self, student, course):
        print(f"🚫 {student} dropped {course}")

    def submit_assignment(self, student, assignment):
        print(f"📘 {student} submitted assignment: {assignment}")


# --- Concrete Commands ---
class EnrollCommand(Command):
    def __init__(self, service, student, course):
        self.service = service
        self.student = student
        self.course = course

    def execute(self):
        self.service.enroll_course(self.student, self.course)


class DropCommand(Command):
    def __init__(self, service, student, course):
        self.service = service
        self.student = student
        self.course = course

    def execute(self):
        self.service.drop_course(self.student, self.course)


class SubmitCommand(Command):
    def __init__(self, service, student, assignment):
        self.service = service
        self.student = student
        self.assignment = assignment

    def execute(self):
        self.service.submit_assignment(self.student, self.assignment)


# --- Invoker ---
class LMSButton:
    def __init__(self):
        self.command = None

    def set_command(self, command):
        self.command = command

    def click(self):
        if self.command:
            self.command.execute()
        else:
            print("⚠️ No command assigned to this button.")
