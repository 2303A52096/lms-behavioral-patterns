from abc import ABC, abstractmethod

# --- Observer Interface ---
class Observer(ABC):
    @abstractmethod
    def update(self, message):
        pass


# --- Subject Interface ---
class Subject(ABC):
    @abstractmethod
    def add_observer(self, observer):
        pass

    @abstractmethod
    def remove_observer(self, observer):
        pass

    @abstractmethod
    def notify_observers(self, message):
        pass


# --- Concrete Subject: Course ---
class Course(Subject):
    def __init__(self, course_name):
        self.course_name = course_name
        self.observers = []

    def add_observer(self, observer):
        self.observers.append(observer)

    def remove_observer(self, observer):
        self.observers.remove(observer)

    def notify_observers(self, message):
        for observer in self.observers:
            observer.update(message)

    def publish_assignment(self, assignment):
        print(f"\n📢 {self.course_name} published a new assignment: {assignment}")
        self.notify_observers(f"New assignment in {self.course_name}: {assignment}")


# --- Concrete Observer: Student ---
class Student(Observer):
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"🔔 {self.name} received notification: {message}")
